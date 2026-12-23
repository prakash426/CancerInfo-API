"""Public evidence selection using the existing document rights authority.

Records and consensus text can combine multiple citations. They are public only
when every citation is linked to an eligible document from an active source.
No decision is cached across calls: revocation takes effect on the next read.
"""
import json
from hashlib import sha256
from datetime import datetime

from sqlalchemy import and_, or_, exists
from sqlalchemy.orm import joinedload

from app.core.rights_validation import evaluate_publication_eligibility
from app.core.constants import ContentType
from app.core.publication_access import publication_use
from app.models import ContentRecord, ContentSource, ConsensusFact, ConsensusFactSource, SourceDocument, WhoFactProvenance
from app.core.who_record_rights import WHO_SOURCE_ID, reviewed_who_fact


class PublicEvidence:
    def __init__(self, db):
        self.use = publication_use.get()
        candidates = list(db.query(SourceDocument).options(joinedload(SourceDocument.source)))
        self.by_type = {
            kind.value: {
                doc.id: doc for doc in candidates
                if doc.source is not None and doc.source.active
                and evaluate_publication_eligibility(
                    doc, content_type=kind.value, publication_use=self.use)[0]
            }
            for kind in ContentType
        }
        self.documents = {key: doc for docs in self.by_type.values() for key, doc in docs.items()}
        self.reviewed_excerpts = {
            rec.id for rec in db.query(ContentRecord).filter(ContentRecord.content_type == "SOURCE_CONTENT")
            .options(joinedload(ContentRecord.sources))
            if rec.sources and all(self.reviewed_excerpt(rec, link) for link in rec.sources)
        }
        # Any WHO-linked record (including missing provenance), or any record
        # retaining WHO provenance, needs a separate exact fact review.
        self.has_who_provenance = exists().where(
            WhoFactProvenance.content_record_id == ContentRecord.id)
        self.has_who_source = ContentRecord.sources.any(
            ContentSource.source_id == WHO_SOURCE_ID)
        self.reviewed_who_records = set()
        if self.use == "NONCOMMERCIAL":
            candidates = db.query(ContentRecord, WhoFactProvenance).join(
                WhoFactProvenance, WhoFactProvenance.content_record_id == ContentRecord.id
            ).filter(
                ContentRecord.active.is_(True),
                ContentRecord.content_type == "STRUCTURED_EXTRACTION",
                self.has_who_source,
            ).options(joinedload(ContentRecord.sources))
            for record, provenance in candidates:
                who_links = [link for link in record.sources if link.source_id == WHO_SOURCE_ID]
                if who_links and all(reviewed_who_fact(
                    record, link,
                    self.by_type["STRUCTURED_EXTRACTION"].get(link.source_document_id),
                    provenance,
                ) for link in who_links):
                    self.reviewed_who_records.add(record.id)

    def reviewed_excerpt(self, record, link):
        doc = self.by_type["SOURCE_CONTENT"].get(link.source_document_id)
        reviews = getattr(doc, "publication_record_reviews", None)
        review = reviews.get(record.id) if isinstance(reviews, dict) else None
        if not isinstance(review, dict) or review.get("mode") != "UNCHANGED_EXCERPT":
            return False
        try:
            copied = datetime.fromisoformat(review["copied_at"])
        except (ValueError, TypeError, KeyError):
            return False
        return (review.get("sha256") == sha256(record.content.encode()).hexdigest()
                and review.get("quote_sha256") == sha256((link.quote_snippet or "").encode()).hexdigest()
                and review.get("source_url") == link.source_url
                and copied == link.retrieved_at)


    def citation(self, model, content_type):
        # A null or dangling document must fail closed rather than evaluate to
        # SQL UNKNOWN under NOT EXISTS. Also reject a mismatched source link.
        return model.source_document.has(and_(
            SourceDocument.id.in_(self.by_type.get(content_type, {})),
            SourceDocument.source_id == model.source_id,
            or_(SourceDocument.original_url == model.source_url,
                SourceDocument.canonical_url == model.source_url),
        ))

    def records(self):
        return and_(
            ContentRecord.active.is_(True),
            ContentRecord.sources.any(),
            or_(
                and_(~self.has_who_source, ~self.has_who_provenance),
                ContentRecord.id.in_(self.reviewed_who_records),
            ),
            or_(*[
                and_(ContentRecord.content_type == kind,
                     ContentRecord.id.in_(self.reviewed_excerpts) if kind == "SOURCE_CONTENT" else True,
                     ~ContentRecord.sources.any(~self.citation(ContentSource, kind)))
                for kind in self.by_type
            ]),
        )

    def consensus(self):
        return and_(
            ConsensusFact.active.is_(True),
            ConsensusFact.corroborating_sources.any(),
            # Consensus citations have document identity but no individual
            # WHO fact/content identity. Cannot establish a reviewed input.
            ~ConsensusFact.corroborating_sources.any(
                ConsensusFactSource.source_id == WHO_SOURCE_ID),
            ~ConsensusFact.corroborating_sources.any(~self.citation(ConsensusFactSource, "DERIVED_SUMMARY")),
        )

    def version(self, version):
        return self.version_source(version) is not None

    def version_source(self, version):
        """Require version-specific provenance, not just current record rights.

        Older free-text audit reasons cannot establish the source of historical
        text. Retain those versions internally without publishing them.
        """
        if version.change_type in {"REMOVED_FROM_SOURCE", "RIGHTS_WITHDRAWN"}:
            return None
        try:
            snapshot = json.loads(version.change_reason or "")
        except (TypeError, ValueError):
            return None
        if not isinstance(snapshot, dict):
            return None
        document_id = snapshot.get("document_id")
        url = snapshot.get("url")
        if not isinstance(document_id, str) or not isinstance(url, str) or not url:
            return None
        doc = self.documents.get(document_id)
        if doc is None or snapshot.get("source_id") != doc.source_id:
            return None
        # A current record's type cannot establish the type of historical text.
        kind = snapshot.get("content_type")
        if (kind is None and self.use == "NONCOMMERCIAL") or (kind is not None and not isinstance(kind, str)):
            return None
        if not evaluate_publication_eligibility(
                doc, content_type=kind, publication_use=self.use)[0]:
            return None
        links = [
            link for link in version.content_record.sources
            if link.source_document_id == doc.id and link.source_id == doc.source_id
        ]
        if not links:
            return None
        current_link = next((link for link in links if link.source_url == url), None)
        if (doc.source_id == WHO_SOURCE_ID
                or any(link.source_id == WHO_SOURCE_ID for link in version.content_record.sources)
                or version.content_record.who_provenance):
            # Current WHO review cannot clear changed/earlier versions,
            # different citations or withdrawn records.
            if (version.content_record.id not in self.reviewed_who_records
                    or not version.content_record.active
                    or doc.source_id != WHO_SOURCE_ID
                    or kind != "STRUCTURED_EXTRACTION"
                    or current_link is None
                    or version.version_number != version.content_record.version_number
                    or version.content != version.content_record.content):
                return None
        notice = dict(source_id=doc.source_id, url=url, reuse_conditions=doc.reuse_restrictions)
        if kind == "SOURCE_CONTENT":
            # The unchanged-excerpt approval covers an exact current text and
            # citation. Never use it for a different historical text or URL.
            if (current_link is None or version.content != version.content_record.content
                    or version.content_record.id not in self.reviewed_excerpts):
                return None
            if "copied_at" not in snapshot:
                return dict(notice, document_title=doc.title, attribution_text=doc.attribution_text,
                            copied_at=current_link.retrieved_at.isoformat() + "Z")

        # A new snapshot attests that its URL belonged to this document when the
        # version was created. Legacy snapshots must still match a current link.
        if snapshot.get("url_was_document_url") is not True and current_link is None:
            return None
        metadata_fields = ("document_title", "document_attribution", "attribution", "source_updated_at", "copied_at")
        if any(snapshot.get(field) is not None and not isinstance(snapshot[field], str)
               for field in metadata_fields):
            return None
        attribution = snapshot.get("document_attribution") or snapshot.get("attribution")
        return dict(
            notice, document_title=snapshot.get("document_title"),
            attribution_text=attribution or doc.attribution_text,
            required_attribution=doc.attribution_text if attribution and attribution != doc.attribution_text else None,
            source_updated_at=snapshot.get("source_updated_at"), copied_at=snapshot.get("copied_at"),
        )

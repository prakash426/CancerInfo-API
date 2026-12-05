"""
Countries and Jurisdictions Endpoint (Section 18)
"""
from typing import List
from fastapi import APIRouter, Depends
from pydantic import BaseModel
from sqlalchemy.orm import Session
from app.core.constants import COUNTRIES
from app.database.session import get_db
from app.models import ContentRecord
from app.repositories.publication import PublicEvidence
from app.schemas.common import MetaInfo, StandardResponse

router = APIRouter(prefix="/countries", tags=["Jurisdictions"])

# Published ISO codes beyond the base COUNTRIES map. Unknown future codes
# fall back to the code itself rather than an invented name.
EXTRA_COUNTRY_INFO = {
    "NL": {"name": "Netherlands", "region": "Europe", "default_language": "en"},
    "NZ": {"name": "New Zealand", "region": "Oceania", "default_language": "en"},
}


class CountryInfoOut(BaseModel):
    code: str
    name: str
    region: str
    default_language: str
    has_active_records: bool


@router.get("", response_model=StandardResponse[List[CountryInfoOut]])
def list_countries(db: Session = Depends(get_db)):
    """
    List countries and jurisdictions with published records in this request
    scope. `has_active_records` reflects servable published content under the
    current publication rules, not raw stored rows.
    """
    evidence = PublicEvidence(db)
    published_codes = {
        r[0]
        for r in db.query(ContentRecord.country_code)
        .filter(evidence.records())
        .distinct()
        .all()
        if r[0]
    }

    data = []
    for code, info in COUNTRIES.items():
        data.append(
            CountryInfoOut(
                code=code,
                name=info["name"],
                region=info["region"],
                default_language=info["default_language"],
                has_active_records=code in published_codes,
            )
        )
    for code in sorted(published_codes - set(COUNTRIES)):
        info = EXTRA_COUNTRY_INFO.get(code, {"name": code, "region": "International",
                                             "default_language": "en"})
        data.append(
            CountryInfoOut(
                code=code,
                name=info["name"],
                region=info["region"],
                default_language=info["default_language"],
                has_active_records=True,
            )
        )

    return StandardResponse(
        data=data,
        meta=MetaInfo(result_count=len(data)),
    )

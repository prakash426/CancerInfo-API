from pathlib import Path
import json,hashlib,sqlite3,copy
from datetime import datetime,timezone
from sqlalchemy import create_engine
from sqlalchemy.orm import Session
from fastapi.testclient import TestClient
from app.main import app
from app.database.session import get_db
from app.core.config import settings
from app.core.security import rate_limiter
from app.models import ContentRecord,SourceDocument
from app.ingestion.reviewed_nci import identifier
from app.repositories.publication import PublicEvidence
from app.core.publication_access import publication_use
import app.core.reviewed_nci as rules
root=Path(__file__).resolve().parents[3];out=root/'L012-review/retrieval-batch-01/implementation';m=json.loads((root/'policies/nci-l012-batch-01.json').read_text())
before=json.loads((out/'preservation-before.json').read_text())
for f,h in before.items():assert hashlib.sha256((root/f).read_bytes()).hexdigest()==h,f
baseline=sqlite3.connect('file:'+str(root/'cancerinfo.db')+'?mode=ro',uri=True)
candidate=sqlite3.connect('file:'+str(out/'candidate.db')+'?mode=ro',uri=True)
preserved={}
for table, in baseline.execute("SELECT name FROM sqlite_master WHERE type='table' AND name NOT LIKE 'sqlite_%'").fetchall():
 rows=baseline.execute('SELECT * FROM '+table).fetchall();new=candidate.execute('SELECT * FROM '+table).fetchall();lookup={r[0]:r for r in new};assert all(lookup.get(r[0])==r for r in rows),table
 preserved[table]={'baseline':len(rows),'candidate':len(new),'original_rows_unchanged':True}
verification=out/'verification.db'
with sqlite3.connect(str(verification)) as dest:candidate.backup(dest)
baseline.close();candidate.close()
engine=create_engine('sqlite:///'+str(verification),connect_args={'check_same_thread':False})
def db_override():
 with Session(engine) as db:yield db
app.dependency_overrides[get_db]=db_override
key='l012-local-verification-noncommercial-key-2026'
prior=settings.NONCOMMERCIAL_API_KEY_SHA256;settings.NONCOMMERCIAL_API_KEY_SHA256=[hashlib.sha256(key.encode()).hexdigest()]
rate_limiter.clients.clear()
checks=[];samples={}
try:
 with TestClient(app) as client:
  for use,headers in [('COMMERCIAL',{}),('NONCOMMERCIAL',{'X-API-Key':key})]:
   for c in m['candidates']:
    rid=identifier('rec',c['candidate_id']);resp=client.get('/v1/cancers/'+c['cancer_slug']+'/'+c['category'],headers=headers);assert resp.status_code==200,resp.text
    assert resp.headers['X-Publication-Use']==use
    record=next(r for r in resp.json()['data']['records'] if r['id']==rid)
    data=(root/'L012-review/retrieval-batch-01'/c['eligible_file']).read_text();assert record['content']==data
    sources=[record['sources'][0]]
    facts=client.get('/v1/facts',params={'ids':rid},headers=headers).json();assert len(facts['data'])==1
    sources.append(facts['data'][0]['record']['sources'][0])
    phrase={'RET-003-C01':'Stereotactic biopsy','RET-004-C01':'Bevacizumab','RET-031-C01':'Incisional biopsy','RET-032-C01':'Topical imiquimod'}[c['candidate_id']]
    results=client.get('/v1/search',params={'q':phrase,'limit':50},headers=headers).json()['data']['results'];found=next(r for r in results if r.get('record',{}).get('id')==rid);assert found['snippet']==data
    sources.append(found['record']['sources'][0])
    hist=client.get('/v1/cancers/'+c['cancer_slug']+'/versions',params={'limit':100},headers=headers).json()['data'];v=next(v for v in hist if v['content_hash']==c['eligible_sha256']);assert v['content']==data;sources.append(v['sources'][0])
    for source in sources:
     for f in ['scope_labels','exact_limits','presentation','attribution_text','source_title','source_verified_at','review_due_at']:
      assert source[f]==c[f],(c['candidate_id'],f)
     assert source['url']==c['source_url']
    checks.append({'candidate':c['candidate_id'],'use':use,'category_search_facts_history':'PASS','text_hash':c['eligible_sha256'],'limits_attribution_links':'PASS'})
    if use=='COMMERCIAL':samples[c['candidate_id']]=record
  # Tamper only on the disposable verification copy, never on the candidate.
  c=m['candidates'][0];rid=identifier('rec',c['candidate_id'])
  with Session(engine) as db:
   rec=db.get(ContentRecord,rid);original=rec.content;rec.content+=' unreviewed';db.commit()
  assert client.get('/v1/facts',params={'ids':rid}).json()['data']==[]
  with Session(engine) as db:
   db.get(ContentRecord,rid).content=original;db.commit()
   doc=db.get(SourceDocument,identifier('doc',c['source_url']));saved=doc.publication_status;doc.publication_status='REVIEW_REQUIRED';db.commit()
  assert client.get('/v1/facts',params={'ids':rid}).json()['data']==[]
  with Session(engine) as db:db.get(SourceDocument,identifier('doc',c['source_url'])).publication_status=saved;db.commit()
  olddatetime=rules.datetime
  class Future(datetime):
   @classmethod
   def now(cls,tz=None):return cls(2027,1,1,tzinfo=timezone.utc)
  try:
   rules.datetime=Future
   ids=','.join(identifier('rec',c['candidate_id']) for c in m['candidates'])
   assert client.get('/v1/facts',params={'ids':ids}).json()['data']==[]
   for slug in ['brain-cns-cancer','penile-cancer']:
    history=client.get('/v1/cancers/'+slug+'/versions',params={'limit':100}).json()['data']
    assert not {c['eligible_sha256'] for c in m['candidates']} & {v['content_hash'] for v in history}
  finally:rules.datetime=olddatetime
finally:
 settings.NONCOMMERCIAL_API_KEY_SHA256=prior;app.dependency_overrides.clear();engine.dispose();rate_limiter.clients.clear()
report={'status':'PASS','scope':'Local isolated candidate only; no production deployment or frozen-database activation','original_input_hashes_unchanged':True,'baseline_rows':preserved,'response_checks':checks,'tampered_text_withheld':True,'revoked_document_withheld':True,'expired_reviews_withheld_in_facts_and_history':True,'review_due_at':m['candidates'][0]['review_due_at'],'source_links':'All three exact NCI links resolved using official web tool during this implementation; source text not replaced.'}
(out/'PUBLICATION-GATES.json').write_text(json.dumps(report,indent=2)+'\n');(out/'API-RESPONSE-SAMPLES.json').write_text(json.dumps(samples,indent=2)+'\n')
print(json.dumps(report,indent=2))

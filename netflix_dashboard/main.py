"""Local Netflix analytics API. Run with uvicorn main:app --host 127.0.0.1."""
import os
import sys
import json
import logging
from pathlib import Path
from contextlib import asynccontextmanager
from threading import Lock
from fastapi import FastAPI, HTTPException, Query
from fastapi.responses import FileResponse
from pydantic import BaseModel, Field

HERE = Path(__file__).resolve().parent
PROJECT = Path(os.environ.get('NETFLIX_DATA_DIR', str(HERE.parent))).resolve()
os.environ['NETFLIX_DATA_DIR'] = str(PROJECT)
sys.path.insert(0, str(HERE.parent))
from generative_ai_copilot import analytics_copilot as copilot

lock = Lock()
log = logging.getLogger(__name__)

@asynccontextmanager
async def lifespan(app):
    if not copilot.DB.is_file():
        from build_database import build_database
        build_database(PROJECT)
    copilot.initialize()
    yield

app = FastAPI(title='Netflix Customer Intelligence API', version='1.0', lifespan=lifespan)

def rows(sql, params=()):
    try:
        result = copilot.execute_safe_sql(sql, params)
        return json.loads(result['data'].to_json(orient='records'))
    except Exception:
        log.exception('Analytics query failed')
        raise HTTPException(500, 'Analytics query failed; inspect server logs')

@app.get('/')
def dashboard():
    path = HERE / 'index.html'
    if not path.is_file():
        raise HTTPException(404, 'Place index.html beside main.py')
    return FileResponse(path)

@app.get('/api/health')
def health():
    rows('SELECT COUNT(*) FROM customer_retention')
    return {'status':'ok', 'gemini_key_configured':bool(os.getenv('GEMINI_API_KEY')), 'model':copilot.MODEL}

@app.get('/api/kpis')
def kpis():
    return {'historical_customers':rows('SELECT COUNT(*) AS n FROM customer_analytics')[0]['n'],
            'active_customers':rows('SELECT COUNT(*) AS n FROM customer_retention')[0]['n'],
            'cancelled_customers':rows('SELECT COUNT(*) AS n FROM customer_analytics WHERE churn_target=1')[0]['n'],
            'critical_customers':rows("SELECT COUNT(*) AS n FROM customer_retention WHERE retention_priority_v2='Critical'")[0]['n'],
            'total_estimated_clv_12m':rows('SELECT ROUND(SUM(estimated_clv_12m),2) AS n FROM customer_clv')[0]['n'],
            'currency':None}

@app.get('/api/segments')
def segments():
    return rows('SELECT customer_segment_name, COUNT(*) AS customer_count FROM customer_segments GROUP BY customer_segment_name')

@app.get('/api/clv')
def clv():
    return rows('SELECT clv_category, COUNT(*) AS customer_count, ROUND(SUM(estimated_clv_12m),2) AS total_clv, ROUND(AVG(estimated_clv_12m),2) AS average_clv FROM customer_clv GROUP BY clv_category')

@app.get('/api/retention')
def retention():
    return rows('SELECT retention_priority_v2, COUNT(*) AS customer_count, ROUND(SUM(estimated_clv_12m),2) AS total_clv FROM customer_retention GROUP BY retention_priority_v2')

FIELDS = ('customer_id, customer_segment_name, clv_category, estimated_clv_12m, '
          'retention_priority_v2, recent_concern_category, observed_problem_count, '
          'primary_retention_strategy, recommended_action, responsible_department, '
          'recommended_action_timeline, manual_review_required, recommendation_status, '
          'behavioural_concern_score')

@app.get('/api/customers')
def customers(search: str = Query('',max_length=80), priority: str = Query('',max_length=30), value: str = Query('',max_length=30), limit: int = Query(100,ge=1,le=100), offset: int = Query(0,ge=0,le=100000)):
    conditions=[]; params=[]
    if search.strip():
        conditions.append('INSTR(LOWER(customer_id), ?) > 0'); params.append(search.strip().lower())
    for field, item in [('retention_priority_v2',priority),('clv_category',value)]:
        if item.strip().lower() not in ('','all','all priorities','all values'):
            conditions.append(f'LOWER({field}) = ?'); params.append(item.strip().lower())
    where=' WHERE '+' AND '.join(conditions) if conditions else ''
    sql='SELECT '+FIELDS+' FROM customer_retention'+where+' ORDER BY action_queue_rank, customer_id LIMIT ? OFFSET ?'
    return {'customers':rows(sql,tuple(params+[limit,offset])),'limit':limit,'offset':offset}

@app.get('/api/customers/{customer_id}')
def customer(customer_id: str):
    data=rows('SELECT '+FIELDS+' FROM customer_retention WHERE customer_id=?',(customer_id.upper(),))
    if not data: raise HTTPException(404,'Active customer not found')
    return data[0]

@app.get('/api/cancellation')
def cancellation():
    return rows('SELECT churn_reason, COUNT(*) AS customer_count FROM customer_analytics WHERE churn_target=1 GROUP BY churn_reason ORDER BY customer_count DESC')

@app.get('/api/scenarios')
def scenarios():
    return rows('SELECT * FROM retention_scenarios')

class CopilotRequest(BaseModel):
    question: str = Field(min_length=1,max_length=2000)

@app.post('/api/copilot')
def ask(request: CopilotRequest):
    # Serialize access to shared model, index and quota state.
    with lock:
        result=copilot.analytics_copilot(request.question)
    if result['status']=='error':
        log.warning('Copilot request failed: %s', result.get('error'))
        result['error']='Request failed; inspect server logs.'
    return result

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="127.0.0.1", port=8000)

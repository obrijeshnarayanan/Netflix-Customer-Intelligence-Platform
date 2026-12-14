"""Build the local read-only analytics database from the 18 generated CSVs."""
import os
import sqlite3
from pathlib import Path
from contextlib import closing
import pandas as pd

REGISTRY = {
 'customer_analytics':'master_data/master_customer_dataset.csv',
 'customer_segments':'customer_segmentation/segmented_customers.csv',
 'segment_profiles':'customer_segmentation/cluster_profile.csv',
 'customer_clv':'customer_lifetime_value/customer_clv_dataset.csv',
 'customer_retention':'retention_recommendation/retention_customer_dataset.csv',
 'customer_actions':'retention_recommendation/customer_action_plan.csv',
 **{x:'eda_results/'+x+'.csv' for x in ['business_kpis','business_insights','cancellation_analysis','payment_failure_analysis','engagement_churn_analysis']},
 **{k:'retention_recommendation/'+v+'.csv' for k,v in {'customer_problems':'customer_problem_report','retention_strategies':'retention_strategy_summary','retention_priorities':'retention_priority_summary','department_workload':'department_workload','retention_scenarios':'retention_scenario_analysis','retention_kpis':'retention_business_kpis','retention_coverage':'retention_coverage_report'}.items()}
}
PRIVATE = {'first_name','last_name','full_name','email','email_address','phone','phone_number','address','password','card_number','feedback_text','ticket_description','city','age','gender','preferred_language'}

def build_database(root=None):
    root=Path(root or os.getenv('NETFLIX_DATA_DIR',Path(__file__).resolve().parent)).resolve()
    missing=[v for v in REGISTRY.values() if not (root/v).is_file()]
    if missing: raise FileNotFoundError('Supply generated CSVs or run Netflix.ipynb first:\n'+'\n'.join(missing))
    out=root/'generative_ai_copilot';out.mkdir(exist_ok=True)
    db=out/'netflix_analytics.db';tmp=out/'netflix_analytics.building.db'
    tmp.unlink(missing_ok=True)
    try:
        with closing(sqlite3.connect(tmp)) as conn:
            for table,relative in REGISTRY.items():
                df = pd.read_csv(root / relative, low_memory=False)
                df.columns=[str(c).strip().lower() for c in df.columns]
                df=df.drop(columns=[c for c in df if c in PRIVATE or c.startswith('unnamed:')])
                if df.empty or not df.columns.is_unique: raise ValueError(f'Invalid table: {table}')
                if table in {'customer_analytics','customer_segments','customer_clv','customer_retention','customer_actions'}:
                    if df.customer_id.isna().any() or not df.customer_id.is_unique: raise ValueError(f'Invalid customer IDs: {table}')
                df.to_sql(table,conn,index=False,if_exists='fail')
                if 'customer_id' in df: conn.execute(f'CREATE INDEX idx_{table}_customer ON {table}(customer_id)')
            conn.commit()
            active={r[0] for r in conn.execute('SELECT customer_id FROM customer_analytics WHERE churn_target=0')}
            for t in ['customer_segments','customer_clv','customer_retention','customer_actions']:
                if {r[0] for r in conn.execute(f'SELECT customer_id FROM {t}')} != active: raise ValueError(f'Active population mismatch: {t}')
        os.replace(tmp,db)
    finally: tmp.unlink(missing_ok=True)
    print('Built',db,'with',len(REGISTRY),'tables')
    return db

if __name__=='__main__': build_database()

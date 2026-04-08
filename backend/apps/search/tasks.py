from celery import shared_task
from .service import run_search


@shared_task(autoretry_for=(Exception,), retry_backoff=True, retry_kwargs={'max_retries': 3})
def run_search_task(query: str, location: str = '') -> str:
    session = run_search(query=query, location=location)
    return str(session.id)

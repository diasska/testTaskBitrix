import requests
from datetime import datetime, timedelta
from config import BITRIX_WEBHOOK


def get_expired_leads():
    url = BITRIX_WEBHOOK + "crm.lead.list"

    two_hours_ago = (datetime.utcnow() - timedelta(hours=2)).strftime("%Y-%m-%dT%H:%M:%SZ")

    params = {
        "filter": {
            "STATUS_ID": "NEW",
            "<=DATE_CREATE": two_hours_ago
        },
        "select": ["ID", "TITLE", "NAME", "LAST_NAME", "PHONE"]
    }

    r = requests.get(url, params={"filter": params["filter"], "select": params["select"]})
    data = r.json()

    return data.get("result", [])


def add_comment(lead_id, comment):
    url = BITRIX_WEBHOOK + "crm.lead.comment.add"
    payload = {
        "fields": {
            "ENTITY_ID": lead_id,
            "COMMENT": comment
        }
    }
    r = requests.post(url, json=payload)
    return r.json()


def create_task(lead_id, hours=2):
    url = BITRIX_WEBHOOK + "tasks.task.add"

    deadline = (datetime.utcnow() + timedelta(hours=hours)).strftime("%Y-%m-%dT%H:%M:%SZ")

    payload = {
        "fields": {
            "TITLE": f"Follow-up lead {lead_id}",
            "DESCRIPTION": f"Отложено для лида {lead_id}",
            "DEADLINE": deadline
        }
    }

    r = requests.post(url, json=payload)
    return r.json()

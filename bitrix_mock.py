import time

MOCK_DATA = [
    {"ID": "101", "TITLE": "Test Lead 1", "PHONE": [{"VALUE": "+77001234567"}]},
    {"ID": "102", "TITLE": "Test Lead 2", "PHONE": [{"VALUE": "+77007654321"}]},
]

def get_expired_leads():
    return MOCK_DATA

def add_comment(lead_id, comment):
    print(f"[MOCK] Comment added to lead {lead_id}: {comment}")
    time.sleep(0.5)
    return {"result": "ok"}

def create_task(lead_id, hours=2):
    print(f"[MOCK] Task created for lead {lead_id}")
    time.sleep(0.5)
    return {"result": "ok"}

def reload_mock():
    global MOCK_DATA
    MOCK_DATA = [
        {"ID": "201", "TITLE": "Reloaded Lead A", "PHONE": [{"VALUE": "+77001112233"}]},
        {"ID": "202", "TITLE": "Reloaded Lead B", "PHONE": [{"VALUE": "+77009998877"}]},
    ]
    return MOCK_DATA

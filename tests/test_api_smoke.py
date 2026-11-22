def test_healthz_and_readyz(client):
    r1 = client.get("/healthz")
    assert r1.status_code == 200
    assert r1.json()["status"] == "healthy"

    r2 = client.get("/readyz")
    assert r2.status_code == 200

def test_campaigns_list_and_create(client):
    r = client.get("/api/v1/campaigns/")
    assert r.status_code == 200
    assert isinstance(r.json(), list)
    assert len(r.json()) >= 1

def test_leads_and_reports_list(client):
    r_leads = client.get("/api/v1/leads/")
    assert r_leads.status_code == 200
    assert len(r_leads.json()) >= 3

    r_reports = client.get("/api/v1/reports/")
    assert r_reports.status_code == 200
    assert len(r_reports.json()) >= 1

def test_admin_stats_and_settings(client):
    s = client.get("/api/v1/admin/stats")
    assert s.status_code == 200
    assert s.json()["fire_leads_count"] >= 1

    sett = client.get("/api/v1/admin/settings")
    assert sett.status_code == 200
    assert "engine" in sett.json()

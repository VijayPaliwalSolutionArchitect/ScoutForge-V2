from services.common.db import db

def test_tenant_data_isolation():
    acme_leads = db.get_leads(tenant_id="acme-growth")
    fintech_leads = db.get_leads(tenant_id="fintech-ventures")

    # Confirm zero bleed across tenants
    acme_ids = {l["id"] for l in acme_leads}
    fintech_ids = {l["id"] for l in fintech_leads}

    assert len(acme_ids.intersection(fintech_ids)) == 0
    assert all(l["tenant_id"] == "acme-growth" for l in acme_leads)
    assert all(l["tenant_id"] == "fintech-ventures" for l in fintech_leads)

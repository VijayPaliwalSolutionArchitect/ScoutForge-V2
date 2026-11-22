import uuid
from fastapi import APIRouter
from services.common.db import db
from services.common.models import WatchlistCreateRequest

router = APIRouter()


@router.get("/")
def list_watchlists(tenant_id: str = "acme-growth"):
    return db.get_watchlists(tenant_id)


@router.post("/")
def create_watchlist(req: WatchlistCreateRequest):
    wid = f"watch-{uuid.uuid4().hex[:8]}"
    db.add_watchlist({
        "id": wid,
        "tenant_id": req.tenant_id or "acme-growth",
        "name": req.name,
        "query_terms": req.query_terms,
        "cadence": req.cadence
    })
    return {"status": "created", "id": wid, "name": req.name}

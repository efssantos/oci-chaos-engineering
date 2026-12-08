from fastapi import APIRouter, HTTPException
from oci.exceptions import ConfigFileNotFound, ConfigFileError, ServiceError
from sqlalchemy import text
from sqlalchemy.exc import SQLAlchemyError

from app.core.config import settings
from app.db.session import engine
from app.integrations.oci_client import get_compute_client, get_oci_config

api_router = APIRouter()


@api_router.get("/health", tags=["system"])
def health() -> dict[str, str]:
    return {"status": "ok", "service": "api"}


@api_router.get("/health/ready", tags=["system"])
def readiness() -> dict[str, str]:
    try:
        with engine.connect() as connection:
            connection.execute(text("SELECT 1"))
        return {"status": "ready", "database": "connected"}
    except SQLAlchemyError:
        # Do not expose connection details or credentials in health responses.
        return {"status": "not_ready", "database": "unavailable"}


@api_router.get("/oci/status", tags=["oci"])
def oci_status() -> dict[str, str]:
    if not settings.oci_compartment_id:
        raise HTTPException(status_code=503, detail="OCI_COMPARTMENT_ID is not configured")

    try:
        config = get_oci_config()
        client = get_compute_client()
        client.list_instances(compartment_id=settings.oci_compartment_id, limit=1)
        return {
            "status": "connected",
            "region": config["region"],
            "compartment_id": settings.oci_compartment_id,
            "access": "read-only discovery",
        }
    except (ConfigFileNotFound, ConfigFileError, KeyError, ValueError):
        raise HTTPException(status_code=503, detail="OCI credentials or configuration are invalid")
    except ServiceError as exc:
        raise HTTPException(status_code=502, detail=f"OCI request failed (HTTP {exc.status})")


@api_router.get("/oci/instances", tags=["oci"])
def list_oci_instances() -> list[dict[str, str | None]]:
    if not settings.oci_compartment_id:
        raise HTTPException(status_code=503, detail="OCI_COMPARTMENT_ID is not configured")

    try:
        client = get_compute_client()
        response = client.list_instances(compartment_id=settings.oci_compartment_id)
        return [
            {
                "id": instance.id,
                "display_name": instance.display_name,
                "lifecycle_state": instance.lifecycle_state,
                "shape": instance.shape,
                "availability_domain": instance.availability_domain,
                "time_created": instance.time_created.isoformat() if instance.time_created else None,
            }
            for instance in response.data
        ]
    except (ConfigFileNotFound, ConfigFileError, KeyError, ValueError):
        raise HTTPException(status_code=503, detail="OCI credentials or configuration are invalid")
    except ServiceError as exc:
        raise HTTPException(status_code=502, detail=f"OCI request failed (HTTP {exc.status})")

import oci

from app.core.config import settings


def get_oci_config() -> dict:
    config = oci.config.from_file(
        file_location=settings.oci_config_file,
        profile_name=settings.oci_profile,
    )
    if settings.oci_region:
        config["region"] = settings.oci_region

    oci.config.validate_config(config)
    return config


def get_compute_client() -> oci.core.ComputeClient:
    return oci.core.ComputeClient(get_oci_config())

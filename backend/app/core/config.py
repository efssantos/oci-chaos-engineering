from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    project_name: str = "OCI ChaosLab"
    environment: str = "development"
    api_v1_prefix: str = "/api/v1"
    database_url: str = "postgresql+psycopg://chaoslab:change-me@localhost:5432/chaoslab"
    cors_origins: list[str] = ["http://localhost:5173"]

    oci_config_file: str = "/home/app/.oci/config"
    oci_profile: str = "DEFAULT"
    oci_compartment_id: str = ""
    oci_region: str = ""

    model_config = SettingsConfigDict(env_file=".env", extra="ignore")


settings = Settings()

"""Typed application configuration with YAML defaults and environment overrides."""

from __future__ import annotations

from pathlib import Path
from typing import Any, ClassVar

import yaml
from pydantic import Field, ValidationError
from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    """Validated runtime settings for the ParaBank automation framework."""

    model_config: ClassVar[SettingsConfigDict] = SettingsConfigDict(
        env_prefix="PARABANK_",
        case_sensitive=False,
        extra="ignore",
        validate_default=True,
    )

    environment: str = Field(default="local", min_length=1)
    base_url: str = Field(
        default="https://parabank.parasoft.com/parabank",
        min_length=1,
    )
    api_base_url: str = Field(
        default="https://parabank.parasoft.com/parabank/services/bank",
        min_length=1,
    )
    browser: str = Field(default="chromium", pattern="^(chromium|firefox|webkit)$")
    headless: bool = True
    timeout_ms: int = Field(default=10_000, gt=0)
    navigation_timeout_ms: int = Field(default=30_000, gt=0)
    log_level: str = Field(default="INFO", pattern="^(DEBUG|INFO|WARNING|ERROR|CRITICAL)$")
    log_dir: Path = Path("logs")

    @classmethod
    def from_yaml(cls, path: Path | str = Path("config/config.yaml")) -> Settings:
        """Load YAML defaults, then apply PARABANK_* environment overrides."""
        config_path = Path(path)
        yaml_values: dict[str, Any] = {}

        if config_path.exists():
            loaded = yaml.safe_load(config_path.read_text(encoding="utf-8"))
            if loaded is None:
                loaded = {}
            if not isinstance(loaded, dict):
                raise ValueError(f"Configuration root must be a mapping: {config_path}")
            yaml_values = loaded

        # BaseSettings itself handles environment parsing and validation. Passing
        # YAML as constructor values gives it the highest source priority, so
        # explicitly merge environment values first to preserve env precedence.
        from pydantic_settings import EnvSettingsSource

        environment_values = EnvSettingsSource(cls)()
        merged_values = {**yaml_values, **environment_values}
        try:
            return cls(**merged_values)
        except ValidationError:
            raise


def get_settings(path: Path | str = Path("config/config.yaml")) -> Settings:
    """Return validated settings from the standard YAML file and environment."""
    return Settings.from_yaml(path)

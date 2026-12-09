"""Verification tests for Phase 1 configuration and logging foundations."""

from pathlib import Path

from config.settings import Settings
from core.logger import get_logger


def test_settings_load_yaml_defaults(tmp_path: Path) -> None:
    """YAML values are loaded and validated as typed settings."""

    config_file = tmp_path / "config.yaml"

    config_file.write_text(
        """
environment: test
browser: firefox
headless: false
timeout_ms: 4500
""",
        encoding="utf-8",
    )

    settings = Settings.from_yaml(config_file)

    assert settings.environment == "test"
    assert settings.browser == "firefox"
    assert settings.headless is False
    assert settings.timeout_ms == 4500


def test_logger_writes_json_to_rotating_file(tmp_path: Path) -> None:
    """Logger emits structured JSON and creates its log directory."""

    logger_name = f"phase1-test-{tmp_path.name}"

    logger = get_logger(
        logger_name,
        tmp_path,
        "INFO",
    )

    logger.info("foundation check")

    log_file = tmp_path / "automation.log"

    assert log_file.exists()

    contents = log_file.read_text(encoding="utf-8")

    assert '"message": "foundation check"' in contents
    assert '"level": "INFO"' in contents

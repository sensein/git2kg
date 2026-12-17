"""The example config must not drop settings the defaults rely on."""
from pathlib import Path

from git2kg import config

EXAMPLE = Path(__file__).resolve().parents[1] / "git2kg.example.toml"


def test_example_config_reads_every_default_token_variable():
    cfg = config.load(EXAMPLE)
    assert set(config.DEFAULTS["github"]["token_env"]) <= set(cfg["github"]["token_env"])


def test_example_config_picks_up_github_read_token(monkeypatch):
    for name in ("GITHUB_TOKEN", "GH_TOKEN"):
        monkeypatch.delenv(name, raising=False)
    monkeypatch.setenv("GITHUB_READ_TOKEN", "test-token")
    assert config.github_token(config.load(EXAMPLE)) == "test-token"

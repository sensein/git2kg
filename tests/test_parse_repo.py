"""parse_repo: any GitHub link or owner/repo -> owner/repo (stdlib only, offline)."""
import pytest

from git2kg.github import parse_repo

OK = [
    "MouseLand/suite2p",
    " MouseLand/suite2p/ ",
    "MouseLand/suite2p.git",
    "https://github.com/MouseLand/suite2p",
    "https://github.com/MouseLand/suite2p/",
    "https://github.com/MouseLand/suite2p.git",
    "http://github.com/MouseLand/suite2p",
    "https://www.github.com/MouseLand/suite2p",
    "HTTPS://GitHub.com/MouseLand/suite2p",
    "github.com/MouseLand/suite2p",
    "www.github.com/MouseLand/suite2p",
    "https://github.com/MouseLand/suite2p/tree/main/suite2p/detection",
    "https://github.com/MouseLand/suite2p/blob/main/README.md#installation",
    "https://github.com/MouseLand/suite2p/issues/42",
    "https://github.com/MouseLand/suite2p/pull/7/files",
    "https://github.com/MouseLand/suite2p/releases/tag/v0.14.0",
    "https://github.com/MouseLand/suite2p?tab=readme-ov-file",
    "git@github.com:MouseLand/suite2p.git",
    "ssh://git@github.com/MouseLand/suite2p.git",
    "org-1@github.com:MouseLand/suite2p.git",
    "org-1@github.com:MouseLand/suite2p/extra",
    "MouseLand/suite2p.git.git",
    "https://github.com/MouseLand/suite2p.wiki.git",
    "https://github.com/MouseLand/suite2p/wiki/Home",
    "https://raw.githubusercontent.com/wiki/MouseLand/suite2p/Home.md",
    "ssh://git@github.com:22/MouseLand/suite2p.git",
    "git://github.com/MouseLand/suite2p.git",
    "git+https://github.com/MouseLand/suite2p.git",
    "https://api.github.com/repos/MouseLand/suite2p",
    "https://api.github.com/repos/MouseLand/suite2p/commits",
    "https://raw.githubusercontent.com/MouseLand/suite2p/main/README.md",
]


@pytest.mark.parametrize("text", OK)
def test_parses(text):
    assert parse_repo(text) == "MouseLand/suite2p"


def test_keeps_dots_dashes_underscores():
    assert parse_repo("https://github.com/int-brain-lab/ibl.js_v2.git") == "int-brain-lab/ibl.js_v2"
    assert parse_repo("https://github.com/MouseLand/.github") == "MouseLand/.github"


@pytest.mark.parametrize("text", [
    "", "suite2p", "MouseLand", "https://github.com/MouseLand",
    "https://github.com/orgs/MouseLand/repositories", "https://github.com/topics/neuroscience",
    "https://github.com/user-attachments/assets/0b1c2d3e", "https://github.com/stars/someone/lists",
    "https://github.com/advisories/GHSA-xxxx-yyyy", "https://github.com/security/advisories",
    "https://github.com/site/terms", "https://github.com/customer-stories/x",
    "https://github.com/readme/featured", "https://github.com/enterprises/acme",
    "orgs/MouseLand", "user-attachments/assets",
    "https://gitlab.com/MouseLand/suite2p", "https://example.org/MouseLand/suite2p",
    "https://gist.github.com/someone/abc123", "https://api.github.com/users/MouseLand",
    "bad owner/repo", "-owner/repo", "owner/..",
])
def test_rejects(text):
    with pytest.raises(ValueError):
        parse_repo(text)


def test_cli_rejects_bad_link_before_any_work(capsys):
    from git2kg.cli import main
    with pytest.raises(SystemExit) as e:
        main(["add", "MouseLand/suite2p", "https://gitlab.com/MouseLand/suite2p"])
    assert e.value.code == 2
    assert "not a GitHub repository" in capsys.readouterr().err


@pytest.mark.parametrize("cmd", [["reread"], ["prepare"], ["ingest"], ["check-reading"]])
def test_cli_normalizes_every_repo_argument(cmd, capsys):
    from git2kg.cli import main
    with pytest.raises(SystemExit) as e:
        main(cmd + ["https://github.com/user-attachments/assets/x"])
    assert e.value.code == 2
    assert "not a repository link" in capsys.readouterr().err

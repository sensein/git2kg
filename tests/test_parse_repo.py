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


@pytest.mark.parametrize("text", [
    "", "suite2p", "MouseLand", "https://github.com/MouseLand",
    "https://github.com/orgs/MouseLand/repositories", "https://github.com/topics/neuroscience",
    "https://gitlab.com/MouseLand/suite2p", "https://example.org/MouseLand/suite2p",
    "https://gist.github.com/someone/abc123", "https://api.github.com/users/MouseLand",
    "bad owner/repo", "-owner/repo", "owner/..",
])
def test_rejects(text):
    with pytest.raises(ValueError):
        parse_repo(text)

"""Runtime tests: project deploy produces correct filesystem state.

Parametrized over every project-scope catalogue item (manifest.json is the SSOT).
"""

from __future__ import annotations

import pytest

from tests.runtime.conftest import REPO_ROOT, catalogue_items, validate_item

pytestmark = pytest.mark.e2e

PROJECT_ITEMS = catalogue_items(REPO_ROOT, "project")
DEFAULT_ON = [i for i in PROJECT_ITEMS if i["default"]]
DEFAULT_OFF = [i for i in PROJECT_ITEMS if not i["default"]]


@pytest.mark.parametrize("item", DEFAULT_ON, ids=[i["label"] for i in DEFAULT_ON])
def test_project_item_deployed(item, deployed_project, dotconfigs_root):
    failures = validate_item(item, dotconfigs_root, deployed_project, "project")
    assert not failures, "\n".join(failures)


@pytest.mark.parametrize("item", DEFAULT_OFF, ids=[i["label"] for i in DEFAULT_OFF])
def test_default_off_item_not_deployed(item, deployed_project):
    for target in item["targets"]:
        assert not (deployed_project / target).is_symlink()
        assert not (deployed_project / target).exists()


def test_dotconfigs_excluded(deployed_project):
    exclude = (deployed_project / ".git" / "info" / "exclude").read_text()
    assert ".dotconfigs/" in exclude

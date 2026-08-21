"""
Collection of fixtures for basic setup
"""
# aiida-core >= 2.0 ships its fixtures at `aiida.tools.pytest_fixtures`, and
# `clear_database_before_test` became `aiida_profile_clean`. Registering the
# plugin (rather than importing individual fixtures) is what pulls in their
# own dependencies, e.g. `aiida_manager`. pytest requires `pytest_plugins` to
# be declared in the top-level conftest.
import shutil
import tempfile
from pathlib import Path

import pytest

pytest_plugins = ["aiida.tools.pytest_fixtures"]


@pytest.fixture(scope="module")
def data_path():
    """Return a path relative to the test data folder"""
    this_file = __file__
    return (Path(this_file).parent / "data").resolve()


@pytest.fixture(scope="function")
def new_workdir():
    """get a new temporary folder to use as the computer's workdir"""
    dirpath = tempfile.mkdtemp()
    yield Path(dirpath)
    shutil.rmtree(dirpath)


def test_data_path(data_path):
    """
    Test if the data_path exists
    """
    assert data_path.is_dir()

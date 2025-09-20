import os
import stat
import pytest

LOG = "sample_logs/app.log"
ROTATED = "sample_logs/app.log.1"

def setup_module(module):
    if os.path.exists(ROTATED):
        os.remove(ROTATED)
    with open(LOG, "w") as f:
        f.write("dummy\n")
    os.chmod(LOG, 0o640)

def test_rotated_created():
    os.system("bash rotate_logs.sh")
    assert os.path.exists(ROTATED), "Rotated file missing"

def test_new_log_exists():
    assert os.path.exists(LOG), "New app.log missing"

def test_permissions_preserved():
    old_mode = stat.S_IMODE(os.stat(ROTATED).st_mode)
    new_mode = stat.S_IMODE(os.stat(LOG).st_mode)
    assert old_mode == new_mode, "Permissions not preserved"

def test_contents_cleared():
    with open(LOG) as f:
        content = f.read()
    assert content.strip() == "", "New app.log is not empty"

def test_rotated_has_old_data():
    with open(ROTATED) as f:
        content = f.read()
    assert "Starting app" in content or "dummy" in content, "Rotated file missing old data"
def teardown_module(module):
    if os.path.exists(LOG):
        os.remove(LOG)
    if os.path.exists(ROTATED):
        os.remove(ROTATED)
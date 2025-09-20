import os, stat

LOG = "sample_logs/app.log"
ROTATED = "sample_logs/app.log.1"

def test_rotated_created():
    os.system("bash solution.sh")
    assert os.path.exists(ROTATED), "Rotated file missing"

def test_permissions_preserved():
    mode_new = stat.S_IMODE(os.stat(LOG).st_mode)
    mode_old = stat.S_IMODE(os.stat(ROTATED).st_mode)
    assert mode_new == mode_old, "Permissions not preserved"

def test_contents_cleared():
    with open(LOG) as f:
        assert f.read().strip() == "", "New log not empty"

def test_rotated_has_old_data():
    with open(ROTATED) as f:
        assert "dummy" in f.read(), "Rotated file missing old data"
        assert "log entry" in f.read(), "Rotated file missing old data" 
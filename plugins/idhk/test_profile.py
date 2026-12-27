"""Exercise the opt-in profile via uv and the real TrendRadar loader."""

import os
from pathlib import Path
import shutil
import subprocess
import sys

import pytest
import yaml


ROOT = Path(__file__).resolve().parents[2]
KEY = "MAX_NEWS_PER_KEYWORD"
UV = shutil.which("uv")


@pytest.mark.skipif(not UV, reason="This optional profile uses uv")
@pytest.mark.parametrize("enabled,existing", [(True, None), (False, None), (True, "8")])
def test_display_limit(enabled, existing):
    env = os.environ.copy()
    env.pop(KEY, None)
    if existing:
        env[KEY] = existing
    command = [UV, "run", "--no-project"]
    if enabled:
        command += ["--env-file", "plugins/idhk/compact.env"]
    # Use the current test interpreter and bypass any private root .env file.
    probe = (
        "from trendradar.core import load_config; "
        "print(load_config('config/config.yaml')['MAX_NEWS_PER_KEYWORD'])"
    )
    output = subprocess.check_output(
        [*command, sys.executable, "-X", "utf8", "-c", probe],
        cwd=ROOT,
        env=env,
        encoding="utf-8",
        timeout=60,
    )
    defaults = yaml.safe_load((ROOT / "config/config.yaml").read_text(encoding="utf-8"))
    baseline = str(defaults["report"]["max_news_per_keyword"])
    expected = existing or ("5" if enabled else baseline)
    assert output.splitlines()[-1] == expected

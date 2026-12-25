"""Run selected public tests in an isolated scratch directory. No provider keys needed."""
import argparse
import base64
from urllib.error import HTTPError
import hashlib
import json
import os
from pathlib import Path
import shutil
import subprocess
import sys
import tempfile
from urllib.request import urlopen

lab = Path(__file__).resolve().parent
args = argparse.ArgumentParser()
args.add_argument("--compare-main", action="store_true", help="Run the separate A2A compatibility probe")
opts = args.parse_args()
with tempfile.TemporaryDirectory() as folder:
    cwd = Path(folder)
    for name, (url, digest, blob) in json.loads((lab / "inputs.json").read_text()).items():
        if name == "test_next.py" and not opts.compare_main:
            continue
        try:
            with urlopen(url, timeout=45) as response:
                data = response.read()
        except HTTPError:
            if blob == url:
                raise
            with urlopen(blob, timeout=45) as response:
                data = base64.b64decode(json.load(response)["content"])
        if hashlib.sha256(data).hexdigest() != digest:
            raise ValueError(f"Source mismatch for {name}")
        dest = cwd / name
        dest.parent.mkdir(parents=True, exist_ok=True)
        dest.write_bytes(data)
    (cwd / "tests/__init__.py").touch()
    shutil.copyfile(lab / "fixtures.py", cwd / "conftest.py")
    clean = {"PATH": os.environ["PATH"], "HOME": folder, "PYTHONPATH": str(cwd / "skills-ref/src")}

    def test(*paths):
        subprocess.run([sys.executable, "-m", "pytest", "-q", "--tb=short",
                        "-o", "asyncio_default_fixture_loop_scope=function", *paths],
                       cwd=cwd, env=clean, check=True)

    test("skills-ref/tests")
    test("test_interruption.py", "test_strict_resume.py", "test_permissions.py")
    test("test_mcp.py", "-k", "test_discover_adopts or test_discover_retries_once or test_client_tool_call_with_meta")
    test("test_stable.py", "--asyncio-mode=auto")
    if opts.compare_main:
        test("test_next.py", "--asyncio-mode=auto")

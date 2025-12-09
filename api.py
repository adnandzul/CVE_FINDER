from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel, root_validator
import subprocess
import shlex
import os
import traceback

app = FastAPI(title="CVE Finder API")

# Configure CORS: allow origins from env ALLOWED_ORIGINS (comma-separated),
# fall back to allowing all origins for local development.
raw_allowed = os.environ.get('ALLOWED_ORIGINS', '').strip()
if raw_allowed:
    allowed_origins = [o.strip() for o in raw_allowed.split(',') if o.strip()]
else:
    allowed_origins = ['*']

app.add_middleware(
    CORSMiddleware,
    allow_origins=allowed_origins,
    allow_methods=['*'],
    allow_headers=['*'],
)


class ScanRequest(BaseModel):
    ip: str
    port: int = None

    @root_validator(pre=True)
    def check_ip_or_host(cls, values):
        ip = values.get('ip')
        if not ip or (isinstance(ip, str) and not ip.strip()):
            raise ValueError('`ip` (IP address or hostname) is required')
        return values


@app.get('/health')
async def health():
    return {"status": "ok"}


@app.post('/scan/block')
async def scan_block(req: ScanRequest):
    """
    Run the existing `main.py` scanner as a subprocess and return its stdout.
    This does not modify the original program; it executes it as-is.
    """
    ip = str(req.ip)
    port = req.port

    # Build the command to run main.py using the same Python interpreter
    python = shlex.quote(os.environ.get('PYTHON', 'python'))
    # Use absolute path to main.py in this directory
    script_path = os.path.join(os.path.dirname(__file__), 'main.py')
    if not os.path.exists(script_path):
        raise HTTPException(status_code=500, detail='main.py not found in project folder')

    cmd = [python, script_path, ip]
    # We purposely don't pass port to the script unless it supports it
    # Run the command in the project directory so relative files (scan_result.json) are written there
    try:
        # Run synchronously with a generous timeout (e.g., 15 minutes)
        proc = subprocess.run(cmd, cwd=os.path.dirname(__file__), capture_output=True, text=True, timeout=900)
        stdout = proc.stdout or ''
        stderr = proc.stderr or ''

        result = {
            'returncode': proc.returncode,
            'stdout': stdout,
            'stderr': stderr,
        }

        if proc.returncode != 0:
            raise HTTPException(status_code=500, detail={'message': 'Scanner failed', 'result': result})

        return {'status': 'done', 'ip': ip, 'port': port, 'result': result}

    except subprocess.TimeoutExpired:
        raise HTTPException(status_code=504, detail='Scan timed out')
    except Exception as e:
        traceback.print_exc()
        raise HTTPException(status_code=500, detail=str(e))

"""Run all eight scripts and compare to their reference outputs."""
from pathlib import Path
import subprocess
import sys

if not __debug__:
    raise SystemExit('Enable assertions')
root=Path(__file__).resolve().parent
for name in ('tensor','lines','quadratic','transverse','fibers','twelve','handbook','rosin'):
    data=subprocess.check_output([sys.executable,'-B',name+'.py'],cwd=root,text=True)
    if data.splitlines()!=(root/(name+'.txt')).read_text().splitlines():
        raise SystemExit('Unexpected output in '+name+'.py')
    print(data,end='')
print('All checks passed.')

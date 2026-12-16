"""Draft a local SVG. Example: python3 scripts/draft-logo.py 'teal orbit "Nuviro"' draft.svg"""
import argparse
import os
from pathlib import Path
import subprocess
import sys

p = argparse.ArgumentParser(description=__doc__)
p.add_argument('prompt', help='Describe the mark and put any wordmark in double quotes')
p.add_argument('output', type=Path)
args = p.parse_args()
if args.output.suffix.lower() != '.svg' or args.output.exists():
    p.error('Choose an unused .svg file')
project = Path(os.environ.get('LVW_SVG', Path(__file__).resolve().parents[3] / 'ml-lab/lvw-svg'))
venv = Path.home() / '.venvs/lvw-svg-mlx/bin/python'
python = os.environ.get('LVW_PYTHON', venv if venv.is_file() else sys.executable)
if not (project / 'predict.py').is_file():
    p.error('Set LVW_SVG to the local Unlimited-Vector-Text directory')
subprocess.run([python, project / 'predict.py', 'Abstract logo ' + args.prompt, args.output.resolve()], check=True)

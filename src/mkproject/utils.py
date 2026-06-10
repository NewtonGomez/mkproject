import datetime
import json
import subprocess
import sys
from pathlib import Path
from typing import Any, Dict

# Absolute path to the JSON file, resolving symlinks
TEMPLATES_FILE = Path(__file__).resolve().parent / "assets/project_templates.json"


class ConsoleLogger:
    """Handles formatted console output with timestamps and colors."""
    
    COLORS = {
        'INFO': '\033[96m',     # Cyan
        'SUCCESS': '\033[92m',  # Green
        'WARN': '\033[93m',     # Yellow
        'ERROR': '\033[91m',    # Red
        'RESET': '\033[0m'
    }

    def __init__(self, quiet: bool = False, verbose: bool = False):
        self.quiet = quiet
        self.verbose = verbose

    def _log(self, level: str, msg: str, is_verbose_msg: bool = False) -> None:
        """Internal logging mechanism."""
        if self.quiet and level != 'ERROR':
            return
        if is_verbose_msg and not self.verbose:
            return

        now = datetime.datetime.now().strftime("%H:%M:%S")
        color = self.COLORS.get(level, self.COLORS['RESET'])
        reset = self.COLORS['RESET']
        
        print(f"[{now}] [{color} {level:<7} {reset}] {msg}")

    def info(self, msg: str, verbose_only: bool = False) -> None:
        self._log('INFO', msg, verbose_only)

    def success(self, msg: str, verbose_only: bool = False) -> None:
        self._log('SUCCESS', msg, verbose_only)

    def warn(self, msg: str, verbose_only: bool = False) -> None:
        self._log('WARN', msg, verbose_only)

    def error(self, msg: str) -> None:
        self._log('ERROR', msg)


def load_templates(logger: ConsoleLogger) -> Dict[str, Any]:
    """Loads project templates from the JSON configuration file."""
    if not TEMPLATES_FILE.exists():
        logger.error(f"File '{TEMPLATES_FILE.name}' not found.")
        logger.error(f"Expected location: {TEMPLATES_FILE.parent}")
        sys.exit(1)

    with open(TEMPLATES_FILE, 'r', encoding='utf-8') as f:
        try:
            return json.load(f)
        except json.JSONDecodeError as e:
            logger.error(f"JSON formatting error:\n{e}")
            sys.exit(1)


def run_command(cmd: list, cwd: Path, logger: ConsoleLogger) -> None:
    """Executes a terminal command safely."""
    logger.info(f"Running command: {' '.join(cmd)}", verbose_only=True)
    try:
        subprocess.run(
            cmd,
            cwd=cwd,
            check=True,
            stdout=subprocess.PIPE,
            stderr=subprocess.PIPE,
        )
    except subprocess.CalledProcessError as e:
        err_msg = e.stderr.decode('utf-8', errors='replace')
        logger.error(f"Command failed: {' '.join(cmd)}\n{err_msg}")
        sys.exit(1)
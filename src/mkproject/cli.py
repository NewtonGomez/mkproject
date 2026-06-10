import argparse
import subprocess
import sys
from pathlib import Path

# Importaciones relativas desde los nuevos módulos
from .utils import ConsoleLogger, load_templates, run_command
from .generator import create_structure
from .github import handle_github


def main() -> None:
    """Main execution function."""
    
    # Pre-load templates to populate argparse choices dynamically
    temp_logger = ConsoleLogger(quiet=True)
    templates = load_templates(temp_logger)
    available_types = list(templates.keys())

    parser = argparse.ArgumentParser(
        description="Automated Python project and repository generator."
    )
    parser.add_argument(
        '-t', '--type', choices=available_types, required=True,
        help="Type of project to create",
    )
    parser.add_argument(
        '-n', '--name', required=True,
        help="Project name (will be normalized to snake_case)",
    )
    parser.add_argument(
        '-p', '--path', default='.',
        help="Target path for the project (default: current directory)",
    )
    parser.add_argument(
        '--private', action='store_true',
        help="Create the GitHub repository as private",
    )
    parser.add_argument(
        '--local', action='store_true',
        help="Initialize a local Git repository only (skip GitHub integration)",
    )
    parser.add_argument(
        '-c', '--code', action='store_true',
        help="Open the project in Visual Studio Code upon completion",
    )
    parser.add_argument(
        '-q', '--quiet', action='store_true',
        help="Suppress all non-error output",
    )
    parser.add_argument(
        '-v', '--verbose', action='store_true',
        help="Show detailed execution logs",
    )

    args = parser.parse_args()
    logger = ConsoleLogger(quiet=args.quiet, verbose=args.verbose)

    # Normalize project name
    args.name = args.name.strip().lower().replace(" ", "_")

    # Resolve target directory
    target_dir = Path(args.path).resolve()
    base_path = target_dir / args.name

    logger.info(f"Initializing project: {args.name}")
    logger.info(f"Target path: {base_path}")

    if base_path.exists():
        logger.error(f"Directory already exists: {base_path}")
        sys.exit(1)

    if not target_dir.exists():
        logger.error(f"Target path does not exist: {target_dir}")
        sys.exit(1)

    # 1. Create base directory
    base_path.mkdir()
    logger.success("Root directory created.")

    # 2. Create internal structure
    create_structure(base_path, args.type, args.name, templates, logger)

    # 3. Handle Git and GitHub
    if args.local:
        logger.info("Local mode enabled. Skipping GitHub integration.")
        github_handled = False
    else:
        github_handled = handle_github(args.name, base_path, args.private, logger)

    if not github_handled:
        logger.info("Initializing local Git repository only...")
        run_command(["git", "init"], cwd=base_path, logger=logger)
        run_command(["git", "add", "."], cwd=base_path, logger=logger)
        run_command(
            ["git", "commit", "-m", "Initial commit: Base structure"], 
            cwd=base_path, logger=logger
        )
        logger.success("Local Git repository configured.")

    logger.success(f"Project '{args.name}' ({args.type}) is ready.")

    # 4. Open in VS Code
    if args.code:
        logger.info("Opening in Visual Studio Code...")
        try:
            subprocess.run(
                ["code", str(base_path)], 
                check=True, 
                stdout=subprocess.DEVNULL, 
                stderr=subprocess.DEVNULL
            )
        except FileNotFoundError:
            logger.warn(
                "VS Code 'code' command not found. Ensure it is in your PATH."
            )

if __name__ == "__main__":
    main()
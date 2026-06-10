import os
import requests
from pathlib import Path
from .utils import ConsoleLogger, run_command


def handle_github(
    p_name: str, base_path: Path, is_private: bool, logger: ConsoleLogger
) -> bool:
    """Handles GitHub repository creation and initial push."""
    token = os.environ.get('GITHUB_TOKEN')
    if not token:
        logger.warn("GITHUB_TOKEN not found. Skipping GitHub integration.")
        return False

    headers = {
        "Authorization": f"token {token}",
        "Accept": "application/vnd.github.v3+json",
    }

    logger.info("Connecting to GitHub API...")
    
    # 1. Fetch current user
    user_resp = requests.get("https://api.github.com/user", headers=headers)
    if user_resp.status_code != 200:
        logger.error("GitHub authentication failed. Check your token.")
        return False

    username = user_resp.json()['login']
    logger.info(f"Authenticated as: {username}", verbose_only=True)

    # 2. Check if repository exists
    repo_url = f"https://api.github.com/repos/{username}/{p_name}"
    check_resp = requests.get(repo_url, headers=headers)

    if check_resp.status_code == 200:
        logger.warn(f"Repository '{p_name}' already exists. Using existing.")
        clone_url = check_resp.json()['clone_url']
    else:
        # 3. Create repository
        logger.info(f"Creating repository '{p_name}' on GitHub...")
        create_url = "https://api.github.com/user/repos"
        payload = {
            "name": p_name,
            "private": is_private,
            "auto_init": False,
        }
        create_resp = requests.post(create_url, headers=headers, json=payload)

        if create_resp.status_code != 201:
            logger.error(f"Failed to create repository: {create_resp.json()}")
            return False

        clone_url = create_resp.json()['clone_url']
        logger.success("Remote repository created successfully.")

    # 4. Configure local Git and push
    logger.info("Initializing Git and pushing initial commit...")
    run_command(["git", "init"], cwd=base_path, logger=logger)
    run_command(["git", "add", "."], cwd=base_path, logger=logger)
    run_command(
        ["git", "commit", "-m", "Initial commit: Base structure"],
        cwd=base_path, logger=logger
    )
    run_command(["git", "branch", "-M", "main"], cwd=base_path, logger=logger)
    run_command(
        ["git", "remote", "add", "origin", clone_url], 
        cwd=base_path, logger=logger
    )
    run_command(
        ["git", "push", "-u", "origin", "main"], 
        cwd=base_path, logger=logger
    )

    logger.success("Project successfully pushed to GitHub.")
    return True
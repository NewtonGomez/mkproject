from pathlib import Path
from .utils import ConsoleLogger


def create_structure(
    base_path: Path, p_type: str, p_name: str, templates: dict, 
    logger: ConsoleLogger
) -> None:
    """Creates the base directory and file structure for the project."""
    logger.info(f"Building structure for project type: '{p_type}'")
    structure = templates[p_type]

    # Create directories
    for directory in structure.get('dirs', []):
        dir_name = directory.replace("{name}", p_name)
        dir_path = base_path / dir_name
        dir_path.mkdir(parents=True, exist_ok=True)
        
        logger.info(f"Created directory: {dir_name}", verbose_only=True)

        # Create a .gitkeep in critical empty directories
        valid_keeps = ['data', 'models', 'logs']
        if any(k in dir_name for k in valid_keeps):
            (dir_path / '.gitkeep').touch()

    # Create files
    for file_name, content in structure.get('files', {}).items():
        file_path = base_path / file_name
        with open(file_path, 'w', encoding='utf-8') as f:
            f.write(content.replace("{name}", p_name))
        logger.info(f"Created file: {file_name}", verbose_only=True)
        
    logger.success("Directories and base files created.")
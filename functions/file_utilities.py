from pathlib import Path

def resolve_and_validate_path(working_directory, relative_path):
    """
    Resolves a path and verifies it's within the working directory.
    Returns a Path object or raises an error.
    """
    # Assumes this script is in a subdirectory of the project root
    script_anchor_dir = Path(__file__).parent.parent.resolve()
    working_dir_path = (script_anchor_dir / working_directory).resolve(strict=True)

    # Security check 1: Ensure working_directory is a child of the anchor
    working_dir_path.relative_to(script_anchor_dir)

    target_path = (working_dir_path / relative_path).resolve()

    # Security check 2: Ensure the final path is a child of the working directory
    target_path.relative_to(working_dir_path)

    return target_path
import os
from pathlib import Path
from functions.file_utilities import resolve_and_validate_path

def get_file_content(working_directory, file_path):
    try:
        target_path = resolve_and_validate_path(working_directory, file_path)

        # confirm target_path is a directory
        if not target_path.is_file():
            return f'Error: File not found or is not a regular file: "{file_path}"'

        max_bytes = int(os.environ.get("MAX_FILE_CONTENT_CHARACTERS"))
        file_content = Path(target_path).read_text()
        if len(file_content) > max_bytes:
            file_content = file_content[:max_bytes] + f'[...File "{file_path}" truncated at {max_bytes} characters].'
            return file_content
        return file_content

    except FileNotFoundError:
        # This can be triggered by .resolve() if a path component doesn't exist.
        return f'Error: The path "{working_directory}/{file_path}" does not exist.'
    except TypeError:
        return f'Error: Confirm "MAX_FILE_CONTENT_BYTES" in .env is an integer value.'
    except ValueError:
        # This is triggered by .relative_to() for a path outside the anchor.
        return f'Error: Cannot read "{file_path}" as it is outside the permitted working directory'
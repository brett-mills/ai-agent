from functions.file_utilities import resolve_and_validate_path


def write_file(working_directory, file_path, content):
    try:
        target_path = resolve_and_validate_path(working_directory, file_path)

        # If the target is a directory, we should not overwrite it with a file.
        if target_path.is_dir():
            return f'Error: Cannot write to "{file_path}" as it is a directory.'

        # Create the parent directory if it doesn't exist.
        target_path.parent.mkdir(parents=True, exist_ok=True)

        # Write the content to the file.
        target_path.write_text(content, encoding="utf-8")

        return f'Successfully wrote to "{file_path}" ({len(content)} characters written)'
    except FileNotFoundError:
        return f'Error: The base directory "{working_directory}" does not exist.'
    except ValueError as e:
        return f'Error: Cannot write to "{file_path}" as it is outside the permitted working directory'
    except PermissionError:
        return f'Error: Permission denied. You may not have the rights to write to "{file_path}".'
    except OSError as e:
        return f'Error: An operating system error occurred. Details: {e}'
    except Exception as e:
        return f'Error: An unexpected error occurred: {e}'
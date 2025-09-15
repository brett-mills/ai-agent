from functions.file_utilities import resolve_and_validate_path

def get_files_info(working_directory, directory="."):
    try:
        target_path = resolve_and_validate_path(working_directory, directory)

        # confirm target_path is a directory
        if not target_path.is_dir():
            return f'Error: "{directory}" is not a directory within {working_directory}'

        dir_content = []
        for item in target_path.iterdir():
            is_item_dir = item.is_dir()
            item_size = item.stat().st_size
            dir_content.append(f"- {item.name}: file_size={item_size} bytes, is_dir={is_item_dir}")

        return "\n".join(dir_content)
    except FileNotFoundError:
        # This can be triggered by .resolve() if a path component doesn't exist.
        return f'Error: The path "{working_directory}/{directory}" does not exist.'
    except ValueError:
        # This is triggered by .relative_to() for a path outside the anchor.
        return f'Error: Cannot list "{directory}" as it is outside the permitted working directory'
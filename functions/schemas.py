from google.genai import types

ALL_SCHEMAS = [
        types.FunctionDeclaration(
            name="get_files_info",
            description="Lists files in the specified directory along with their sizes, constrained to the working directory.",
            parameters=types.Schema(
                type=types.Type.OBJECT,
                properties={
                    "directory": types.Schema(
                        type=types.Type.STRING,
                        description="The directory to list files from, relative to the working directory. If not provided, lists files in the working directory itself.",
                    ),
                },
                required=["directory"],
            ),
        ),
        types.FunctionDeclaration(
            name="get_file_content",
            description="Retrieve the content of a file, constrained to the working directory.",
            parameters=types.Schema(
                type=types.Type.OBJECT,
                properties={
                    "file_path": types.Schema(
                        type=types.Type.STRING,
                        description="Path to the file for which you want to retrieve the content.  If the file content exceeds 10,000 characters then it's truncated.  If the request fails, then an error is returned detailing why it failed.",
                    ),
                },
                required=["file_path"],
            ),
        ),
        types.FunctionDeclaration(
            name="write_file",
            description="Write text content to a file, constrained to the working directory.",
            parameters=types.Schema(
                type=types.Type.OBJECT,
                properties={
                    "file_path": types.Schema(
                        type=types.Type.STRING,
                        description="Path of the file where you want to write the content.  If the request fails, then an error is returned detailing why it failed.",
                    ),
                    "content": types.Schema(
                        type=types.Type.STRING,
                        description="The text content you want to write.",
                    ),
                },
                required=["file_path", "content"],
            ),
        ),
        types.FunctionDeclaration(
            name="run_python_file",
            description="Run a python file, constrained to the working directory.",
            parameters=types.Schema(
                type=types.Type.OBJECT,
                properties={
                    "file_path": types.Schema(
                        type=types.Type.STRING,
                        description="Path to the Python file you want to run.  Stdout and Stderr are capture and output as strings.  If the request fails, then an error is returned detailing why it failed.",
                    ),
                    "args": types.Schema(
                        type=types.Type.ARRAY,
                        description="The arguments to pass to the python file.",
                        items=types.Schema(type=types.Type.STRING),
                    ),
                },
                required=["file_path"],
            ),
        ),
    ]
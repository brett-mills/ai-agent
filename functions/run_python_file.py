import sys
import subprocess
from pathlib import Path
from functions.file_utilities import resolve_and_validate_path

def run_python_file(working_directory, file_path, args=[]):
    try:
        target_path = resolve_and_validate_path(working_directory, file_path)

        # we expect to run a Python file
        if target_path.suffix != ".py":
            return f'Error: "{file_path}" is not a Python file.'

        # 
        if not target_path.is_file():
            return f'Error: File "{file_path}" not found.'
        
        # Guardrail to set the current working directory
        execution_cwd = target_path.parent

        # Command we want to run
        command = [sys.executable, str(target_path)]

        # Append any arguments or nothing
        command += (args or [])

        result = subprocess.run(
            args=command,           # command to run
            cwd=execution_cwd,      # enforce working directory
            capture_output=True,    # capture output to a pipe
            text=True,              # output stdout/stderr as text
            timeout=30              # our critical 30-second guardrail
        )

        # Use a list to build the parts of our final output string.
        output_parts = []

        # Capture both stdout and stderr
        if result.stdout:
            output_parts.append(f"STDOUT:\n{result.stdout}")
        if result.stderr:
            output_parts.append(f"STDERR:\n{result.stderr}")

        # Now, check the exit code and append its message if needed.
        if result.returncode != 0:
            output_parts.append(f"Process exited with code {result.returncode}")
        
        # Finally, assemble the return string.
        if not output_parts:
            return "No output produced."
        else:
            # Join all the collected parts with a newline for clean formatting.
            return "\n".join(output_parts)
    except FileNotFoundError:
        return f'Error: File "{file_path}" not found.'
    except ValueError:
        full_path = Path(working_directory) / file_path
        return f'Error: Cannot execute "{file_path}" as it is outside the permitted working directory'
    except Exception as e:
        # This correctly matches the requirement.
        return f"Error: executing Python file: {e}"

from google.genai import types
from functions.call_function import call_function

def process_model_response(model_response, messages, verbose):
    tool_parts = []

    if model_response.candidates:
        for candidate in model_response.candidates:
            # note: candidate.content is already well-formed and appended directly
            messages.append(candidate.content)

            # check if model wants to call a tool or multiple tools
            if candidate.content.parts:

                # examine each part in candidate.content.parts
                # if text only, print out text and continue
                # otherwise, call the tool and append the result to tool_parts
                for part in candidate.content.parts:

                    if not part.function_call:
                        print(f"Model: {part.text}")
                        continue

                    # note we are calling a tool
                    print(f"Tool call: {part.function_call.name}({part.function_call.args})")
                    function_call_result = call_function(part.function_call, verbose)
                    result = function_call_result.parts[0].function_response.response

                    # function call failed
                    if not result:
                        raise Exception(f"Function call {part.function_call.name} failed")

                    # function call succeeded
                    # print out result if verbose
                    if verbose:
                        print(f"-> {result}")

                    # append result to tool_parts
                    tool_parts.append(types.Part(
                        function_response=types.FunctionResponse(
                            name=part.function_call.name,
                            response={"result": result}
                        )
                    ))

                # if parts_result is empty, then no tools were called so we're done
                if len(tool_parts) == 0:
                    return {
                        "model_messages": messages,
                        "is_finished": True
                    }

                # otherwise, append parts_result to messages
                messages.append(types.Content(role="tool", parts=tool_parts))
            else:
                # otherwise, show the response text
                print(f"Response:\n{model_response.text}")

    return {
        "model_messages": messages,
        "is_finished": False
    }
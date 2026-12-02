import ollama

from tools import AVAILABLE_FUNCTIONS, TOOLS


MODEL = "qwen3:4b"

SYSTEM_PROMPT = """\
You are MyLocalAgent, an intelligent AI assistant.

Your responsibilities:
1. Understand the user's questions.
2. Reason about the task.
3. Use available tools when necessary.
4. Save information when explicitly requested.
5. Retrieve saved notes when requested.
6. Provide clear and accurate responses.

You must not claim that an action was completed unless the relevant tool has
successfully executed.

You operate using a locally installed AI model.
"""


def run_agent(user_input, conversation_history):
    """Send a user message to the model and execute any requested tools."""
    history_start = len(conversation_history)
    completed = False
    conversation_history.append({"role": "user", "content": user_input})

    try:
        while True:
            response = ollama.chat(
                model=MODEL,
                messages=[
                    {"role": "system", "content": SYSTEM_PROMPT},
                    *conversation_history,
                ],
                tools=TOOLS,
            )

            message = response.message
            tool_calls = getattr(message, "tool_calls", None)

            if not tool_calls:
                conversation_history.append(
                    {"role": "assistant", "content": message.content}
                )
                completed = True
                return message.content

            conversation_history.append(message)

            for tool_call in tool_calls:
                function_name = tool_call.function.name
                arguments = tool_call.function.arguments

                if function_name not in AVAILABLE_FUNCTIONS:
                    result = "Error: Tool not available."
                else:
                    function = AVAILABLE_FUNCTIONS[function_name]
                    result = function(**arguments)

                conversation_history.append(
                    {
                        "role": "tool",
                        "name": function_name,
                        "content": str(result),
                    }
                )
    finally:
        if not completed:
            del conversation_history[history_start:]

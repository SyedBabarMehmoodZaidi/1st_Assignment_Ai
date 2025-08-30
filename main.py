import chainlit as cl
from agents import Runner, set_tracing_disabled
from my_agents.teacher_agent import gemini_agent

set_tracing_disabled(True)

@cl.on_message
async def main(message: cl.Message):
    user_input = message.content

    # Debug: show user input
    print(user_input)

    try:
        res = await Runner.run(
            starting_agent=gemini_agent,
            input=user_input,
        )

        # Debug: show raw response
        print(res)

        if hasattr(res, "final_output") and res.final_output:
            await cl.Message(content=res.final_output).send()
        else:
            await cl.Message(content="⚠️ No output returned from agent.").send()

    except Exception as e:
        print("❌ Error:", e)
        await cl.Message(content=f"Error: {e}").send()

import os
from dotenv import load_dotenv
from agents import Agent,Runner, set_tracing_disabled
from agents.extensions.models.litellm_model import LitellmModel
import litellm
import rich
#--------------------------------------
load_dotenv()
set_tracing_disabled(True)
litellm.disable_aiohttp_transport=True

GEMINI_API_KEY = os.getenv("GEMINI_API_KEY")

agent = Agent(
    name="my agent",
    instructions="you are a helpful assistant",
    model=LitellmModel(model="gemini/gemini-2.0-flash", api_key=GEMINI_API_KEY)

)
result = Runner.run_sync(agent,"hi")
rich.print(result.final_output)



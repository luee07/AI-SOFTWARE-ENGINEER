from pydantic import SecretStr
from langchain_openai import ChatOpenAI

from core.config import get_env
from core.tools import TOOLS

llm = ChatOpenAI(
    base_url="https://integrate.api.nvidia.com/v1",
    api_key=SecretStr(get_env("NVIDIA_API_KEY")),
    model=get_env("MODEL"),
    temperature=0,
)

llm = llm.bind_tools(TOOLS)
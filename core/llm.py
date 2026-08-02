from pydantic import SecretStr
from langchain_openai import ChatOpenAI

from core.config import get_env

llm = ChatOpenAI(
    base_url="https://integrate.api.nvidia.com/v1",
    api_key=SecretStr(get_env("NVIDIA_API_KEY")),
    model=get_env("MODEL"),
    temperature=0,
)
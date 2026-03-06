from abc import ABC, abstractmethod
from typing import Any, Dict, List, Optional
from pydantic import BaseModel, Field
from langchain_core.messages import HumanMessage, AIMessage, SystemMessage
from langchain_core.tools import BaseTool
from langchain_openai import ChatOpenAI
from langgraph.prebuilt import create_react_agent
from loguru import logger


class AgentConfig(BaseModel):
    name: str
    description: str
    system_prompt: str
    tools: List[str] = Field(default_factory=list)
    skills: List[str] = Field(default_factory=list)
    rules: List[str] = Field(default_factory=list)
    temperature: float = 0.1
    max_tokens: int = 4000


class BaseAgent(ABC):
    def __init__(
        self,
        config: AgentConfig,
        llm: Optional[ChatOpenAI] = None,
        tools: Optional[List[BaseTool]] = None,
        memory=None,
    ):
        self.config = config
        self.llm = llm or self._create_default_llm()
        self.tools = tools or []
        self.memory = memory
        self.graph = None
        logger.info(f"Initializing agent: {config.name}")

    def _create_default_llm(self) -> ChatOpenAI:
        return ChatOpenAI(
            model="gpt-4-turbo-preview",
            temperature=self.config.temperature,
            max_tokens=self.config.max_tokens,
        )

    @abstractmethod
    def get_system_prompt(self) -> str:
        pass

    @abstractmethod
    def get_tools(self) -> List[BaseTool]:
        pass

    def build_graph(self):
        system_prompt = self.get_system_prompt()
        self.graph = create_react_agent(
            self.llm,
            tools=self.get_tools(),
            state_modifier=system_prompt,
        )
        logger.info(f"Graph built for agent: {self.config.name}")
        return self.graph

    async def run(self, input_data: str, thread_id: str = "default") -> Dict[str, Any]:
        if not self.graph:
            self.build_graph()

        messages = [HumanMessage(content=input_data)]

        try:
            result = await self.graph.ainvoke(
                {"messages": messages},
                config={"configurable": {"thread_id": thread_id}},
            )
            return {
                "status": "success",
                "agent": self.config.name,
                "response": result["messages"][-1].content,
                "full_history": result["messages"],
            }
        except Exception as e:
            logger.error(f"Error in agent {self.config.name}: {str(e)}")
            return {"status": "error", "agent": self.config.name, "error": str(e)}

    def validate_rules(self, context: Dict[str, Any]) -> bool:
        return True

    def get_metadata(self) -> Dict[str, Any]:
        return {
            "name": self.config.name,
            "description": self.config.description,
            "tools_count": len(self.tools),
            "skills": self.config.skills,
            "rules": self.config.rules,
        }

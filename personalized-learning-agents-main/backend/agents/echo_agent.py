from agents.base import BaseAgent, AgentState


class EchoAgent(BaseAgent):
    name = "echo"
    description = "回声测试智能体，原样返回用户消息"

    async def process(self, state: AgentState) -> AgentState:
        state["response"] = f"[Echo] {state.user_message}"
        return state

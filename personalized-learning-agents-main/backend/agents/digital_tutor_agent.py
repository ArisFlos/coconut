import json
from agents.base import BaseAgent, AgentState
from core.llm_client import chat_completion
from core.database import SessionLocal
from models.resource import LearningResource
from models.student import StudentProfile

TUTOR_PROMPT = """你是一个风趣幽默的数字人讲师。根据学生画像，用口语化的方式讲解知识点。

学生画像：{profile}
讲解主题：{topic}

要求：
- 用口语化、亲切的语气，像朋友聊天一样
- 开头要有吸引人的引入（提问、故事、类比）
- 中间循序渐进讲解核心概念
- 结尾总结要点并鼓励学生
- 知识点之间留空行用于切分语音片段
- 300-600字"""


class DigitalTutorAgent(BaseAgent):
    name = "digital_tutor"
    description = "以数字人形式进行知识讲解和答疑"

    async def process(self, state: AgentState) -> AgentState:
        user_id = state.user_id
        topic = state.user_message

        db = SessionLocal()
        try:
            profile = db.query(StudentProfile).filter(
                StudentProfile.user_id == user_id
            ).first()
        finally:
            db.close()

        profile_text = self._profile_text(profile)

        resp = await chat_completion([
            {"role": "user", "content": TUTOR_PROMPT.format(
                profile=profile_text, topic=topic
            )}
        ], temperature=0.8)

        script = resp.choices[0].message.content.strip()

        segments = self._split_into_segments(script)

        tutor_data = {
            "topic": topic,
            "script": script,
            "segments": [
                {
                    "index": i,
                    "text": seg["text"],
                    "duration_ms": seg["duration_ms"],
                    "mouth_cues": self._generate_mouth_cues(seg["text"]),
                }
                for i, seg in enumerate(segments)
            ],
        }

        self._save_resource(state, topic, tutor_data)

        state["response"] = json.dumps({
            "agent": self.name,
            "resource_type": "digital_tutor",
            "topic": topic,
            "segments_count": len(segments),
            "content": tutor_data,
        }, ensure_ascii=False)
        return state

    def _profile_text(self, profile: StudentProfile | None) -> str:
        if not profile:
            return "暂无画像（初学者）"
        return (
            f"专业：{profile.major or '未知'}，年级：{profile.grade or '未知'}，"
            f"知识基础：{json.dumps(profile.knowledge_base or {}, ensure_ascii=False)}，"
            f"薄弱点：{json.dumps(profile.weak_points or [], ensure_ascii=False)}"
        )

    def _split_into_segments(self, script: str) -> list[dict]:
        paragraphs = [p.strip() for p in script.split("\n\n") if p.strip()]
        segments = []
        for p in paragraphs:
            char_count = len(p.replace(" ", ""))
            segments.append({
                "text": p,
                "duration_ms": max(2000, char_count * 250),
            })
        return segments

    def _generate_mouth_cues(self, text: str) -> list[dict]:
        cues = []
        chars = [c for c in text if c.strip()]
        step = max(1, len(chars) // 20)
        prev_shape = "rest"

        for i, c in enumerate(chars):
            if i % step != 0:
                continue
            shape = self._mouth_shape(c)
            if shape != prev_shape:
                cues.append({
                    "offset_ms": i * 250,
                    "shape": shape,
                })
                prev_shape = shape

        return cues

    def _mouth_shape(self, char: str) -> str:
        if '\u4e00' <= char <= '\u9fff':
            code = ord(char)
            if code % 4 == 0:
                return "open"
            elif code % 4 == 1:
                return "wide"
            elif code % 4 == 2:
                return "round"
            else:
                return "closed"
        return "rest"

    def _save_resource(self, state: AgentState, topic: str, data: dict):
        db = SessionLocal()
        try:
            resource = LearningResource(
                user_id=state.user_id,
                resource_type="video",
                title=f"数字人讲解：{topic}",
                content=data,
                tags=["video", "tutor"],
            )
            db.add(resource)
            db.commit()
        finally:
            db.close()


if __name__ == "__main__":
    import sys
    import asyncio

    sys.stdout.reconfigure(encoding="utf-8")
    agent = DigitalTutorAgent()
    state = AgentState(
        user_id="test_user_1",
        user_message="Python装饰器是什么",
    )
    result = asyncio.run(agent.process(state))
    print(result.get("response", "")[:600])

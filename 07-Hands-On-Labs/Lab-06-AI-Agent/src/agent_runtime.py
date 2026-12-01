"""Lab 06: Stateful Agent Thread Store with Ownership & Windowed Memory."""

from __future__ import annotations

from dataclasses import dataclass, field


@dataclass
class AgentThread:
    thread_id: str
    owner_user_id: str
    messages: list[dict[str, str]] = field(default_factory=list)


class AgentThreadStore:
    def __init__(self, max_messages: int = 6) -> None:
        self._threads: dict[str, AgentThread] = {}
        self.max_messages = max_messages

    def create_thread(self, thread_id: str, owner_user_id: str) -> AgentThread:
        t = AgentThread(thread_id=thread_id, owner_user_id=owner_user_id)
        self._threads[thread_id] = t
        return t

    def add_message(self, thread_id: str, user_id: str, role: str, content: str) -> list[dict[str, str]]:
        t = self._threads[thread_id]
        if t.owner_user_id != user_id:
            raise PermissionError(f"User {user_id!r} cannot access thread {thread_id!r}")
        t.messages.append({"role": role, "content": content})
        if len(t.messages) > self.max_messages:
            t.messages = t.messages[-self.max_messages :]
        return list(t.messages)


if __name__ == "__main__":
    store = AgentThreadStore(max_messages=4)
    store.create_thread("t-1", "alice")
    store.add_message("t-1", "alice", "user", "Hi, check my order #1042")
    print("Thread messages:", store.add_message("t-1", "alice", "assistant", "Order #1042 is shipped."))

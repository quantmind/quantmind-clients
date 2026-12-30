from __future__ import annotations

from dataclasses import dataclass
from datetime import datetime
from typing import Any, ClassVar

from typing_extensions import Annotated, Doc

from .components import Cursor, Limit, Manager, Search
from .schema import (
    AiAgent,
    AiAgentVersion,
    AiModel,
    AiSessionSummary,
    AiUsage,
    AiUsageGroup,
    AiUsageInterval,
    AiUsageRecord,
    PublicAiAgent,
    PublicAiTool,
)
from .utils import compact_dict


@dataclass
class Ai(Manager):
    """Manage AI models, tools and agents, and read the chat sessions and the usage"""

    path: ClassVar[str] = "ai"

    async def models(
        self, *, search: Search = None, limit: Limit = None, cursor: Cursor = None
    ) -> list[AiModel]:
        """List models"""
        data = await self.cli.get(
            f"{self.url}/models",
            params=compact_dict(search=search, limit=limit, cursor=cursor),
        )
        return [AiModel(**m) for m in data]

    async def get_model(self, model_id: str) -> AiModel:
        """Get a model"""
        data = await self.cli.get(f"{self.url}/models/{model_id}")
        return AiModel(**data)

    async def tools(self) -> list[PublicAiTool]:
        """List tools"""
        data = await self.cli.get(f"{self.url}/tools")
        return [PublicAiTool(**t) for t in data]

    async def agents(
        self, *, search: Search = None, limit: Limit = None, cursor: Cursor = None
    ) -> list[PublicAiAgent]:
        """List agents to chat with"""
        data = await self.cli.get(
            f"{self.url}/chat/agents",
            params=compact_dict(search=search, limit=limit, cursor=cursor),
        )
        return [PublicAiAgent(**a) for a in data]

    async def get_agent(self, agent_id: str) -> PublicAiAgent:
        """Get an agent to chat with"""
        data = await self.cli.get(f"{self.url}/chat/agents/{agent_id}")
        return PublicAiAgent(**data)

    async def chat_sessions(
        self,
        *,
        agent_id: Annotated[
            str | None, Doc("Only the chat sessions with this agent")
        ] = None,
        limit: Limit = None,
        cursor: Cursor = None,
    ) -> list[AiSessionSummary]:
        """List chat sessions"""
        data = await self.cli.get(
            f"{self.url}/chat/sessions",
            params=compact_dict(agent_id=agent_id, limit=limit, cursor=cursor),
        )
        return [AiSessionSummary(**s) for s in data]

    async def org_agents(
        self,
        *,
        enabled: Annotated[
            bool | None, Doc("Only the enabled, or only the disabled agents")
        ] = None,
        search: Search = None,
        limit: Limit = None,
        cursor: Cursor = None,
    ) -> list[AiAgent]:
        """List the agents of the organization"""
        data = await self.cli.get(
            f"{self.url}/agents",
            params=compact_dict(
                enabled=enabled, search=search, limit=limit, cursor=cursor
            ),
        )
        return [AiAgent(**a) for a in data]

    async def create_org_agent(self, **data: Any) -> AiAgent:
        """Create an agent"""
        payload = await self.cli.post(f"{self.url}/agents", json=data)
        return AiAgent(**payload)

    async def get_org_agent(self, agent_id: str) -> AiAgent:
        """Get an agent of the organization"""
        data = await self.cli.get(f"{self.url}/agents/{agent_id}")
        return AiAgent(**data)

    async def update_org_agent(self, agent_id: str, **data: Any) -> AiAgent:
        """Update an agent"""
        payload = await self.cli.patch(f"{self.url}/agents/{agent_id}", json=data)
        return AiAgent(**payload)

    async def org_agent_versions(
        self, agent_id: str, *, limit: Limit = None, cursor: Cursor = None
    ) -> list[AiAgentVersion]:
        """List agent versions"""
        data = await self.cli.get(
            f"{self.url}/agents/{agent_id}/versions",
            params=compact_dict(limit=limit, cursor=cursor),
        )
        return [AiAgentVersion(**v) for v in data]

    async def create_org_agent_version(
        self, agent_id: str, **data: Any
    ) -> AiAgentVersion:
        """Add an agent version"""
        payload = await self.cli.post(
            f"{self.url}/agents/{agent_id}/versions", json=data
        )
        return AiAgentVersion(**payload)

    async def set_org_agent_version(self, agent_id: str, version: int) -> AiAgent:
        """Set the current agent version"""
        payload = await self.cli.put(
            f"{self.url}/agents/{agent_id}/version", json=dict(version=version)
        )
        return AiAgent(**payload)

    async def org_usage(
        self,
        *,
        user_id: Annotated[str | None, Doc("Only the usage of this user")] = None,
        agent_id: Annotated[str | None, Doc("Only the usage of this agent")] = None,
        model_id: Annotated[str | None, Doc("Only the usage of this model")] = None,
        session_id: Annotated[
            str | None, Doc("Only the usage of this chat session")
        ] = None,
        start: Annotated[
            datetime | None, Doc("Only the usage from this time, included")
        ] = None,
        end: Annotated[
            datetime | None, Doc("Only the usage before this time, excluded")
        ] = None,
        group_by: Annotated[
            list[AiUsageGroup] | None,
            Doc("Total the usage by these, a single total when empty"),
        ] = None,
        interval: Annotated[
            AiUsageInterval | None,
            Doc(
                "Total the usage over periods of this length, "
                "over the whole time when unspecified"
            ),
        ] = None,
    ) -> list[AiUsage]:
        """AI usage totals of the organization"""
        data = await self.cli.get(
            f"{self.url}/usage",
            params=compact_dict(
                user_id=user_id,
                agent_id=agent_id,
                model_id=model_id,
                session_id=session_id,
                start=start.isoformat() if start else None,
                end=end.isoformat() if end else None,
                group_by=group_by,
                interval=interval,
            ),
        )
        return [AiUsage(**u) for u in data]

    async def org_usage_records(
        self,
        *,
        user_id: Annotated[str | None, Doc("Only the usage of this user")] = None,
        agent_id: Annotated[str | None, Doc("Only the usage of this agent")] = None,
        model_id: Annotated[str | None, Doc("Only the usage of this model")] = None,
        session_id: Annotated[
            str | None, Doc("Only the usage of this chat session")
        ] = None,
        start: Annotated[
            datetime | None, Doc("Only the usage from this time, included")
        ] = None,
        end: Annotated[
            datetime | None, Doc("Only the usage before this time, excluded")
        ] = None,
        limit: Limit = None,
        cursor: Cursor = None,
    ) -> list[AiUsageRecord]:
        """List the AI usage of the organization"""
        data = await self.cli.get(
            f"{self.url}/usage/records",
            params=compact_dict(
                user_id=user_id,
                agent_id=agent_id,
                model_id=model_id,
                session_id=session_id,
                start=start.isoformat() if start else None,
                end=end.isoformat() if end else None,
                limit=limit,
                cursor=cursor,
            ),
        )
        return [AiUsageRecord(**r) for r in data]

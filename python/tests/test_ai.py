import pytest

from metablock import Metablock
from metablock.schema import AiUsageGroup, AiUsageInterval

pytestmark = pytest.mark.asyncio(loop_scope="module")


async def test_list_models(cli: Metablock) -> None:
    models = await cli.ai.models()
    assert isinstance(models, list)


async def test_get_model(cli: Metablock) -> None:
    models = await cli.ai.models()
    if not models:
        pytest.skip("no models")
    model = await cli.ai.get_model(models[0].id)
    assert model.id == models[0].id


async def test_list_tools(cli: Metablock) -> None:
    tools = await cli.ai.tools()
    assert isinstance(tools, list)


async def test_list_agents(cli: Metablock) -> None:
    agents = await cli.ai.agents()
    assert isinstance(agents, list)


async def test_get_agent(cli: Metablock) -> None:
    agents = await cli.ai.agents()
    if not agents:
        pytest.skip("no agents")
    agent = await cli.ai.get_agent(agents[0].id)
    assert agent.id == agents[0].id


async def test_chat_sessions(cli: Metablock) -> None:
    sessions = await cli.ai.chat_sessions(limit=10)
    assert isinstance(sessions, list)


async def test_list_org_agents(cli: Metablock) -> None:
    agents = await cli.ai.org_agents()
    assert isinstance(agents, list)


async def test_get_org_agent(cli: Metablock) -> None:
    agents = await cli.ai.org_agents()
    if not agents:
        pytest.skip("organization has no agents")
    agent = await cli.ai.get_org_agent(agents[0].id)
    assert agent.id == agents[0].id


async def test_org_agent_versions(cli: Metablock) -> None:
    agents = await cli.ai.org_agents()
    if not agents:
        pytest.skip("organization has no agents")
    versions = await cli.ai.org_agent_versions(agents[0].id)
    assert isinstance(versions, list)


async def test_org_usage(cli: Metablock) -> None:
    usage = await cli.ai.org_usage(
        group_by=[AiUsageGroup.agent, AiUsageGroup.model],
        interval=AiUsageInterval.month,
    )
    assert isinstance(usage, list)


async def test_org_usage_records(cli: Metablock) -> None:
    records = await cli.ai.org_usage_records(limit=10)
    assert isinstance(records, list)

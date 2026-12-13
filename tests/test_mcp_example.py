import json
from pathlib import Path


def test_mcp_example_lists_all_official_registry_images():
    config = json.loads(Path('.mcp.json.example').read_text())
    servers = config['mcpServers']
    images = {
        arg for server in servers.values() for arg in server['args']
        if arg.startswith('ghcr.io/')
    }
    assert images == {
        'ghcr.io/rxlee123/agent-ci-mcp-server:1.0.0',
        'ghcr.io/rxlee123/mcp-guard-mcp-server:1.0.0',
        'ghcr.io/rxlee123/rag-eval-mcp-server:1.0.0',
        'ghcr.io/rxlee123/mcp-migration-report:1.0.1',
        'ghcr.io/rxlee123/repomemguard:1.0.0',
        'ghcr.io/rxlee123/llm-cost-mcp-server:1.0.0',
        'ghcr.io/rxlee123/prompt-diff-mcp-server:1.0.0',
        'ghcr.io/rxlee123/agent-trace-mcp-server:1.0.0',
        'ghcr.io/rxlee123/mcp-server-starter-core:1.0.0',
        'ghcr.io/rxlee123/agent-eval-mcp-server:1.0.0',
    }
    assert len(servers) == 10

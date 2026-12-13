import json
from pathlib import Path

import pytest

from src.check_server import request, verify


def test_clients_share_server():
    cursor = json.loads(Path('.cursor/mcp.json').read_text())
    assert cursor == json.loads(Path('claude_desktop_config.json').read_text())
    config = cursor['mcpServers']['agent-ci']
    assert config['command'] == 'uvx'
    assert config['args'] == ['--from', 'git+https://github.com/rxlee123/agent-ci-mcp-server@v1.0.0', 'agent-ci-mcp']


def test_notification_has_no_id():
    assert 'id' not in json.loads(request(None, 'notifications/initialized'))


@pytest.mark.parametrize('change', ['rpc_error', 'missing_tool', 'failed_gate', 'tool_error', 'wrong_version', 'reordered'])
def test_reject_bad_server(change):
    tools = ['lint_mcp_manifest', 'audit_llm_cost', 'score_rag_retrieval', 'eval_agent_regression']
    init = {'protocolVersion': '2025-06-18', 'capabilities': {'tools': {}}}
    listing = {'tools': [{'name': tool} for tool in tools]}
    result = {'structuredContent': {'status': 'pass'}}
    replies = [{'id': i, 'jsonrpc': '2.0', 'result': data}
               for i, data in enumerate([init, listing, result], 1)]
    verify('\n'.join(map(json.dumps, replies)))
    if change == 'rpc_error':
        replies[0]['error'] = {'code': -32600}
    elif change == 'missing_tool':
        listing['tools'].pop()
    elif change == 'failed_gate':
        result['structuredContent']['status'] = 'fail'
    elif change == 'tool_error':
        result['isError'] = True
    elif change == 'wrong_version':
        init['protocolVersion'] = 'unknown'
    else:
        replies.reverse()
    with pytest.raises(ValueError):
        verify('\n'.join(map(json.dumps, replies)))

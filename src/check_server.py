"""Exercise the released MCP server over stdio with the project's actual manifest."""
import json
import subprocess
from pathlib import Path


def request(i, method, **params):
    msg = {'jsonrpc': '2.0', 'method': method, 'params': params}
    if i is not None:
        msg['id'] = i
    return json.dumps(msg) + '\n'


def verify(output):
    replies = [json.loads(line) for line in output.splitlines()]
    if [r.get('id') for r in replies] != [1, 2, 3] or any(
        r.get('jsonrpc') != '2.0' or 'error' in r for r in replies
    ):
        raise ValueError('Invalid JSON-RPC response sequence')
    init, listing, lint = [r['result'] for r in replies]
    if init['protocolVersion'] != '2025-06-18' or 'tools' not in init['capabilities']:
        raise ValueError('MCP handshake failed')
    expected = {'lint_mcp_manifest', 'audit_llm_cost', 'score_rag_retrieval', 'eval_agent_regression'}
    if not expected <= {tool['name'] for tool in listing['tools']}:
        raise ValueError('MCP tools missing')
    if lint.get('isError') or lint['structuredContent']['status'] != 'pass':
        raise ValueError('MCP manifest check failed; inspect make contract')


def main():
    args = {key: json.loads(Path(f'examples/tools-{key}.json').read_text(encoding='utf-8'))
            for key in ('manifest', 'baseline')}
    args = {key: value.get('result', value) for key, value in args.items()}
    messages = (
        request(1, 'initialize', protocolVersion='2025-06-18', capabilities={},
                clientInfo={'name': 'agent-ci-template', 'version': '1.0.0'})
        + request(None, 'notifications/initialized')
        + request(2, 'tools/list')
        + request(3, 'tools/call', name='lint_mcp_manifest', arguments=args)
    )
    result = subprocess.run(['agent-ci-mcp'], input=messages, text=True,
                            stdout=subprocess.PIPE, check=True, timeout=15)
    verify(result.stdout)
    print('MCP handshake, four tools and manifest lint: pass')


if __name__ == '__main__':
    main()

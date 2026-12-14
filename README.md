# Production AI Agent & MCP CI/CD Starter Template

**[Use this template](https://github.com/rxlee123/ai-agent-ci-template/generate)** to run four regression gates and a real MCP stdio check on each push and pull request. Start with recorded JSON, not API keys. No paid service, model calls or deployment permissions required.

## Run locally

Clone your new repo, then run from its root (Python 3.12, GNU Make, Bash):

```bash
python3 -m venv .venv
source .venv/bin/activate
python3 -m pip install -r requirements-dev.txt
make check
```

Installation downloads pytest and the hash-checked [Agent CI MCP Server v1.0.0](https://github.com/rxlee123/agent-ci-mcp-server/releases/tag/v1.0.0) wheel. After installation, checks run offline. With only Python installed, `make gates` runs the four standalone checks.

## Replace the sample data

| Command | Files in `examples/` | Merge criteria |
| --- | --- | --- |
| `make cost` | `llm-traces.jsonl` — one model call per row; share request IDs across retries | Estimated total ≤ $0.01; retries ≤ 25% of calls |
| `make rag` | `rag-eval.jsonl` — expected document IDs and ranked results by query | Recall@5 ≥ 0.80, MRR ≥ 0.70, nDCG@5 ≥ 0.75 |
| `make prompt` | `schema.json`, `baseline.jsonl`, `candidate.jsonl` — structured responses in the same order | No candidate schema errors, missing keys, enum flips, type or count drift |
| `make contract` | `tools-baseline.json`, `tools-manifest.json` — MCP tools/list snapshots | No schema lint errors or detected breaking changes |
| `make server` | Same manifests sent to the installed MCP server | Verify initialize, discover four tools and call `lint_mcp_manifest` successfully |

See a deliberately broken prompt run (expected exit code **1**):

```bash
python3 src/prompt_diff_action.py examples/schema.json examples/baseline.jsonl examples/regression.jsonl
```

Use sanitized fixtures only. Reports are written to local JSON files or the Actions summary. Baselines are reviewed snapshots, not automatically refreshed. The retrieval check uses fixed floors, not a paired statistical test. Pricing is illustrative: set `PRICING_FILE` locally and `pricing-file` in the cost action for your own rates. Prompt diff validates a [documented schema subset](https://github.com/rxlee123/prompt-diff-action), not semantic equivalence. The server smoke test checks the bundled evaluator, not a production endpoint.

## GitHub Actions and client setup

Enable Actions in the new repo and push a change. [The workflow](.github/workflows/agent-ci.yml) runs `make check`, then four SHA-pinned Actions with step summaries. Update thresholds in both [Makefile](Makefile) and the workflow. To block merges, require the `checks` job in your branch rules. This starter does not deploy automatically.

Install [uv](https://docs.astral.sh/uv/) and Git, then review [`.cursor/mcp.json`](.cursor/mcp.json) or merge [`claude_desktop_config.json`](claude_desktop_config.json) into your Claude Desktop settings. Restart the client with `uvx` on its PATH. First launch fetches the [server](https://github.com/rxlee123/agent-ci-mcp-server). Ask the client to call `lint_mcp_manifest` with the contents of `examples/tools-manifest.json` as `manifest`. Only share data appropriate for your client.

Prefer Docker? Download the [MCP client config generator](https://gist.github.com/rxlee123/cfa4d60e3a15b285dba38f2f7d2155d0) and run `python3 mcp_client_config_gen.py --client vscode --servers agent-ci,agent-eval` to generate entries for `.vscode/mcp.json`. Merge them into your existing `servers` object.

## Explore the tools

[Visit RannyX](https://rxlee123.github.io/) · [Try all eight browser tools](https://rxlee123.github.io/tools/) · [Get the optional 5-in-1 Engineering Suite on Gumroad — $39](https://rxlee3.gumroad.com/l/qklfjg)

- [Agent & Prompt Eval Diff](https://rxlee123.github.io/tools/agent-eval-diff.html)
- [Agent Trace Waterfall](https://rxlee123.github.io/tools/agent-trace-waterfall.html)
- [LLM Cost Calculator](https://rxlee123.github.io/tools/llm-cost-calculator.html)
- [RAG Eval Sandbox](https://rxlee123.github.io/tools/rag-eval-sandbox.html)
- [MCP Schema Linter](https://rxlee123.github.io/tools/mcp-schema-linter.html)
- [MCP Migration Diff](https://rxlee123.github.io/tools/mcp-migration-diff.html)
- [Prompt Diff Sandbox](https://rxlee123.github.io/tools/prompt-diff-sandbox.html)
- [AI Agent SLO & Error-Budget Calculator](https://rxlee123.github.io/tools/agent-slo-error-budget.html) — translate a reliability target into an allowed failure count.
- [CI & MCP Config Builder](https://rxlee123.github.io/tools/agent-ci-config-builder.html)

[MIT](LICENSE). Scripts, tests and examples adapted from RannyX’s MIT [cost](https://github.com/rxlee123/llm-cost-gate-action), [retrieval](https://github.com/rxlee123/rag-eval-action), [prompt](https://github.com/rxlee123/prompt-diff-action) and [contract](https://github.com/rxlee123/mcp-contract-lint-action) Actions at the workflow revisions. Built with AI assistance.

## RannyX tools, servers & services

Try [all eight free browser tools](https://rxlee123.github.io/tools/) — zero-CDN and usable without an account. Especially [Tool #8: CI & MCP Config Builder](https://rxlee123.github.io/tools/agent-ci-config-builder.html), which generates client configuration for the live servers.

Use the ready-to-copy [`.mcp.json.example`](.mcp.json.example) for all ten live Official MCP Registry + GHCR Docker servers:

| Registry name | GHCR image |
| --- | --- |
| `io.github.rxlee123/agent-ci-mcp-server` | `ghcr.io/rxlee123/agent-ci-mcp-server:1.0.3` |
| `io.github.rxlee123/mcp-guard-mcp-server` | `ghcr.io/rxlee123/mcp-guard-mcp-server:1.0.2` |
| `io.github.rxlee123/rag-eval-mcp-server` | `ghcr.io/rxlee123/rag-eval-mcp-server:1.0.3` |
| `io.github.rxlee123/mcp-migration-report` | `ghcr.io/rxlee123/mcp-migration-report:1.0.5` |
| `io.github.rxlee123/repomemguard` | `ghcr.io/rxlee123/repomemguard:1.0.4` |
| `io.github.rxlee123/llm-cost-mcp-server` | `ghcr.io/rxlee123/llm-cost-mcp-server:1.0.3` |
| `io.github.rxlee123/prompt-diff-mcp-server` | `ghcr.io/rxlee123/prompt-diff-mcp-server:1.0.2` |
| `io.github.rxlee123/agent-trace-mcp-server` | `ghcr.io/rxlee123/agent-trace-mcp-server:1.0.4` |
| `io.github.rxlee123/mcp-server-starter-core` | `ghcr.io/rxlee123/mcp-server-starter-core:1.0.5` |
| `io.github.rxlee123/agent-eval-mcp-server` | `ghcr.io/rxlee123/agent-eval-mcp-server:1.0.5` |

[RannyX Engineering Studio fixed-scope services](https://rxlee123.github.io/#services) · [MCP Guard ($15)](https://rxlee3.gumroad.com/l/qbytca) · [5-in-1 Engineering Suite ($39)](https://rxlee3.gumroad.com/l/qklfjg).

The [7-in-1 All-Access Suite ($49)](https://rxlee3.gumroad.com/l/memccg) adds AgentTrace and PromptDiff. Save $80 compared with buying all seven kits separately.

<!-- RannyX ecosystem links -->

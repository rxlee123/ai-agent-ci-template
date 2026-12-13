PYTHON ?= python3
.PHONY: check test gates cost rag prompt contract server
check: test gates server
test:
	$(PYTHON) -m pytest -q
gates: cost rag prompt contract
cost:
	TRACE_FILE=examples/llm-traces.jsonl MAX_COST=0.01 MAX_RETRY=0.25 ENFORCE=true $(PYTHON) -I src/llm_cost_gate.py
rag:
	EVAL_FILE=examples/rag-eval.jsonl TOP_K=5 MIN_RECALL_AT_K=0.80 MIN_MRR=0.70 MIN_NDCG_AT_K=0.75 FAIL_ON_REGRESSION=true $(PYTHON) -I src/rag_eval_action.py
prompt:
	$(PYTHON) -I src/prompt_diff_action.py examples/schema.json examples/baseline.jsonl examples/candidate.jsonl
contract:
	$(PYTHON) -I src/mcp_contract_lint.py --manifest-file=examples/tools-manifest.json --baseline-file=examples/tools-baseline.json
server:
	$(PYTHON) -I src/check_server.py

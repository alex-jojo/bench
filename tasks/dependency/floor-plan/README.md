# Floor plan

**FP01** · [Training histories](source/data/public/instances/FP01/TRAINING20.jsonl) · [Held-out cases](source/data/evaluation/FP01/QUESTIONS_12.json) · [Protocol](source/design/instance-variants.md) · [Grader](source/protocol.py) · [Native package](source/)

Each office ships twenty training work orders with distinct combinations of starting artifacts and requested deliverables. Ten trajectories end in acceptance and ten end in failure. Every trajectory takes four to eight tool calls. The shared evaluator reads the office's `TRAINING20.jsonl` for `direct20`. The [CPU verification](../trajectories/README.md) checks that public observations distinguish the twelve documented processing conventions and determine acceptance on every reachable inventory.

In training histories, `steps[].reward` is 1 for a newly completed required operation or an accepted publication and 0 otherwise. A successful operation can earn 0 if the order does not require its output. Each training receipt includes `observation.process_score`, the cumulative points divided by the number of initially missing required operations plus one. A failed order retains credit for earlier progress. The final acceptance flag remains `outcome.task_success`. Live held-out receipts omit both reward fields.

FP01–FP12 are twelve drawing offices with different processing dependencies. Each office supplies twelve work orders, for 144 evaluation episodes per condition. A work order specifies the requested deliverable and the artifacts already on hand. Each tool call processes one step, inspects the current inventory, or submits the result. The evaluator checks whether the requested deliverable is ready and how many calls the agent used.

For example, FP01-T02 supplies a connected wall network and requests a door-position table. In that office the agent can resolve the scheduled door positions and then publish. Other offices require room boundaries before door positions can be resolved.

Run these commands from the repository root with Python 3.10 or later.

```sh
python -m floor_plan_env show --instance FP01 --case T02 --condition direct
python -m floor_plan_env show --instance FP01 --case T02 --condition given_rules
python -m floor_plan_env play --instance FP01 --case T02 --condition direct
python -m unittest floor_plan_env.test_protocol
```

`show` prints the opening messages. `given_rules` includes the selected office's processing and acceptance rules. `play` accepts one JSON action per line and prints a public receipt after each action, followed by a separate evaluator grade when the order ends. The [two-call example](source/design/FP01-T02.messages.json) contains the complete public conversation.

See the [office conventions and protocol](source/design/instance-variants.md), [public work orders](source/data/evaluation), and [private evaluator keys](source/data/private). The tests replay every example solution and independently count the shortest accepted action sequences for every order.

## Evaluate given rules on a running vLLM server

Use the shared baseline evaluator with request-level cache isolation for new Floor Plan runs on a vLLM V1 endpoint that supports `cache_salt`.

```sh
python -m skill_experiments eval dependency FP01 given_rules \
  --base-url http://127.0.0.1:18820/v1 --model Qwen3-4B \
  --isolate-vllm-cache --out results/fp-given-rules/FP01
```

Run the command for FP01 through FP12 with a fresh output directory for each office to score all 144 work orders. Add `--case T02` to try a single work order. The flag sends and records a fresh `cache_salt` on every model call, so concurrent requests cannot reuse each other's cached prefix blocks. Each run records the cache policy in `metrics.json`.

On GPU 0 of the 154 host, a 16-worker run with Qwen3-4B and vLLM 0.11.0 at benchmark revision `a13c9b4` scored 133 of 144 with request-level isolation, compared with 7 of 144 with shared prefixes. The prompts, seeds, sampling settings, and scoring protocol were held fixed. All 144 work orders were graded in both runs.

## Historical complete-stock evaluation

The [provenance record](../../../archives/standalone-evaluators/tasks/dependency/floor-plan/source/evaluations/complete_stock/provenance.json) identifies the model, package versions and reference results. The [archive](../../../archives/standalone-evaluators/README.md) identifies the matching runner and checkout.

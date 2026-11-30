# Floor plan

**FP01** · [External training path](../../../baselines/README.md#shared-held-out-evaluation) · [Held-out cases](../../../floor_plan_env/data/evaluation/FP01/QUESTIONS_12.json) · [Protocol](../../../floor_plan_env/design/instance-variants.md) · [Grader](../../../floor_plan_env/protocol.py) · [Native package](../../../floor_plan_env/)

Floor Plan training trajectories are supplied separately at `floor_plan_env/data/public/instances/<instance>/TRAINING20.jsonl`. The shared evaluator also accepts a mounted file through `--histories` for `direct20`.

FP01–FP12 are twelve drawing offices with different processing dependencies. Each office supplies twelve work orders, for 144 evaluation episodes per condition. A work order specifies the requested deliverable and the artifacts already on hand. Each tool call processes one step, inspects the current inventory, or submits the result. The evaluator checks whether the requested deliverable is ready and how many calls the agent used.

For example, FP01-T02 supplies a connected wall network and requests a door-position table. In that office the agent can resolve the scheduled door positions and then publish. Other offices require room boundaries before door positions can be resolved.

Run these commands from the repository root with Python 3.10 or later.

```sh
python -m floor_plan_env show --instance FP01 --case T02 --condition direct
python -m floor_plan_env show --instance FP01 --case T02 --condition given_rules
python -m floor_plan_env play --instance FP01 --case T02 --condition direct
python -m unittest floor_plan_env.test_protocol
```

`show` prints the opening messages. `given_rules` includes the selected office's processing and acceptance rules. `play` accepts one JSON action per line and prints a public receipt after each action, followed by a separate evaluator grade when the order ends. The [two-call example](../../../floor_plan_env/design/FP01-T02.messages.json) contains the complete public conversation.

See the [office conventions and protocol](../../../floor_plan_env/design/instance-variants.md), [public work orders](../../../floor_plan_env/data/evaluation), and [private evaluator keys](../../../floor_plan_env/data/private). The tests replay every example solution and independently count the shortest accepted action sequences for every order.

## Evaluate given rules on a running vLLM server

Use the shared baseline evaluator with request-level cache isolation for new Floor Plan runs on a vLLM V1 endpoint that supports `cache_salt`.

```sh
python -m experiments.baseline_eval dependency FP01 given_rules \
  --base-url http://127.0.0.1:18820/v1 --model Qwen3-4B \
  --isolate-vllm-cache --out results/fp-given-rules/FP01
```

Run the command for FP01 through FP12 with a fresh output directory for each office to score all 144 work orders. Add `--case T02` to try a single work order. The flag sends and records a fresh `cache_salt` on every model call, so concurrent requests cannot reuse each other's cached prefix blocks. Each run records the cache policy in `metrics.json`.

On GPU 0 of the 154 host, a 16-worker run with Qwen3-4B and vLLM 0.11.0 at benchmark revision `a13c9b4` scored 133 of 144 with request-level isolation, compared with 7 of 144 with shared prefixes. The prompts, seeds, sampling settings, and scoring protocol were held fixed. All 144 work orders were graded in both runs.

## Reproduce the complete-stock evaluation

From the repository root on Linux, run the following command in the historical inference environment. Select a free physical GPU and the local checkpoint directory. The command validates the model files, starts vLLM on loopback, runs the evaluation, records the results and shuts down the service it started.

```sh
python -m floor_plan_env.rerun --gpu 0 --model /path/to/Qwen3-4B
```

The reference used an RTX 3090 (24 GiB), NVIDIA driver 550.163.01, Python 3.11, vLLM 0.11.0 and PyTorch 2.8.0+cu128. Use Qwen/Qwen3-4B revision `82d62bb073771e7a1ea59435f548908540217d1f`. The [package versions, model and tokenizer checksums, service environment and reference results](../../../floor_plan_env/evaluations/complete_stock/provenance.json) accompany the [historical server and sampling settings](../../../floor_plan_env/evaluations/v3_complete_stock.json). The model directory can also be selected with `FLOOR_PLAN_MODEL`. The original host path is the default.

The full command submits all **576 episodes** in the [archived client submission order](../../../floor_plan_env/evaluations/complete_stock/schedule.json), with 24 workers. It interleaves the original and next-action prompts, each under the direct and given-rules conditions. The original given-rules group had 126 successes in 143 graded episodes and one HTTP 400 (FP09-T06). Each episode waits for its own response before sending its next turn. Server batching, cache state and response timings can vary across runs, including with the same seeds.

- Run `python -m floor_plan_env.rerun --verify` on CPU to validate all archived request bodies, completed-episode receipts, grades, error positions and aggregate results. This requires only Python 3.10+ and the repository.
- Add `--smoke` to the GPU command to run the first paired work order. Add `--attach-pid PID` to use a running local historical service under the same user and Python environment. The runner checks its startup arguments, environment, GPU engine, checkpoint and endpoint. Only services launched by the command are stopped.
- Use `--out NEW_DIRECTORY` to set the output location. The default is a new timestamped directory under `results/`. It contains the manifest, actual launch arguments and versions, episode schedule, a timestamped client dispatch journal, raw requests and responses, public receipts, grades, progress and final summary. API errors are recorded separately from graded failures. The command exits nonzero after recording a run with errors.

The [historical record](../../../floor_plan_env/evaluations/complete_stock/reference.zip) contains compact per-turn outputs, request and receipt checksums, terminal grades and the historical HTTP error. Its `request_write_order.jsonl` records the archive's observed local request-file write times as `[mtime_ns, zero_based_schedule_index, one_based_turn]`. Equal timestamps are ties. These timestamps describe client files; the server's internal execution order was not recorded.

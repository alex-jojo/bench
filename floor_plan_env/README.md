# Floor plan

FP01–FP12 are twelve drawing offices with different processing dependencies. Each office supplies twelve work orders, for 144 evaluation episodes per condition. A work order specifies the requested deliverable and the artifacts already on hand. Each tool call processes one step, inspects the current inventory, or submits the result. The evaluator checks whether the requested deliverable is ready and how many calls the agent used.

For example, FP01-T02 supplies a connected wall network and requests a door-position table. In that office the agent can resolve the scheduled door positions and then publish. Other offices require room boundaries before door positions can be resolved.

Run these commands from the repository root with Python 3.10 or later.

```sh
python -m floor_plan_env show --instance FP01 --case T02 --condition direct
python -m floor_plan_env show --instance FP01 --case T02 --condition given_rules
python -m floor_plan_env play --instance FP01 --case T02 --condition direct
python -m unittest floor_plan_env.test_protocol
```

`show` prints the opening messages. `given_rules` includes the selected office's processing and acceptance rules. `play` accepts one JSON action per line and prints a public receipt after each action, followed by a separate evaluator grade when the order ends. The [two-call example](design/FP01-T02.messages.json) contains the complete public conversation.

See the [office conventions and protocol](design/instance-variants.md), [public work orders](data/evaluation), and [private evaluator keys](data/private). The tests replay every example solution and independently count the shortest accepted action sequences for every order.

## Reproduce the complete-stock evaluation

From the repository root on Linux, run the following command in the historical inference environment. Select a free physical GPU and the local checkpoint directory. The command validates the model files, starts vLLM on loopback, runs the evaluation, records the results and shuts down the service it started.

```sh
python -m floor_plan_env.rerun --gpu 0 --model /path/to/Qwen3-4B
```

The reference used an RTX 3090 (24 GiB), NVIDIA driver 550.163.01, Python 3.11, vLLM 0.11.0 and PyTorch 2.8.0+cu128. Use Qwen/Qwen3-4B revision `82d62bb073771e7a1ea59435f548908540217d1f`. The [package versions, model and tokenizer checksums, service environment and reference results](evaluations/complete_stock/provenance.json) accompany the [historical server and sampling settings](evaluations/v3_complete_stock.json). The model directory can also be selected with `FLOOR_PLAN_MODEL`. The original host path is the default.

The full command submits all **576 episodes** in the [archived client submission order](evaluations/complete_stock/schedule.json), with 24 workers. It interleaves the original and next-action prompts, each under the direct and given-rules conditions. The original given-rules group had 126 successes in 143 graded episodes and one HTTP 400 (FP09-T06). Each episode waits for its own response before sending its next turn. Server batching, cache state and response timings can vary across runs, including with the same seeds.

- Run `python -m floor_plan_env.rerun --verify` on CPU to validate all archived request bodies, completed-episode receipts, grades, error positions and aggregate results. This requires only Python 3.10+ and the repository.
- Add `--smoke` to the GPU command to run the first paired work order. Add `--attach-pid PID` to use a running local historical service under the same user and Python environment. The runner checks its startup arguments, environment, GPU engine, checkpoint and endpoint. Only services launched by the command are stopped.
- Use `--out NEW_DIRECTORY` to set the output location. The default is a new timestamped directory under `results/`. It contains the manifest, actual launch arguments and versions, episode schedule, a timestamped client dispatch journal, raw requests and responses, public receipts, grades, progress and final summary. API errors are recorded separately from graded failures. The command exits nonzero after recording a run with errors.

The [historical record](evaluations/complete_stock/reference.zip) contains compact per-turn outputs, request and receipt checksums, terminal grades and the historical HTTP error. Its `request_write_order.jsonl` records the archive's observed local request-file write times as `[mtime_ns, zero_based_schedule_index, one_based_turn]`. Equal timestamps are ties. These timestamps describe client files; the server's internal execution order was not recorded.

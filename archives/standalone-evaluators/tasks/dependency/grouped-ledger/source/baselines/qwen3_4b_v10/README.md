# Qwen3-4B on grouped ledger v10

Qwen3-4B received the same 144 evaluation orders under each condition. In `direct`, the actor saw the public order and tools. In `given_rules`, it also received the processing rules for that ledger instance. Each order started a fresh episode. Success means that the environment accepted publication of the requested artifact.

| Condition | Successful orders | Successful with the minimum calls | Model calls |
| --- | ---: | ---: | ---: |
| Public order alone | 14/144 (9.7%) | 14/144 | 223 |
| Public order and instance rules | 135/144 (93.8%) | 129/144 | 715 |

The [summary](summary.json) preserves the original counts for each instance. The [audit](audit.json) also separates pairs with conflicting optimal plans from shared controls. The [run manifest](manifest.json) records the seed, sampler settings, runtime versions and fixture checksums.

The [episode records](episodes.jsonl) contain the actor's final output for every call, parsing eligibility, finish reason, token counts and the terminal grade. Each transcript checksum covers the original actor-visible message history before every call and the corresponding environment transition. From the [historical checkout](../../../../../../README.md), replay all 288 episodes on CPU with Python 3.10 or later.

```sh
python -B -m report_refresh_env.replay_baseline
```

The command verifies the frozen fixture checksums, reconstructs the actor messages, applies the recorded actions, then compares transcript checksums, terminal grades and aggregate scores with the published results. To inspect a new order in either condition, see the [environment instructions](../../../../../../../../tasks/dependency/grouped-ledger/README.md).

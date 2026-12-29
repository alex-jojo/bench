# Skill fidelity review

The [Qwen3-8B](results/qwen3-8b/README.md) and [Qwen3-14B](results/qwen3-14b/README.md) reviews cover nine methods. Both include four-dimensional scores and the judge’s evidence for each reported defect.

## Lite reviews

Use the [lite prompt](ReviewPrompt_02_Final_Skill_Set_EN_v3_lite.txt) and [batch runner](run_lite.py) for compact output. The lite and full prompts share the same four criteria and calibration examples. Only the `[Output]` section differs. Lite returns four verdicts and short evidence for established defects. A clean review has `"findings": []`.

The runner selects `gpt-6.2-sol` with `high` reasoning effort. Batch metadata and receipts identify the four-dimensional format as `skill_fidelity_v3_lite_4d`. The input case retains `skill_fidelity_v3`. Use `--lite` when validating compact replies.

Each finding cites short, exact excerpts with their source IDs. An omission can cite just the requirement. Overgeneralization and conflict need a reachable example, and conflicts need two distinct binding instructions. CODEOWNERS definition errors retain their distinguishing paths and Boolean witnesses. The validator checks structure, IDs, quotes and routing witnesses. Judging whether the text actually supports a verdict still requires semantic review.

From the repository root, prepare one unit offline in a fresh directory. Repeat `--key` to select more units. Omitting the filter selects the entire source manifest. Use `--source PATH` to import an earlier full or lite v3 batch containing `manifest.json` and `inputs/`. The importer verifies the original input hashes and copies only the inputs. Keep historical five-dimensional batches with their original prompts, validators and receipts.

```sh
python -m evaluation.skill_fidelity.run_lite prepare outputs/lite-example --key sol-high-boolean-CO01-qwen_one
python -m unittest evaluation.skill_fidelity.test_review evaluation.skill_fidelity.test_lite
```

Only the `run` command sends requests. It uses the signed-in Codex CLI. For tracked experiments wrap the foreground command with the experiment monitor on the configured worker host. The runner reports progress when it inherits `CODEX_EXPERIMENT_ID`. Choose the number of simultaneous requests with `--workers` and the number of attempts per pending unit with `--max-attempts`. Defaults match the archived batch at 24 workers and three attempts. This single-unit example allows one attempt.

```sh
python -m evaluation.skill_fidelity.run_lite run outputs/lite-example --workers 1 --max-attempts 1
```

Rerunning a batch verifies existing receipts before submitting pending work. Each completed response has a raw text file and an attempt record with the usage returned by the client, including validation failures. Sum usage from `attempts/` alone to avoid counting successful attempts twice. Only validated replies get a result and receipt. The runner checks the protocol, prompt hash and effort before accepting saved receipts.

To check a reply and rebuild the three CSV reports offline, run

```sh
python -m evaluation.skill_fidelity.validate --lite outputs/lite-example/inputs/sol-high-boolean-CO01-qwen_one.json outputs/lite-example/results/sol-high-boolean-CO01-qwen_one.json
python -m evaluation.skill_fidelity.run_lite report outputs/lite-example
```

Use `report/dimension_summary.csv` to compare each dimension separately. For each method, `defect_rate_pct` is 100 times the number of `Found` verdicts divided by the number of definite verdicts (`Found` plus `Not found in this review`). A zero denominator yields a blank rate. An `Insufficient evidence` or `Not applicable` verdict excludes the unit only from that dimension's denominator. The optional score in `unit_scores.csv` counts clear dimensions out of four when all verdicts are definite. The method summary averages these scores within each instance and then across instances.

## Full v3 reviews

This protocol evaluates how faithfully a delivered skill expresses the original rules. The reviewer receives the skill text, reference rules, shared conventions and benchmark-assigned coverage scope. Rule-derived examples can establish a defect. A scenario quoted inside a skill is part of the text under review.

The [English prompt](ReviewPrompt_02_Final_Skill_Set_EN_v3.txt) assesses incomplete coverage, incorrect claims, overgeneralization and unresolved conflicts. One established defect gives its dimension a `Found` verdict even when other comparisons are uncertain. If alternative readings of a single instruction prevent a judgment, use `Insufficient evidence` for that dimension. A conflict requires two distinct binding instructions.

## Reproduce the Sol and Astra inputs

The [manifest](manifest.json) records 143 Sol High and 16 Astra XHigh review units, the source and benchmark revisions, the intended GPT-6.2 Sol High judge, and the prompt and input hashes. The 67 instance-wide units cover the instance policy. The 92 task-specific SkillPyramid units are assessed within their stated scope. If a coverage judgment depends on unseen task facts and no omission is established, its verdict is `Insufficient evidence`.

From the repository root with Python 3, rebuild the frozen inputs and run the offline checks:

```sh
python -m evaluation.skill_fidelity.prepare /tmp/fidelity-v3-inputs
python -m unittest evaluation.skill_fidelity.test_review
```

Preparation reads the [instance rules](rules/), the scope in the manifest, and the [archived Sol and Astra files](../../archives/skills/2026-12-04/). It verifies each published skill and reconstructed input against the manifest. The `qwen_twenty` entries preserve the original twenty wrapped texts in order. CODEOWNERS inputs include feature and witness requirements specific to that environment.

For a review, substitute the prepared input JSON for the single `{{CASE_JSON}}` placeholder in the English prompt. Send only that filled prompt to the judge. Save its JSON response and validate it against the same input:

```sh
python -m evaluation.skill_fidelity.validate /tmp/fidelity-v3-inputs/sol-high-boolean-CO01-qwen_one.json review.json
```

The Sol and Astra manifest describes the prepared inputs. The Qwen3-8B and Qwen3-14B results above come from separate review runs.

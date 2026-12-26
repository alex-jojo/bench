# Plan a Worksheet Dictionary Handoff

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Publish the supplier’s worksheet with the correct account dictionary attached for the current batch. The required output is `dictionary_attached`, not expanded groups, mapped postings, or totals.

## Possible Strategies
Work backward from `dictionary_attached`. If it is already available and meets the request, use `publish` without further processing. If only `account_index` is available, reuse it and attach the dictionary without rebuilding the index. If the worksheet contains only `base_worksheet`, the shortest route supported by the retrieved evidence is `index_accounts` → `load_dictionary` → `publish`. It uses two work units and three calls, within this order’s budget of two work units and four calls.

## Retrieved Lessons
- `dependency-r01-r11` recorded successful indexing and dictionary attachment from base-only stock without expansions. That supports the processing sequence for a matching worksheet; the recorded order did not verify publication for a dictionary handoff.
- `dependency-r01-r12` recorded a failed attachment after expansions exposed `source_rows` but left `account_index` absent. Expanding groups is not a substitute for the index. The failure did not identify the exact prerequisite, so do not treat it as proof that every layout requires an index.
- `dependency-r01-r15` recorded successful attachment with a supplier-provided index even though `source_rows` was absent. Reuse the supplied index rather than rebuilding it or opening groups for their own sake.
- `plan-worksheet-deliverable-dependencies` and `dependency-r01-r17` recommend planning from the requested output and using receipts to confirm state. A processing reward is not proof of publication acceptance.

## Execution Checklist
1. Read `required_output`, `starting_stock`, and any newer `available_outputs`. Check which processing the supplier or the current order has already performed. Reserve one call for publication and one work unit for each missing processing step.
2. With base-only stock and no evidence that indexing has already run, use `index_accounts`. Confirm that the receipt lists `account_index` before proceeding. Skip this call if the index is supplied or already confirmed.
3. If `dictionary_attached` is still missing and the current state supports attachment, use `load_dictionary` to attach the supplied dictionary. Confirm that the receipt lists `dictionary_attached`.
4. Once the worksheet meets the handoff request, use `publish`. Verify acceptance in the terminal response; if `terminal.task_success` is reported, confirm it is `true`.

## Cautions
Do not use processing calls to probe prerequisites. Repeating supplier or completed processing, or acting with a missing prerequisite, voids the sole candidate. Absence from `available_outputs` does not always mean an operation never ran: mapping and aggregation replace their inputs. Use `inspect` only when it can resolve a material uncertainty about worksheet state or remaining resources. It costs a call, and it is not documented to reveal prerequisite rules. Do not expand groups, map postings, or aggregate totals for a dictionary-only handoff unless current evidence establishes that the step is necessary.

Current observations and environment feedback always override this skill.
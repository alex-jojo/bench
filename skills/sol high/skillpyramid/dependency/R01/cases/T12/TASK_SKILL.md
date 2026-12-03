# Publish Mapped Posting Detail

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Publish `mapped_rows` with one row per original posting and a reporting line assigned from its source account. Keep postings with equal signed amounts separate.

## Possible Strategies
Work backward from `mapped_rows`: mapping needs exposed `source_rows` and the mapping inputs. Reuse any supplied inputs and open only the groups that still hide the postings. If the worksheet already contains the requested detail, publish without further processing.

For the year-end adjustment stock, `period_expanded`, `account_index`, and `dictionary_attached` are already supplied. The best-supported route is to open store, then account, map the postings, and publish. This uses three work units and four calls. Use receipts to confirm the route rather than inspecting by default.

## Retrieved Lessons
- `plan-worksheet-deliverable-dependencies` and `dependency-r01-r17`: Let the requested output determine which operations are needed and when to publish. Inspect only if it can resolve a decision the current evidence does not settle.
- `dependency-r01-r10` and `dependency-r01-r08`: On matching worksheet layouts, store follows period, and opening account after store exposes `source_rows`. Missing output names alone do not establish nesting. Preserve posting detail through mapping rather than converting it to totals.
- `dependency-r01-r05` and `dependency-r01-r09`: Reuse supplied preparation outputs, including the account index, even if the current order's operation history does not list their producers.

## Execution Checklist
1. Confirm `required_output` is `mapped_rows`. Read `starting_stock`, the latest `available_outputs` if provided, and the remaining resources. Reserve one call for `publish`. For the matching year-end stock, do not repeat `expand_period`, `index_accounts`, or `load_dictionary`.
2. If `source_rows` are missing, open only the outermost remaining group. On the matching period–store–account layout, use `expand_store`, verify `store_expanded`, then use `expand_account` when account is exposed. Verify that the account expansion exposes `source_rows`. If the observed layout differs or the next legal expansion is genuinely unclear, use `inspect` only if it can resolve the uncertainty and leave enough calls to complete the order.
3. With `source_rows`, `account_index`, and `dictionary_attached` present and mapping unused, use `map_lines`. Verify that the receipt shows `mapped_rows` replacing `source_rows`. If row details are visible, check that each original posting still has its own row and that a reporting line is present, including for repeated signed amounts.
4. Once the requested mapped detail is present, use `publish`. Confirm acceptance from `terminal.task_success`.

## Cautions
Duplicate processing and missing prerequisites permanently void the only candidate. A processing attempt with no work units left still costs a call and does not advance the worksheet. The matching year-end order has exactly enough work units for the two missing expansions and mapping; its fifth call allows at most one necessary inspection. Do not use `aggregate`: it replaces `mapped_rows` with `store_totals`. Equal signed amounts are not duplicates to remove.

Current observations and environment feedback always override this skill.
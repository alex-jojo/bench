---
name: dependency-r04-r11
description: |
  Account Expansion Prerequisites with Shared Pattern Reuse
---

# Account Expansion Prerequisites with Shared Pattern Reuse

## Purpose
Materialize `account_expanded` by ensuring prerequisite steps are completed before delegating to the shared `expand-group-for-output-materialization` pattern for account group expansion.

## When to Use
When the worksheet requires `account_expanded` as a standalone deliverable, and the prerequisite steps (`index_accounts`, `load_dictionary`) have been completed, but no further processing (e.g., mapping, aggregation) is needed.

## Inputs / Expected Context
- Supplier's batch (`base_worksheet`) is present.
- `index_accounts` and `load_dictionary` have been successfully executed.
- The deliverable explicitly requests `account_expanded` without requiring additional processing.

## Workflow
1. Confirm `index_accounts` and `load_dictionary` have been completed (output: `account_index`, `dictionary_attached`).
2. [reuse skill: expand-group-for-output-materialization | when: deliverable targets `account_expanded` | provides: direct expansion of account group]
3. Verify `account_expanded` is available in `available_outputs`.

## Verification
- Inspection confirms presence of `account_expanded` in `available_outputs`.
- No unmet prerequisites for `expand_account` (e.g., missing `mapped_rows`).

## Constraints / Guardrails
- Requires prior execution of `index_accounts` and `load_dictionary`.
- Fails if `expand_account` is applied without these prerequisites.
- Does not support deliverables requiring post-expansion mapping or aggregation.

## Output
`account_expanded` generated via `expand_account` after prerequisite validation using shared expansion pattern.

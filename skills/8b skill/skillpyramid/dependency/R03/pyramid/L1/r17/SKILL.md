---
name: dependency-r03-r17
description: |
  Generate mapped_rows by reusing expand-account for account expansion, then applying index_accounts and map_lines.
---

# Generate Mapped Rows

## Purpose
Produce the `mapped_rows` output by reusing `expand-account` for account expansion, then applying `index_accounts` and `map_lines` to map original postings to reporting lines.

## When to Use
Use this operation when the deliverable requires `mapped_rows` and the worksheet contains the supplier's batch. Ensure `account_expanded` is available before invoking `map_lines`.

## Inputs / Expected Context
- The worksheet must contain the supplier's batch as the base input.
- `account_expanded` (from `expand_account`) must be available in `available_outputs`.
- `mapped_rows` is the target output, and `aggregate` should not be applied unless store totals are explicitly required.

## Workflow
1. [reuse skill: expand-account | when: account group expansion needed | provides: account_expanded]
2. Apply `index_accounts` to build the batch index linking source accounts to supplier record keys.
3. Apply `map_lines` to assign a reporting line to each original posting, producing `mapped_rows`.
4. Skip `aggregate` unless store totals are explicitly required for the deliverable.

## Verification
Confirm `mapped_rows` is present in `available_outputs` after executing `map_lines`. Ensure `account_expanded` is available as a prerequisite.

## Constraints / Guardrails
- This operation is single-use. Reapplying any step voids the candidate.
- Ensure `account_expanded` is not already present before invoking this skill.
- Avoid `aggregate` unless store totals are explicitly required, as it produces `store_totals` (not `mapped_rows`).

## Output
The `mapped_rows` output, which maps original postings to reporting lines for further analysis or delivery.

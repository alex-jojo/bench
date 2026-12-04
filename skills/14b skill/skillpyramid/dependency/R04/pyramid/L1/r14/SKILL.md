---
name: dependency-r04-r14
description: |
  Provisional Skill: Store Expansion as a Prerequisite for Indexing
---

# Store Expansion as a Prerequisite for Indexing

## Purpose
Materialize `store_expanded` as a standalone deliverable using the `expand_store` tool, then proceed with account indexing while managing potential dependency conflicts.

## When to Use
When the worksheet contains the supplier's batch and the deliverable explicitly requires `store_expanded` as an intermediate step before executing `index_accounts`, but further processing may require untested prerequisites.

## Inputs / Expected Context
- Supplier's batch (`base_worksheet`) is present in the worksheet.
- Deliverable explicitly requires `store_expanded` as a prerequisite for subsequent operations.
- No prerequisites (e.g., `mapped_rows`, `account_index`) are required for the `store_expanded` output itself.

## Workflow
1. [reuse skill: expand-group-for-output-materialization | when: deliverable targets store_expanded | provides: materialize store_expanded]
2. Confirm `store_expanded` is available in `available_outputs`.
3. Attempt `index_accounts` if required by the deliverable, ensuring all prerequisites (e.g., `account_expanded`, `dictionary_attached`) are explicitly verified beforehand.

## Verification
- Inspection confirms presence of `store_expanded` in `available_outputs`.
- If `index_accounts` is executed, inspection confirms no missing prerequisites exist.

## Constraints / Guardrails
- `index_accounts` may fail if prerequisites like `account_expanded` or `dictionary_attached` are unverified.
- This workflow assumes `store_expanded` is a valid intermediate step, not the final deliverable.
- The `expand_store` operation must not be applied when further processing (e.g., mapping, aggregation) is mandated by the deliverable.

## Output
- `store_expanded` output generated via `expand_store`.
- Potential `account_index` if prerequisites are met, or error state if prerequisites are missing.

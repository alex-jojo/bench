---
name: dependency-r01-r16
description: |
  Map lines after ensuring account indexing and source rows are available
---

# Map Lines After Indexing

## Purpose
Assign reporting lines to original postings after validating account indexing and source rows.

## When to Use
When mapping lines requires confirmed account indexing and source rows, with group expansion handled by a dedicated skill.

## Inputs / Expected Context
- `available_outputs` must include `account_index` and `source_rows`.
- `dictionary_attached` must be present for proper account mapping.
- No direct `period_expanded` or `store_expanded` dependencies required.

## Workflow
1. [reuse skill: expand-group | when: account expansion needed | provides: account_expanded]
2. Verify `account_expanded` appears in `available_outputs` via `inspect`.
3. Execute `index_accounts` to build the batch index linking accounts to supplier keys.
4. Confirm `mapped_rows` generation via `map_lines` using the indexed accounts.
5. Validate mapping success by checking `mapped_rows` availability.

## Verification
Confirm `mapped_rows` exists in `available_outputs` and matches the expected line-item structure.

## Constraints / Guardrails
- **Precondition**: Requires successful `expand-group` for account expansion before indexing.
- **Void Risk**: Missing `dictionary_attached` or failed `expand-group` voids the candidate.
- **Single Use**: `map_lines` must be called once per batch index.

## Output
Mapped line items (`mapped_rows`) with proper account linkage for reporting.

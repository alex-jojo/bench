---
name: dependency-r11-r06
description: |
  Map Lines After Dictionary and Indexing via Reuse
---

# Map Lines After Dictionary and Indexing

## Purpose
Provisional Skill: Map original postings to reporting lines by reusing pre-built account indexing, ensuring prerequisites are met before mapping.

## When to Use
When delivering `mapped_rows` and starting stock includes `source_rows` with expanded groups (`account_expanded`, `period_expanded`, `store_expanded`), and no prior `map_lines` or `account_index` processing exists.

## Inputs / Expected Context
- `source_rows` (original postings)
- Expanded groups: `account_expanded`, `period_expanded`, `store_expanded`
- No prior `map_lines` or `account_index` outputs

## Workflow
1. [reuse skill: apply-index-accounts-tool | when: dictionary_attached | provides: account_index]
2. Apply `map_lines` tool to assign reporting lines to `source_rows` using the reused `account_index`
3. Confirm `mapped_rows` appears in available outputs
4. Publish when deliverable requirements are satisfied

## Verification
- Check that `mapped_rows` is present in available outputs
- Confirm `account_index` was successfully generated via reuse of apply-index-accounts-tool
- Validate no errors occurred during mapping

## Constraints / Guardrails
- Requires `dictionary_attached` to be present in starting_stock
- Fails if applied without the supplier batch data or expanded groups
- Cannot reuse if `map_lines` has already been applied in this worksheet

## Output
`mapped_rows` (original postings with reporting lines assigned)

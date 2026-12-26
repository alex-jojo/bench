---
name: dependency-r11-r20
description: |
  Expand period group and reuse account indexing for source rows
---

# Expand Period Group with Account Index Reuse

## Purpose
Generate `source_rows` by expanding the period group, while reusing the shared `index_accounts` operation as a prerequisite for downstream mapping tasks.

## When to Use
When the deliverable requires `source_rows` and the worksheet contains `base_worksheet` (supplier batch data), with optional reuse of `account_index` if needed for mapping.

## Inputs / Expected Context
- `base_worksheet` (supplier batch data)
- No prior expansions or mappings
- Optional: `dictionary_attached` (if account indexing is needed)

## Workflow
1. [reuse skill: apply-index-accounts-tool | when: account mapping needed | provides: account_index]
2. Apply `expand_period` tool to generate `source_rows`
3. Confirm `source_rows` appears in available outputs
4. Publish immediately upon `source_rows` availability

## Verification
- Check that `source_rows` is present in available outputs
- Confirm no errors or voids occurred during processing
- Validate that reuse reference only executes if `dictionary_attached` is present

## Constraints / Guardrails
- Publishing must occur immediately after `source_rows` is available
- Reuse of `apply-index-accounts-tool` requires `dictionary_attached` to be present
- Cannot be reused if already completed in this worksheet

## Output
`source_rows` (initial data rows after period expansion)

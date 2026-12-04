---
name: dependency-r11-r08
description: |
  Provisional Skill: Period Expansion for Source Rows with Account Index Reuse
---

# Period Expansion for Source Rows with Account Index Reuse

## Purpose
Provisional Skill: Expand period groups to generate source_rows while reusing the shared account indexing capability for downstream compatibility.

## When to Use
When the deliverable is `source_rows` and the worksheet contains `base_worksheet` (supplier batch) and `dictionary_attached` (account dictionary), with optional reuse of `account_index` for cross-skill compatibility.

## Inputs / Expected Context
- `base_worksheet` (supplier batch data)
- `dictionary_attached` (account dictionary file)
- No prior expansions or mappings

## Workflow
1. [reuse skill: apply-index-accounts-tool | when: account indexing needed | provides: account_index]
2. Apply `expand_period` tool to the worksheet
3. Confirm `source_rows` appears in available outputs
4. Publish if `source_rows` satisfies the deliverable

## Verification
- Check that `source_rows` is present in available outputs
- Confirm no errors or voids occurred during processing
- Verify `account_index` is available if indexing was reused

## Constraints / Guardrails
- Requires `dictionary_attached` to be present in starting_stock
- Fails if applied without the supplier batch data
- Cannot be reused if already completed in this worksheet
- Account index reuse is optional and only relevant for cross-skill compatibility

## Output
`source_rows` (expanded period group output)

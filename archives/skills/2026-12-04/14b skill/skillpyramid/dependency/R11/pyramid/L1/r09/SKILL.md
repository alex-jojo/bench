---
name: dependency-r11-r09
description: |
  Dictionary Attachment Workflow with Index Reuse
---

# Dictionary Attachment Workflow with Index Reuse

## Purpose
Provisional workflow to attach account dictionary and generate account_index via reuse reference for downstream processing.

## When to Use
When the target is to "Hand off the worksheet with the correct account dictionary attached" and `dictionary_attached` is required as the deliverable. If `account_index` is also needed, the [reuse skill: apply-index-accounts-tool | when: dictionary_attached present | provides: account_index] operation must be applied after dictionary attachment.

## Inputs / Expected Context
- `base_worksheet` (supplier batch data)
- `dictionary_attached` (account dictionary file)
- No prior expansions or mappings

## Workflow
1. Apply `load_dictionary` tool directly to the worksheet
2. Confirm `dictionary_attached` appears in available outputs
3. [reuse skill: apply-index-accounts-tool | when: dictionary_attached present | provides: account_index] (if `account_index` is required for downstream steps)
4. Publish if `dictionary_attached` (or `account_index` if needed) satisfies the deliverable

## Verification
- Check that `dictionary_attached` is present in available outputs
- Confirm no errors or voids occurred during processing
- If `account_index` is required, verify it appears in available outputs after reuse

## Constraints / Guardrails
- Requires `dictionary_attached` to be present in starting_stock
- Fails if applied without the supplier batch data
- Cannot be reused if already completed in this worksheet
- `apply-index-accounts-tool` reuse is optional and only applicable if `account_index` is required

## Output
`dictionary_attached` (with optional `account_index` if reused)

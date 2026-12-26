---
name: dependency-r11-r02
description: |
  Store Expansion with Account Indexing for Required Output
---

# Store Expansion with Account Indexing for Required Output

## Purpose
Produce `store_expanded` by reusing the shared account indexing operation and applying `expand_store` directly when no prior expansions or mappings are required.

## When to Use
When the deliverable explicitly requires `store_expanded` and no prior processing steps (e.g., `expand_account`, `map_lines`) are mandated. Confirmed by trajectory R02 where `expand_store` alone sufficed after account indexing.

## Inputs / Expected Context
- `base_worksheet` (supplier batch data)
- `dictionary_attached` (account dictionary file)
- No prior expansions or mappings

## Workflow
1. [reuse skill: apply-index-accounts-tool | when: account indexing required | provides: account_index]
2. Apply `expand_store` tool directly to the worksheet
3. Confirm `store_expanded` appears in available outputs
4. Publish if `store_expanded` satisfies the deliverable

## Verification
- Check that `store_expanded` is present in available outputs
- Confirm `account_index` was generated via reuse reference
- Ensure no errors or voids occurred during processing

## Constraints / Guardrails
- Requires `dictionary_attached` to be present in starting_stock
- Fails if applied without the supplier batch data
- Cannot be reused if already completed in this worksheet

## Output
`store_expanded` (expanded store group ready for publishing)

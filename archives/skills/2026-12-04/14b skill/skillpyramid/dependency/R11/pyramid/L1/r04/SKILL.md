---
name: dependency-r11-r04
description: |
  Provisional Skill: Index Accounts for Batch Index Delivery
---

# Dependency-R11-R04

## Purpose
Deliver the `account_index` output by reusing the shared `apply-index-accounts-tool` skill.

## When to Use
[reuse skill: apply-index-accounts-tool | when: deliver account_index | provides: account_index]

## Inputs / Expected Context
- `base_worksheet` (supplier batch data)
- `dictionary_attached` (account dictionary file)
- No prior expansions or mappings

## Workflow
1. Reuse the `apply-index-accounts-tool` skill to generate `account_index`
2. Confirm `account_index` is available in outputs
3. Publish if `account_index` meets the deliverable

## Verification
- Ensure `account_index` is present and valid
- Confirm no errors during reuse

## Constraints / Guardrails
- Requires `dictionary_attached` to be present
- Fails if applied without supplier batch data
- Cannot be reused if already completed

## Output
`account_index` (mapping of source accounts to supplier record keys)

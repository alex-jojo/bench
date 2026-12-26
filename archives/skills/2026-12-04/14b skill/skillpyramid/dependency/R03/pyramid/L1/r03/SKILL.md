---
name: dependency-r03-r03
description: |
  Work Order Completion with Account Index Reuse
---

# Work Order Completion with Account Index Reuse

## Purpose
Complete a work order requiring `period_expanded` by reusing the shared `index-accounts` skill to generate the account index as a prerequisite.

## When to Use
When the worksheet requires `period_expanded` and has missing outputs including `store_expanded`, `account_expanded`, and `period_expanded`.

## Inputs / Expected Context
- Base worksheet with exposed account groups
- `dictionary_attached` already present (from prior `load_dictionary`)

## Workflow
1. Apply the `expand_store` tool to the worksheet.
2. Apply the `expand_account` tool to the worksheet.
3. [reuse skill: index-accounts | when: account index needed | provides: account_index]
4. Apply the `expand_period` tool to the worksheet.
5. Apply the `publish` tool to the worksheet.

## Verification
Check that `period_expanded` is explicitly listed in `available_outputs` and that `account_index` is generated as a prerequisite.

## Constraints / Guardrails
- Requires `dictionary_attached` to be present in the worksheet.
- Cannot be used if `dictionary_attached` is missing (would void the candidate).

## Output
`period_expanded` produced via sequential expansion and publication.

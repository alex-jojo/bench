---
name: dependency-r03-r11
description: |
  Prerequisite Validation for Expansion Operations with Account Index Reuse
---

# Prerequisite Validation for Expansion Operations with Account Index Reuse

## Purpose
Ensure `expand_account` operations succeed by validating the presence of `source_rows` and explicitly reusing the `index-accounts` skill to generate `account_index`.

## When to Use
When preparing to apply `expand_account` after loading a dictionary and before mapping or aggregation workflows.

## Inputs / Expected Context
- Base worksheet with exposed account groups  
- `dictionary_attached` already present (from prior `load_dictionary`)

## Workflow
1. Ensure `dictionary_attached` is present in the worksheet.  
2. [reuse skill: index-accounts | when: account index needed | provides: account_index]  
3. Apply the `expand_account` tool only after confirming `source_rows` are present in available outputs.

## Verification
Check that `account_index` is explicitly listed in `available_outputs` after executing the reuse reference, and confirm `source_rows` are present before applying expansion tools.

## Constraints / Guardrails
- Requires `dictionary_attached` to be present in the worksheet.  
- Cannot be used if `dictionary_attached` is missing (would void the candidate).  
- Cannot apply expansion tools without `source_rows` (explicitly validated).  

## Output
Validated `account_index` and confirmed presence of `source_rows` for downstream expansion operations.

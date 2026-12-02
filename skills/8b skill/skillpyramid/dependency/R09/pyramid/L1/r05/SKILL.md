---
name: dependency-r09-r05
description: |
  Produce mapped_rows by loading the dictionary, expanding the account group via a reusable expand-group operation, and mapping lines.
---

## Purpose
Produce `mapped_rows` by loading the dictionary, expanding the account group via a reusable operation, and mapping lines.

## When to Use
When the deliverable requires `mapped_rows` and the worksheet lacks `account_expanded`, with `account_index` and `dictionary_attached` available in `starting_stock`.

## Inputs / Expected Context
- `account_index` from `starting_stock`  
- `period_expanded` and `store_expanded` from `starting_stock` (optional)  
- Externally provided dictionary (via `load_dictionary`)  

## Workflow
1. [reuse skill: expand-group | when: expand account group | provides: account_expanded]  
2. [reuse skill: map_lines | when: map source rows to reporting lines | provides: mapped_rows]  
3. [reuse skill: publish | when: worksheet meets deliverable criteria | provides: task_success]  

## Verification
Confirm `mapped_rows` is generated and `task_success` is achieved via terminal feedback.

## Constraints / Guardrails
- Requires `dictionary_attached` as a prerequisite for `map_lines`  
- `expand-group` must succeed to avoid voiding the candidate  
- No aggregation needed for this deliverable  

## Output
`mapped_rows` ready for submission, with `task_success` confirmation.

---
name: dependency-r03-r09
description: |
  Dictionary Attachment Workflow with Account Index Reuse
---

# Dictionary Attachment Workflow with Account Index Reuse

## Purpose  
Complete dictionary attachment tasks by reusing the shared account indexing capability when required.

## When to Use  
When the work order's target is to attach the account dictionary (`dictionary_attached`), and the worksheet already contains the base worksheet with exposed groups.

## Inputs / Expected Context  
- Base worksheet with exposed account groups  
- `dictionary_attached` already present (from prior `load_dictionary`)  
- [reuse skill: index-accounts | when: account index needed | provides: account_index]

## Workflow  
1. Apply the `load_dictionary` tool to the worksheet to produce `dictionary_attached`.  
2. If downstream operations require an `account_index`, reuse the [reuse skill: index-accounts | when: account index needed | provides: account_index] skill to generate it as a prerequisite.

## Verification  
Check that `dictionary_attached` is explicitly listed in `available_outputs` after executing `load_dictionary`.

## Constraints / Guardrails  
- Requires `dictionary_attached` to be present in the worksheet.  
- Cannot be used if `dictionary_attached` is missing (would void the candidate).  
- `index-accounts` is only applied when explicitly needed for downstream operations.

## Output  
`dictionary_attached` produced via `load_dictionary` tool.

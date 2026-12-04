---
name: dependency-r08-r02
description: |
  Provisional Skill: Account Expansion for Materialization
---

# Account Expansion for Materialization

## Purpose  
Produce `account_expanded` via `expand_account` as the deliverable, ensuring `dictionary_attached` is present via prerequisite attachment before execution.

## When to Use  
When the deliverable requires `account_expanded` and `dictionary_attached` is not already available in `starting_stock` or `available_outputs`.

## Inputs / Expected Context  
- A worksheet state where `account_expanded` is missing.  
- `dictionary_attached` is absent (requires prerequisite attachment via `load_dictionary`).  

## Workflow  
1. **Inspect** the worksheet to confirm `account_expanded` is missing.  
2. **Reuse [dictionary-attachment-prerequisite]** to ensure `dictionary_attached` is present.  
3. **Execute `expand_account`** immediately to produce `account_expanded`.  
4. **Publish** once `account_expanded` is confirmed in `available_outputs`.  

## Verification  
Confirm both:  
- `dictionary_attached` is present via reuse of [dictionary-attachment-prerequisite].  
- `account_expanded` is present in `available_outputs` after `expand_account`.  

## Constraints / Guardrails  
- `expand_account` is the only tool that produces `account_expanded` (no alternative paths).  
- `dictionary_attached` must be attached first (via [dictionary-attachment-prerequisite]) even if not directly used in this task.  
- No evidence supports prerequisites for `expand_account` (e.g., prior expansions or `index_accounts`).  

## Output  
The worksheet with `account_expanded` produced via `expand_account`, with `dictionary_attached` ensured via [dictionary-attachment-prerequisite].  

## Reuse Reference  
```text  
[reuse skill: dictionary-attachment-prerequisite | when: dictionary_attached missing | provides: dictionary_attached]  
```

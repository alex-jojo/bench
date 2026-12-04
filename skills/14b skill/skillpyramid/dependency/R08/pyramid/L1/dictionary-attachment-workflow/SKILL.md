---
name: dictionary-attachment-workflow
description: |
  Ensure dictionary attachment via `load_dictionary` as the sole required step for `dictionary_attached`, bypassing unnecessary expansion operations by reusing prerequisite validation.
---

# Dictionary-Attachment-Workflow  

## Purpose  
Attach the account dictionary to the worksheet using the `load_dictionary` tool as the critical and minimal step to produce `dictionary_attached`, delegating prerequisite validation to a shared skill.  

## When to Use  
When the deliverable explicitly requires `dictionary_attached` and it is not already present in the worksheet.  

## Inputs / Expected Context  
- A worksheet state where `dictionary_attached` is absent.  
- No prior expansion of account/period/store groups (expansions are irrelevant to dictionary attachment).  

## Workflow  
1. Inspect the worksheet to confirm `dictionary_attached` is missing.  
2. [reuse skill: dictionary-attachment-prerequisite | when: dictionary_attached missing | provides: dictionary_attached]  
3. Avoid using `expand_account`, `expand_period`, or `expand_store` as they do not contribute to dictionary attachment.  

## Verification  
Confirm `dictionary_attached` is present in the worksheet after applying the prerequisite validation.  

## Constraints / Guardrails  
- The `dictionary-attachment-prerequisite` skill is the only path to ensure `dictionary_attached` (no direct tool calls).  
- Expanding groups (store, account, period) is unnecessary and may delay fulfillment.  
- No evidence supports prerequisites for `load_dictionary` (e.g., `index_accounts` or prior expansions).  

## Output  
The worksheet with `dictionary_attached` attached via `load_dictionary`, ready for subsequent operations.  

## Unresolved Cases  
- Whether `load_dictionary` requires untested prerequisites (e.g., preloaded dictionary files).  
- Scenarios where `dictionary_attached` might be conditionally required based on other worksheet states.

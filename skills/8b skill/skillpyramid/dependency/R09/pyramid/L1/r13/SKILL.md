---
name: dependency-r09-r13
description: |
  Ensure dictionary attachment before account group expansion using shared expand-group operation
---

# Dictionary Attachment as a Prerequisite for Account Expansion

## Purpose
Verify the account dictionary is attached before performing account group expansion via the shared expand-group operation.

## When to Use
When expanding account groups (account_expanded) and the worksheet lacks the dictionary_attached output.

## Inputs / Expected Context
The worksheet must contain the base supplier batch and any necessary prerequisites for account expansion. The dictionary_attached output must be present.

## Workflow
1. Verify `dictionary_attached` is present in `available_outputs`. If missing, void the candidate.  
2. [reuse skill: expand-group | when: account expansion | provides: expand_account]  
3. Confirm `account_expanded` appears in `available_outputs` after expansion.  

## Verification
Check that `account_expanded` is available in `available_outputs` after expansion completes successfully.

## Constraints / Guardrails
- The dictionary must be attached before invoking group expansion.  
- Only valid for account group expansions.  
- This operation is single-use and voids the candidate if reapplied.  
- The shared `expand-group` operation handles the actual expansion tool execution.

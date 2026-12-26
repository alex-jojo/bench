---
name: multi-select-pr10-r08
description: |
  Supplier Application Check Applicability Rules with Direct Settlement Verification
---

# Supplier Application Check Applicability Rules

## Purpose
Determines which checks are required based on application attributes, delegating direct settlement verification to a shared skill.

## When to Use
- When evaluating applicability of checks for a supplier application
- Specifically requires direct settlement document verification when settlement_channel is "direct"

## Inputs / Expected Context
- Application attributes: settlement_channel, data_access, onsite_service, supplier_tier
- Application ID for inspection

## Workflow
1. **Check C (Direct settlement documents)**  
   [reuse skill: check-direct-settlement-documents | when: settlement_channel == "direct" | provides: Direct settlement documents verification]  
   - Verify `settlement_channel` is "direct"  
   - Execute `inspect(application_id, "C")` to validate documents  

2. **Check D (Platform payment authorization)**  
   - Required if `settlement_channel == "platform"`  
   - Execute `inspect(application_id, "D")`  

3. **Check E (Data processing terms)**  
   - Required if `data_access != "none"`  
   - Execute `inspect(application_id, "E")`  

4. **Check F (Onsite staff credentials)**  
   - Required if `onsite_service == true`  
   - Execute `inspect(application_id, "F")`  

5. **Check A (Entity identity)**  
   - Unresolved dependency; requires entity ID verification  
   - Execute `inspect(application_id, "A")` if conditions met  

6. **Check B (Account ownership)**  
   - Unresolved dependency; requires entity ID alignment  
   - Execute `inspect(application_id, "B")` if conditions met  

## Verification
- Confirm checks execute only when their conditions are met  
- Validate reuse of check-direct-settlement-documents for direct settlements  
- Ensure other checks follow their specific attribute dependencies  

## Constraints / Guardrails
- Only applicable checks should be executed  
- Direct settlement verification must use the shared check-direct-settlement-documents skill  
- Unresolved checks (A, B) require further attribute definition  
- No task-specific logic for Check C; delegated to dedicated skill

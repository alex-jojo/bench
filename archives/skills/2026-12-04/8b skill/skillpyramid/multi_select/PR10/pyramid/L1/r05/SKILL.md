---
name: multi-select-pr10-r05
description: |
  Supplier Application Check Applicability Rules with Check C Integration
---

# Supplier Application Check Applicability Rules with Check C Integration

## Purpose
Determines which checks are required for supplier applications based on attribute values, with integration of the shared Check C skill for direct settlements.

## When to Use
- When evaluating applicability of checks for a supplier application
- When `settlement_channel == "direct"` for Check C validation

## Inputs / Expected Context
- `settlement_channel`, `supplier_tier`, `onsite_service` attributes
- Application ID for inspection
- Check C reuse reference: [reuse skill: check-direct-settlement-documents | when: settlement_channel == "direct" | provides: Check C]

## Workflow
1. **Check A (Entity Identity)**  
   - Always inspect using `inspect(application_id, "A")`.  

2. **Check B (Account Ownership)**  
   - Inspect if `supplier_tier == "premium"` **or** `onsite_service == true` using `inspect(application_id, "B")`.  

3. **Check F (Onsite Staff Credentials)**  
   - Inspect if `onsite_service == true` using `inspect(application_id, "F")`.  

4. **Check C (Direct Settlement Documents)**  
   - Reuse shared skill: [reuse skill: check-direct-settlement-documents | when: settlement_channel == "direct" | provides: Check C]  
   - Validate via `inspect(application_id, "C")` when applicable.  

5. **Submit Report**:  
   - Include all applicable checks with findings and evidence IDs.  
   - Use `request_changes` if any applicable check has a defect.  
   - Final decision: `approve` if no defects in applicable checks.  

## Verification
- Confirm all required checks are inspected based on attribute values.  
- Ensure reuse reference for Check C is correctly triggered when `settlement_channel == "direct"`.  
- Validate findings match inspection results (e.g., "consistent", "defective").  

## Constraints / Guardrails
- Only apply checks based on explicit attribute conditions.  
- Do not inspect irrelevant checks (e.g., Check D/E unless required).  
- Check C must only execute when `settlement_channel == "direct"`.  

## Output
- List of applicable checks with findings and evidence IDs.  
- Final decision: `approve` or `request_changes`.

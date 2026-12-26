---
name: multi-select-pr10-r14
description: |
  Supplier Application Review Rules with Check C Reuse
---

# Supplier Application Review Rules  
**Based on Trajectory R14 (Step 1–4)**  

## Purpose
Provides rules for reviewing supplier applications, reusing the direct settlement document verification skill when applicable.

## When to Use
- When reviewing supplier applications with potential direct settlement channels
- When checks A, B, D, E, F require evaluation

## Inputs / Expected Context
- Application ID for inspection
- Attributes: `settlement_channel`, `supplier_tier`, `onsite_service`, `data_access`, `settlement_region`

## Workflow
1. **Check C (Direct Settlement Documents)**  
   [reuse skill: check-direct-settlement-documents | when: settlement_channel == "direct" | provides: Check C verification]  
   - Inspect Check C first if `settlement_channel == "direct"`  
   - Use `inspect(application_id, "C")` to validate document number, issuer verification, and validity on the application date  

2. **Checks A and B (Entity Identity, Account Ownership)**  
   - Apply regardless of attributes (no dependency confirmed)  
   - Verify applicant's name matches credentials (Check A)  
   - Confirm account owner's entity ID matches applicant (Check B)  

3. **Checks D, E, F (Platform Authorization, Data Terms, Onsite Credentials)**  
   - Evaluate based on attribute values:  
     - Check D: `settlement_channel == "platform"`  
     - Check E: `data_access` (none/anonymous/personal)  
     - Check F: `onsite_service` (true/false)  

4. **Submit Report**  
   - Use findings from applicable checks  
   - Apply `request_changes` if any defective material is found  
   - Final decision: `approve` if all checks pass  

## Verification
- Confirm Check C is only inspected when `settlement_channel == "direct"`  
- Validate Checks A/B are applied without attribute dependency  
- Ensure Checks D/E/F are evaluated based on their respective attributes  

## Constraints / Guardrails
- Only reuse Check C when `settlement_channel == "direct"`  
- No attribute dependency confirmed for Checks A/B  
- Checks D/E/F depend on unobserved attributes in this trajectory  

## Output
- Findings from applicable checks (C, A, B, D, E, F)  
- Evidence IDs from inspection results  
- Final decision: `approve` or `request_changes`

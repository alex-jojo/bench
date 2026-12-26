---
name: multi-select-pr10-r18
description: |
  Supplier Application Review Rules with Check C Reuse
---

# Supplier Application Review Rules with Check C Reuse

## Purpose
Applies review rules for supplier applications, reusing direct settlement document verification when applicable.

## When to Use
- When evaluating supplier applications with attributes `onsite_service`, `data_access`, `supplier_tier`, and `settlement_channel`

## Inputs / Expected Context
- Application ID for inspection
- Public attributes: `onsite_service`, `data_access`, `supplier_tier`, `settlement_channel`

## Workflow
1. **Check F (Onsite Staff Credentials)**  
   [reuse skill: check-direct-settlement-documents | when: settlement_channel == 'direct' | provides: Check C]  
   - Always inspect if `onsite_service` is `true`  
   - Verify staff credentials and validity  

2. **Check E (Data Processing Terms)**  
   - Always inspect if `data_access` is `personal`  
   - Validate purpose limitations, access controls, and deletion terms  

3. **Checks A and B (Entity Identity, Account Ownership)**  
   - Inspect if `supplier_tier` is `premium`  
   - Verify entity name matches credentials and account ownership  

4. **Check D (Platform Payment Authorization)**  
   - Inspect if `settlement_channel == "platform"`  
   - Validate authorizing entity and signature verification  

5. **Submit Report**  
   - Compile findings and evidence IDs for all applicable checks  
   - Request changes if any check has defective findings  

## Verification
- Confirm all applicable checks are inspected based on attribute values  
- Validate evidence IDs match inspection results  
- Ensure report includes only applicable checks with correct findings  

## Constraints / Guardrails
- Only inspect checks matching attribute conditions  
- Cannot inspect checks with defective findings  
- Must complete all applicable checks before submission  

## Output
- Report with findings and evidence IDs for applicable checks  
- Decision: `approve` or `request_changes` based on findings

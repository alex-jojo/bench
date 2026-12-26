---
name: multi-select-pr10-r15
description: |
  Supplier Application Check Applicability Rules with Direct Settlement Document Verification
---

# Supplier Application Check Applicability Rules with Direct Settlement Document Verification

## Purpose
Determines which checks are applicable for supplier applications based on predefined rules, with specialized handling for direct settlement document verification.

## When to Use
- When evaluating applicability of checks for a supplier application
- Specifically when `settlement_channel == "direct"` for document verification

## Inputs / Expected Context
- `settlement_channel`, `data_access`, `supplier_tier`, `onsite_service` attributes
- Application ID for inspection
- Trajectory-specific rules (e.g., R15)

## Workflow
1. **Check A (Entity Identity)**  
   - Inspect if `data_access` is `anonymous` or `personal`  
   - [reuse skill: check-direct-settlement-documents | when: settlement_channel == "direct" | provides: Check C]  
   - *Evidence*: Applied when `data_access` is not `none` (reward 1)

2. **Check B (Account Ownership)**  
   - Inspect if `supplier_tier` is `premium`  
   - *Evidence*: Applied when `supplier_tier` is `premium` (reward 1)

3. **Check D (Platform Payment Authorization)**  
   - Inspect if `settlement_channel` is `platform`  
   - *Evidence*: Applied when `settlement_channel` is `platform` (reward 1)

4. **Check F (Onsite Staff Credentials)**  
   - Inspect if `onsite_service` is `true`  
   - *Evidence*: Applied when `onsite_service` is `true` (reward 1)

5. **Check C (Direct Settlement Documents)**  
   - **Condition**: `settlement_channel == "direct"`  
   - **Action**:  
     - Call `inspect(application_id, "C")` to validate document number, issuer verification, and validity  
     - Record findings and evidence ID from inspection result  
   - *Evidence Not Observed*: Trajectory R15 used `platform`, so Check C was not inspected

## Verification
- Confirm all applicable checks (A, B, D, F) are inspected based on attribute values  
- Validate that Check C is properly delegated to `check-direct-settlement-documents` when condition met  
- Ensure findings and evidence IDs are correctly captured for all inspected checks

## Constraints / Guardrails
- Only applicable checks (A, B, D, F) are inspected  
- Check C is strictly delegated to `check-direct-settlement-documents` when `settlement_channel == "direct"`  
- Does not handle platform settlements or other channels  
- Requires valid application ID for inspection

## Output
- Applicable checks with findings and evidence IDs  
- Decision: `approve` if all findings are consistent, `request_changes` if defects found

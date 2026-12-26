---
name: multi-select-pr10-r01
description: |
  Provisional Skill for Supplier Application Review with Check C Reuse
---

# Provisional Skill for Supplier Application Review

## Purpose
Applies applicability rules and inspection procedures for supplier application reviews, delegating direct settlement document verification to a specialized skill.

## When to Use
- When reviewing supplier applications with potential direct settlement requirements
- When `settlement_channel == "direct"` for document verification

## Inputs / Expected Context
- Application ID for inspection
- `settlement_region`, `settlement_channel`, `data_access` attributes
- Task state indicating review requirements

## Workflow
1. **Check A (Entity Identity)**  
   [reuse skill: entity-identity-verification | when: always | provides: Check A]  
   - Always inspect to compare applicant's name with credential

2. **Check B (Account Ownership)**  
   [reuse skill: account-ownership-verification | when: settlement_region == "overseas" | provides: Check B]  
   - Inspect if `settlement_region` is overseas

3. **Check E (Data Processing Terms)**  
   [reuse skill: data-processing-terms-check | when: data_access == "personal" | provides: Check E]  
   - Inspect if `data_access` is personal

4. **Check C (Direct Settlement Documents)**  
   [reuse skill: check-direct-settlement-documents | when: settlement_channel == "direct" | provides: Check C]  
   - Verify `settlement_channel` is "direct"  
   - Use `inspect(application_id, "C")` to validate document number, issuer verification, and validity on the application date  
   - Record findings and evidence ID from the inspection result

## Verification
- Confirm all required checks (A, B, E, C) are inspected based on attributes
- Ensure inspection results are properly recorded and evaluated

## Constraints / Guardrails
- Only applicable checks are performed based on attribute values
- Requires valid application ID for inspections
- Does not handle platform settlements or other channels

## Output
- Findings from all applicable checks
- Evidence IDs from inspection results
- Final decision: approve or request_changes based on defect status

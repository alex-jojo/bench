---
name: multi-select-pr06-r06
description: |
  Supplier Application Check Applicability Rules with Reused Checks
---

# Supplier Application Check Applicability Rules

## Purpose
Determines which checks are required for a supplier application based on predefined rules, reusing mandatory entity identity verification as a shared component.

## When to Use
Apply these rules when evaluating supplier applications. Always perform entity identity (Check A) verification. Additional checks (B, C, E, D, F) depend on specific attributes like settlement channel, data access, and onsite service.

## Inputs / Expected Context
- Application attributes: `settlement_channel`, `data_access`, `onsite_service`, `supplier_tier`
- Applicant's entity name, credential, and entity ID
- Account owner's entity ID

## Workflow
1. **Mandatory Checks**:  
   [reuse skill: check-a-entity-identity | when: always | provides: entity identity verification]  
   - Perform Check A (Entity identity) regardless of other attributes.

2. **Conditional Checks**:  
   - **Check B (Account ownership)**: Required if account owner's entity ID matches applicant's.  
   - **Check C (Direct settlement documents)**: Required if `settlement_channel` is `direct`.  
   - **Check E (Data processing terms)**: Required if `data_access` is `personal`.  
   - **Check D (Platform payment authorization)**: Required if `settlement_channel` is `platform`.  
   - **Check F (Onsite staff credentials)**: Required if `onsite_service` is `true`.

3. **Submit Report**:  
   - Include findings from all applicable checks with evidence IDs.  
   - Use `request_changes` if any check has a defective finding (e.g., Check B).  
   - Complete all checks even after defects.

## Verification
- Confirm Check A is always executed.  
- Validate conditional checks match their attribute dependencies (e.g., `settlement_channel` for C/D).  
- Ensure findings align with inspection results and evidence.

## Constraints / Guardrails
- **Fixed Policy**: Rules apply uniformly across all applications.  
- **No Overlap**: Checks are independent; no attribute combinations are tested.  
- **Unresolved Cases**: Checks B, D, and F require explicit attribute evaluation.

## Output
- Findings from Check A, Check B, and any applicable conditional checks (C, E, D, F).  
- Evidence IDs from inspections for all executed checks.  
- Report decision: `approve` or `request_changes` based on defectiveness.

---
name: multi-select-pr03-r15
description: |
  Supplier Application Check Applicability Rules with Reuse
---

# Supplier Application Check Applicability Rules

## Purpose
Determine which checks are required for supplier applications based on attribute values and reusable components.

## When to Use
When evaluating supplier applications, this skill identifies mandatory and conditional checks using attribute values and shared operations.

## Inputs / Expected Context
- `settlement_region` (domestic/overseas)
- `settlement_channel` (direct/platform)
- `data_access` (none/anonymous/personal)
- `onsite_service` (true/false)
- `supplier_tier` (standard/premium)

## Workflow
1. **Check A (Entity Identity)**  
   [reuse skill: check-a-entity-identity | when: always | provides: identity verification]  
   - Mandatory for all applications.  
   - Compare applicant's name with credential name.  

2. **Check B (Account Ownership)**  
   - Applicable if `supplier_tier == "standard"`.  
   - Verify account owner's entity ID matches applicant's.  

3. **Check C (Direct Settlement Documents)**  
   - Applicable if `settlement_channel == "direct"`.  
   - Validate document number, issuer verification, and validity.  

4. **Check D (Platform Payment Authorization)**  
   - Applicable if `settlement_channel == "platform"`.  
   - Confirm authorizing entity and signature verification.  

5. **Check E (Data Processing Terms)**  
   - Applicable if `data_access == "personal"`.  
   - Ensure purpose limitations, access controls, and deletion terms are present.  

6. **Check F (Onsite Staff Credentials)**  
   - Applicable if `onsite_service == true`.  
   - Verify staff credentials and employer alignment.  

## Verification
- Confirm all applicable checks are inspected and evidence collected.  
- Ensure mandatory checks (Check A) are always applied.  

## Constraints / Guardrails
- Check A cannot be skipped or conditional.  
- Other checks follow attribute-based rules.  
- No attribute dependencies for Check A.  

## Output
- List of applicable checks with findings and evidence IDs.  
- Decision: `approve` or `request_changes` based on results.

---
name: multi-select-pr09-r10
description: |
  Supplier Application Review Rules with Reused Atomic Checks
---

# Supplier Application Review Rules with Reused Atomic Checks  

## Purpose
Apply supplier review checks using atomic validation skills for entity identity and onsite credentials, while retaining distinct workflows for other checks.

## When to Use
- When reviewing supplier applications with attributes: settlement_channel, data_access, onsite_service, and supplier_tier
- When checks C, E, and D require attribute-based evaluation

## Inputs / Expected Context
- Application ID
- `settlement_channel` (direct/platform)
- `data_access` (none/anonymous/personal)
- `onsite_service` (true/false)
- `supplier_tier` (standard/premium)
- Applicant name and credential data
- Staff member's employer and credential validity

## Workflow
1. **Check B (Account Ownership):**  
   - Always required. Verify account owner's entity ID matches applicant.

2. **[reuse skill: check-a-and-f-identity-and-credentials | when: always required for Check A | provides: entity identity verification]**

3. **Check C (Direct Settlement Documents):**  
   - Required if `settlement_channel == direct`. Verify document number, issuer, and validity.

4. **Check E (Data Processing Terms):**  
   - Required if `data_access == personal`. Confirm purpose limitations, access controls, and deletion terms.

5. **[reuse skill: check-a-and-f-identity-and-credentials | when: onsite_service == true | provides: onsite staff credential validation]**

6. **Check D (Platform Payment Authorization):**  
   - Required if `settlement_channel == platform` or `settlement_region == overseas`. Verify authorizing entity and signature.

7. **Submit Report:**  
   - Include all applicable checks with findings and evidence IDs from inspections.  
   - Use `request_changes` if any check has a defective finding.  
   - Reserve one call for `submit_report` after completing all inspections.

## Verification
- Check B: Confirm entity ID match in inspection evidence
- Check C: Validate document authenticity and validity
- Check E: Confirm data processing terms are complete
- Check D: Verify platform authorization records

## Constraints / Guardrails
- Check A and F must be inspected even if other checks fail
- Check B has no attribute dependencies
- Check C depends solely on `settlement_channel`
- Check E depends solely on `data_access`
- Check D depends on `settlement_channel` or `settlement_region`

## Output
- Findings for all applicable checks
- Evidence IDs from inspections
- Final decision: approve or request_changes

---
name: multi-select-pr09-r19
description: |
  Supplier Application Review with Reused Atomic Checks
---

# Supplier Application Review with Reused Atomic Checks

## Purpose
Execute supplier application review using atomic checks for entity identity and onsite staff credentials, while maintaining distinct workflows for other checks.

## When to Use
- When reviewing supplier applications requiring checks A (entity identity) and F (onsite staff credentials) as atomic components
- For applications where other checks (B, C, D, E) have attribute-specific applicability rules

## Inputs / Expected Context
- Application ID
- `onsite_service` boolean value
- `data_access` value (anonymous/personal/none)
- `settlement_channel` value (direct/platform)
- `settlement_region` value (domestic/overseas)
- `supplier_tier` value (standard/premium)
- Applicant name and credential information
- Staff member's employer and credential validity data

## Workflow
1. **Check A**: [reuse skill: check-a-and-f-identity-and-credentials | when: always | provides: entity identity verification] - Always required for all applications
2. **Check B**: If `data_access == 'anonymous'`, inspect account ownership entity ID match
3. **Check C**: If `settlement_channel == 'direct'`, verify direct settlement documents
4. **Check D**: If `settlement_channel == 'direct'`, inspect platform payment authorization (unresolved rule)
5. **Check E**: If `data_access == 'personal'`, validate data processing terms (unresolved rule)
6. **Check F**: [reuse skill: check-a-and-f-identity-and-credentials | when: onsite_service == true | provides: staff credential validation] - Required only for onsite services

## Verification
- Confirm Check A findings in inspection evidence
- Validate Check F credentials when `onsite_service == true`
- Verify other checks against their attribute conditions

## Constraints / Guardrails
- Must inspect all checks even if one fails
- Check D and E applicability conditions require further validation
- Cannot modify atomic skill logic - only delegate execution

## Output
- Findings for all applicable checks
- Evidence IDs from inspections
- Decision: approve or request_changes based on defect presence

---
name: multi-select-pr09-r15
description: |
  Supplier Application Check Applicability Rules with Reuse
---

# Supplier Application Check Applicability Rules with Reuse

## Purpose
Determine applicable checks for supplier applications using standardized atomic validations for entity identity (Check A) and onsite staff credentials (Check F), while retaining distinct workflows for other checks.

## When to Use
- When evaluating supplier applications with potential onsite service requirements
- When needing to apply mandatory entity verification checks

## Inputs / Expected Context
- Application ID
- `onsite_service` boolean value
- `data_access` attribute value
- `settlement_channel` attribute value
- `applicant_name` and `credential_name` for Check A
- Staff member's employer and credential validity for Check F

## Workflow
1. [reuse skill: check-a-and-f-identity-and-credentials | when: `onsite_service == true` or always required | provides: Entity identity verification and onsite credentials check]
2. **Check B**: Inspect only if `data_access` is `anonymous`
3. **Check C**: Inspect if `settlement_channel` is `direct`
4. **Check D**: Inspect if `settlement_channel` is `platform`
5. **Check E**: Inspect if `data_access` is `personal` or `anonymous`

## Verification
- Confirm Check A and F findings from inspection evidence
- Validate Check B results when `data_access` = `anonymous`
- Verify Check C/D/E applicability based on attribute values

## Constraints / Guardrails
- Must inspect all applicable checks even if one fails
- Check B, C, D, E require explicit attribute conditions
- Cannot infer attribute values beyond provided observations

## Output
- Applicable check findings with evidence IDs
- Decision to approve or request changes based on defectiveness

---
name: multi-select-pr09-r17
description: |
  Supplier Application Review with Reused Identity and Credentials Checks
---

# Supplier Application Review with Reused Identity and Credentials Checks

## Purpose
Review supplier applications using shared atomic checks for entity identity (Check A) and onsite staff credentials (Check F), alongside platform payment authorization (Check D).

## When to Use
- When reviewing applications with potential platform settlements (`settlement_channel: platform`)
- When entity identity verification is required (always applicable)
- When onsite staff credentials need validation (`onsite_service: true`)

## Inputs / Expected Context
- Application ID
- `settlement_channel` value (platform/direct)
- `onsite_service` boolean
- Applicant name and credential data
- Staff member's employer and credential details

## Workflow
1. [reuse skill: check-a-and-f-identity-and-credentials | when: entity identity or onsite service required | provides: standardized identity and credentials verification]
2. If `settlement_channel == "platform"`, inspect Check D for payment authorization
3. For other checks (B, C, E), apply based on attribute conditions
4. Aggregate findings and submit report

## Verification
- Confirm Check A passes through credential name matching
- Validate Check F credentials when `onsite_service == true`
- Verify Check D authorization for platform settlements

## Constraints / Guardrails
- Always perform Check A regardless of application attributes
- Check F is conditional on `onsite_service` value
- Check D is only required for platform settlements
- Must inspect all applicable checks even if one fails

## Output
- Findings for Check A, F, and D (if applicable)
- Evidence IDs from inspections
- Final approval or change request decision

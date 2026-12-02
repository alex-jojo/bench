---
name: multi-select-pr09-r03
description: |
  Supplier Application Review Rules with Reused Atomic Checks
---

# Supplier Application Review Rules

## Purpose
Apply review rules for supplier applications, reusing atomic checks for entity identity (Check A) and onsite staff credentials (Check F) through the `check-a-and-f-identity-and-credentials` skill.

## When to Use
- When reviewing supplier applications with potential onsite service requirements
- When verifying entity identity mandates
- When evaluating staff credential validity for on-site operations

## Inputs / Expected Context
- Application ID
- `onsite_service` boolean value
- `settlement_channel` value (platform/direct)
- `applicant_name` and `credential_name` for Check A
- Staff member's employer and credential validity for Check F

## Workflow
1. [reuse skill: check-a-and-f-identity-and-credentials | when: entity identity or onsite service required | provides: standardized checks A and F]
2. If `settlement_channel` is `platform`, perform Check D (Platform payment authorization)
3. Submit report with findings from all applicable checks
4. Use `request_changes` if any check has defective findings

## Verification
- Confirm Check A findings match entity name verification through the shared skill
- Validate Check F results against onsite service status using the shared skill
- Ensure Check D applies correctly to platform settlements when required

## Constraints / Guardrails
- Always use the `check-a-and-f-identity-and-credentials` skill for Check A and F
- Only apply Check D when `settlement_channel` is `platform`
- Must inspect all applicable checks even after defects are found
- Preserve original inspection procedures for Check D and other task-specific checks

## Output
- Findings from Check A, Check F, and Check D
- Evidence IDs from inspections
- Final approval or request_changes decision

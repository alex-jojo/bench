---
name: multi-select-pr09-r09
description: |
  Supplier Application Review Rules with Reuse of Core Identity and Credentials Checks
---

# Supplier Application Review Rules

## Purpose
Apply applicability rules for supplier application checks, reusing atomic operations for entity identity (Check A) and onsite staff credentials (Check F) through standardized delegation.

## When to Use
- When reviewing supplier applications with potential onsite service requirements
- When entity identity verification is mandatory
- When assessing staff credential validity for on-site operations

## Inputs / Expected Context
- Application ID
- `onsite_service` boolean value
- `applicant_name` and `credential_name` for Check A
- Staff member's employer and credential validity for Check F
- `settlement_channel` for Check C
- `data_access` for Check E

## Workflow
1. [reuse skill: check-a-and-f-identity-and-credentials | when: entity identity required | provides: mandatory identity verification]
2. [reuse skill: check-a-and-f-identity-and-credentials | when: onsite_service == true | provides: onsite staff credential validation]
3. For Check B (Account Ownership):
   - Always inspect account owner entity ID match
4. For Check C (Direct Settlement Documents):
   - If `settlement_channel == "direct"`, inspect document validity
   - Handle material defects by requesting changes
5. For Check D (Platform Payment Authorization):
   - Inspect when `settlement_channel == "platform"`
6. For Check E (Data Processing Terms):
   - Inspect when `data_access == "personal"` or "anonymous"

## Verification
- Confirm Check A passes through identity match verification
- Validate Check F credentials when `onsite_service == true`
- Ensure defective materials trigger appropriate decision logic
- Verify all checks are inspected per applicability rules

## Constraints / Guardrails
- Always inspect Check A and B
- Check F depends solely on `onsite_service` value
- Check C requires `settlement_channel == "direct"`
- Check D requires `settlement_channel == "platform"`
- Check E depends on `data_access` type
- Must inspect all applicable checks regardless of prior findings

## Output
- Findings for all applicable checks
- Evidence IDs from inspections
- Decision (approve/request_changes based on defects)

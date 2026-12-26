---
name: multi-select-pr09-r01
description: |
  Supplier Application Review Rules with Reused Atomic Checks
---

# Supplier Application Review Rules

## Purpose
Apply review rules for supplier applications, delegating entity identity (Check A) and onsite credentials (Check F) to atomic skills while maintaining task-specific checks.

## When to Use
- When reviewing supplier applications with standard or premium tiers
- When checks A (Entity Identity) and F (Onsite Staff Credentials) need atomic validation

## Inputs / Expected Context
- Application ID
- `onsite_service` boolean value
- `applicant_name` and `credential_name` for Check A
- Staff member's employer and credential validity for Check F
- `data_access` value for Check E
- `settlement_region` and `settlement_channel` for Checks C and D

## Workflow
1. [reuse skill: check-a-and-f-identity-and-credentials | when: always required for Check A | provides: entity identity verification]
2. Perform Check B (Account Ownership) - Compare entity IDs
3. Evaluate Check E (Data Processing Terms) - Required when `data_access` is personal
4. Inspect conditional checks:
   - Check C (Direct Settlement Documents) if `settlement_region` is overseas and `settlement_channel` is platform
   - Check D (Platform Payment Authorization) if `settlement_channel` is platform
   - Check F (Onsite Staff Credentials) if `onsite_service` is true
5. Aggregate findings and determine approval status

## Verification
- Confirm Check A findings match credential verification evidence
- Validate Check F credentials when `onsite_service == true`
- Ensure all required checks (A, B, E) pass without defects

## Constraints / Guardrails
- Always inspect Check A and F even if other checks fail
- Delegates Check A and F to atomic skill for consistent validation
- Maintains original workflow for non-shared checks (B, C, D, E)

## Output
- Aggregated findings from all applicable checks
- Evidence IDs from inspections
- Final decision: approve or request_changes

---
name: multi-select-pr09-r13
description: |
  Supplier Application Review Rules with Reuse of Atomic Checks
---

# Supplier Application Review Rules

## Purpose
Review supplier applications by applying applicability rules to checks B, C, D, E, and delegating mandatory checks A and F to an atomic skill.

## When to Use
- When evaluating supplier applications with attributes affecting check applicability
- When requiring mandatory entity identity verification (Check A) and conditional onsite staff credential checks (Check F)

## Inputs / Expected Context
- Application ID
- `onsite_service` boolean value
- `applicant_name` and `credential_name` for Check A
- Staff member's employer and credential validity for Check F
- `settlement_channel`, `settlement_region`, `data_access`, and `supplier_tier` attributes

## Workflow
1. [reuse skill: check-a-and-f-identity-and-credentials | when: always required for Check A or onsite_service == true for Check F | provides: Entity identity verification and onsite staff credential checks]
2. Inspect Check B (Account Ownership) if `settlement_channel == "platform"`
3. Inspect Check E (Data Processing Terms) only if `data_access != "none"`
4. Inspect Check C (Direct Settlement Documents) if `settlement_region == "domestic"` and `settlement_channel == "direct"`
5. Inspect Check D (Platform Payment Authorization) if `settlement_channel == "platform"` or `settlement_region == "overseas"`
6. Evaluate findings from all inspected checks
7. Apply decision logic based on defectiveness of findings

## Verification
- Confirm Check A and F findings through evidence from the atomic skill
- Validate other checks against their respective attribute conditions
- Ensure all inspected checks have proper evidence IDs

## Constraints / Guardrails
- Always inspect Check A and F even if other checks fail
- Delegates Check A and F to atomic skill for reuse
- Maintains original workflow for other checks (B, C, D, E)
- Requires complete inspection of all applicable checks before decision

## Output
- Findings from Check A (always required) and Check F (conditional)
- Evidence IDs from inspections of all applicable checks
- Final decision: approve or request_changes based on defectiveness

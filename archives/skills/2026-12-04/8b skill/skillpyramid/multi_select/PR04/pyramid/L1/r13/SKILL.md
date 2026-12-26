---
name: multi-select-pr04-r13
description: |
  Apply supplier review rules with mandatory entity identity verification
---

# Supplier Review Applicability Rules

## Purpose
Apply conditional checks for supplier applications, starting with mandatory entity identity verification.

## When to Use
When reviewing supplier applications that require entity identity verification as a prerequisite.

## Inputs / Expected Context
- Application attributes: `settlement_channel`, `data_access`, `onsite_service`, `supplier_tier`
- Credential information for entity identity verification

## Workflow
1. [reuse skill: check-entity-identity | when: always | provides: entity identity verification]
2. If `settlement_channel = platform`, inspect Check D (Platform Payment Authorization)
3. If `data_access = personal`, inspect Check E (Data Processing Terms)
4. For other checks (B, C, F), evaluate based on additional attributes not observed in this trajectory

## Verification
1. Confirm entity identity verification shows "consistent" match between applicant and credential names
2. Validate inspection evidence for conditional checks D and E when their triggers are met

## Constraints / Guardrails
- Entity identity verification is always required (no attribute dependencies)
- Conditional checks D and E depend on specific attributes
- Other checks (B, C, F) require additional attribute evaluations not observed in this trajectory

## Output
Evidence IDs from inspections of applicable checks, starting with entity identity verification

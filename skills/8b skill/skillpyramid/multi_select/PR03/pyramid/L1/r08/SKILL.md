---
name: multi-select-pr03-r08
description: |
  Supplier Application Check Applicability Rules (reusing Check A)
---

# Supplier Application Check Applicability Rules

## Purpose
Determine which checks to apply based on application attributes, including mandatory Check A for entity identity verification.

## When to Use
When reviewing supplier applications according to the fixed review policy. Always includes Check A, with additional checks based on attributes.

## Inputs / Expected Context
- Application attributes: settlement_channel, onsite_service, supplier_tier, settlement_region, data_access
- Evidence from inspections of checks A-F

## Workflow
[reuse skill: check-a-entity-identity | when: always | provides: entity identity verification]
1. Inspect Check A using the reusable entity identity verification skill
2. Inspect Check C if settlement_channel is "direct"
3. Inspect Check F if onsite_service is "true"
4. Inspect Check B and E based on attribute conditions when evidence is available

## Verification
Confirm all required checks are inspected with appropriate findings. Check A must always show evidence of name matching.

## Constraints / Guardrails
- Check A must be applied unconditionally
- Other checks follow attribute-based conditions
- Cannot skip Check A or inspect it conditionally

## Output
Evidence from all inspected checks, with Check A's verification result included through the reused skill

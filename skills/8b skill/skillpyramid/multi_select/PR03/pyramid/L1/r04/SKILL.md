---
name: multi-select-pr03-r04
description: |
  Supplier Review Applicability Rules with Check A Reuse
---

# Provisional Skill: Supplier Review Applicability Rules

## Purpose
Determine applicable checks for supplier applications using reusable Check A and attribute-based conditions for other checks.

## When to Use
For all supplier applications requiring applicability rule evaluation. Always applies Check A unconditionally.

## Inputs / Expected Context
- Supplier application attributes: supplier_tier, settlement_region, settlement_channel, data_access, onsite_service
- Entity verification records
- Application-specific evidence materials

## Workflow
1. [reuse skill: check-a-entity-identity | when: always | provides: entity identity verification]
2. If `settlement_channel = "direct"`, inspect Check C
3. If `data_access = "personal"`, inspect Check E
4. If `supplier_tier = "premium"`, inspect Check B
5. If `onsite_service = true`, inspect Check F
6. If `settlement_channel = "platform"`, inspect Check D
7. Submit report with findings and evidence IDs for all applicable checks
8. Decision: request_changes if any applicable check has defective findings, otherwise approve

## Verification
Confirm Check A is always applied first, then attribute-based checks according to their conditions. Validate evidence IDs match inspected checks.

## Constraints / Guardrails
- Check A must be applied unconditionally for all applications
- Other checks follow their defined attribute conditions
- Cannot skip Check A or conditional checks without explicit policy override
- Must use exact evidence IDs from inspection results

## Output
Structured report with findings, evidence IDs, and approval status based on applicable checks

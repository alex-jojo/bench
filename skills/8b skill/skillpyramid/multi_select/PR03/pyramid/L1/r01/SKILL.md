---
name: multi-select-pr03-r01
description: |
  Supplier Application Check Applicability Rules with Check A reuse
---

# Supplier Application Check Applicability Rules

## Purpose
Determine which checks are required for supplier applications based on attribute values and policy rules.

## When to Use
For evaluating supplier applications against fixed review policies. Always required for Check A.

## Inputs / Expected Context
- Application attributes: supplier_tier, settlement_region, settlement_channel, data_access, onsite_service
- Historical inspection evidence
- Check definitions from shared skills

## Workflow
1. [reuse skill: check-a-entity-identity | when: Always required | provides: Entity identity verification]
2. Check B (Account Ownership) - Required when `supplier_tier = premium`
3. Check D (Platform Payment Authorization) - Required when `settlement_channel = platform`
4. Other checks (C, E, F) evaluated based on unresolved conditions
5. Submit report with applicable checks, findings, and evidence IDs

## Verification
Confirm Check A is applied unconditionally. Validate other checks against attribute conditions.

## Constraints / Guardrails
- Check A must always be applied (no attribute dependencies)
- Other checks follow specific attribute-based rules
- Cannot skip Check A under any circumstances

## Output
Report with applicable checks, findings, and evidence IDs for application review

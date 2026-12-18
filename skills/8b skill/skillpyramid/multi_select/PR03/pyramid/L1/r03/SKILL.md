---
name: multi-select-pr03-r03
description: |
  Supplier Application Check Applicability Rules with Check A reuse
---

# Supplier Application Check Applicability Rules

## Purpose
Determine which checks to apply based on application attributes and policy rules.

## When to Use
For all supplier applications requiring check applicability determination.

## Inputs / Expected Context
- Application attributes: settlement_region, settlement_channel, data_access, onsite_service, supplier_tier
- Evidence trajectory data
- Check definitions

## Workflow
1. [reuse skill: check-a-entity-identity | when: Always required | provides: Entity identity verification]
2. [reuse skill: check-b-account-ownership | when: Always required | provides: Account ownership verification]
3. For Check C: If settlement_region = overseas OR settlement_channel = platform, inspect documents
4. For Checks D-F: Evaluate based on specific attribute conditions when evidence is available

## Verification
Confirm all required checks are applied according to policy rules. Verify evidence trajectory matches applied checks.

## Constraints / Guardrails
- Must apply Check A and B unconditionally
- Cannot skip checks without explicit policy justification
- Attribute dependencies must be strictly followed for conditional checks

## Output
Applicability determination for all checks with evidence IDs and findings

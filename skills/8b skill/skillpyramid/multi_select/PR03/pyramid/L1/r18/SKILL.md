---
name: multi-select-pr03-r18
description: |
  Supplier Application Check Applicability Rules with Check A Reuse
---

# Supplier Application Check Applicability Rules with Check A Reuse

## Purpose
Determine which checks apply to a supplier application based on attribute values, with Check A as an unconditional prerequisite.

## When to Use
When evaluating applicability of checks for a supplier application. Always requires Check A first.

## Inputs / Expected Context
- Application attributes: supplier_tier, settlement_region, settlement_channel, data_access, onsite_service
- Evidence from Check A verification

## Workflow
1. [reuse skill: check-a-entity-identity | when: always | provides: entity identity verification]
2. Evaluate other checks based on attributes:
   - Check B: if settlement_region == "overseas"
   - Check C: if settlement_channel == "direct"
   - Check E: if data_access != "none"
   - Check D: if settlement_channel == "platform"
   - Check F: if onsite_service == true

## Verification
Confirm all checks are evaluated based on their attribute conditions and Check A is completed first.

## Constraints / Guardrails
- Check A is mandatory and must complete successfully
- No attribute dependencies for Check A
- Other checks depend on at most two attributes each

## Output
Applicability determination for checks B-F based on attribute values

---
name: multi-select-pr03-r20
description: |
  Supplier Application Review Rules with Check A Reuse
---

# Supplier Application Review Rules

## Purpose
Evaluate supplier applications using standardized checks, with Check A as an unconditional prerequisite.

## When to Use
For all supplier applications. Check A is always required; other checks depend on specific attributes.

## Inputs / Expected Context
- Application ID
- Supplier attributes (supplier_tier, settlement_region, settlement_channel, data_access, onsite_service)
- Entity verification records

## Workflow
1. [reuse skill: check-a-entity-identity | when: always | provides: entity identity verification]
2. If Check A passes, proceed to evaluate other checks based on attributes:
   - Check B (Account Ownership) if supplier_tier == "premium"
   - Check F (Onsite Staff Credentials) if onsite_service == true
3. For checks without defined rules (C, D, E), inspect based on contextual attributes

## Verification
Confirm Check A passes, and other checks are applied according to their conditions.

## Constraints / Guardrails
- Check A must always be applied first
- Other checks follow their defined attribute dependencies
- Cannot skip Check A under any circumstances

## Output
Review findings and evidence IDs for all applicable checks

---
name: multi-select-pr04-r16
description: |
  Determine applicable checks for supplier review with entity identity verification
---

# Supplier Review Applicability Rules with Entity Identity Check

## Purpose
Identify which checks apply to a supplier application based on attributes, with entity identity verification as a mandatory prerequisite.

## When to Use
- Always required: [reuse skill: check-entity-identity | when: name verification | provides: entity match confirmation]
- Conditional checks: B-F based on attributes like settlement_channel, data_access, etc.

## Inputs / Expected Context
- Application attributes: settlement_region, settlement_channel, data_access, onsite_service, supplier_tier
- Credential information for entity verification

## Workflow
1. [reuse skill: check-entity-identity | when: always | provides: entity identity verification]
2. Evaluate conditional checks based on attributes:
   - Check E: If data_access ≠ "none" **and** supplier_tier = "premium"
   - Check B: If settlement_channel = "platform"
   - (Other checks C/D/F remain unresolved per observations)
3. Collect findings and evidence IDs from all applicable checks
4. Submit report with findings and decision (approve/request_changes)

## Verification
Confirm all applicable checks have been inspected and findings are consistent. Use `approve` if no defects found, `request_changes` if any findings are defective.

## Constraints / Guardrails
- Check A is always required (no attribute dependencies)
- Conditional checks may have unresolved applicability rules
- Defective material does not affect check applicability determination
- Must inspect all applicable checks before submission

## Output
Evidence IDs from successful inspections of applicable checks, along with final decision (approve/request_changes)

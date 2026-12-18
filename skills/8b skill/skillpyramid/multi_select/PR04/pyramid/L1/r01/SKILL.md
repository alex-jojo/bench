---
name: multi-select-pr04-r01
description: |
  Supplier Application Check Applicability Rules (reuses attribute-based applicability logic)
---

# Supplier Application Check Applicability Rules

## Purpose
Determine applicable checks for supplier applications by reusing attribute-based applicability rules.

## When to Use
- When evaluating check applicability for a supplier application
- When determining which checks to inspect based on attribute values

## Inputs / Expected Context
- Application attributes: settlement_channel, data_access, supplier_tier, onsite_service, settlement_region

## Workflow
1. [reuse skill: check-applicability-attribute-rules | when: attribute values are known | provides: applicability determination]
2. Inspect applicable checks based on returned findings
3. Submit a report with evidence IDs for all applicable checks
4. Decision: approve if consistent, request_changes if defects found

## Verification
- Confirm attribute values match defined conditions
- Validate only applicable checks are inspected
- Ensure findings align with attribute-based rules

## Constraints / Guardrails
- Relies on check-applicability-attribute-rules for attribute dependencies
- Maintains task-specific logic beyond shared rules
- No attribute dependencies for Check A

## Output
- List of applicable checks with evidence IDs
- Findings for each applicable check

---
name: multi-select-pr04-r13
description: |
  Determine check applicability using shared attribute rules
---

# Supplier Application Check Applicability Rules

## Purpose
Use shared attribute-based rules to determine which checks are applicable for a supplier application.

## When to Use
- When evaluating check applicability for a supplier application
- When determining which checks to inspect based on attribute values

## Inputs / Expected Context
- Application attributes: settlement_channel, data_access, supplier_tier, onsite_service, settlement_region

## Workflow
[reuse skill: check-applicability-attribute-rules | when: attribute-based applicability | provides: check applicability rules]
1. Apply shared attribute rules to determine applicable checks
2. Submit report with applicable checks and findings
3. Make approval or request changes decision based on results

## Verification
- Confirm attribute values match defined conditions in shared skill
- Validate that only applicable checks are inspected
- Ensure findings align with attribute-based rules from shared skill

## Constraints / Guardrails
- Delegates to shared skill for attribute-based applicability
- Maintains original policy constraints from source skill
- Preserves task-specific logic beyond shared rules

## Output
- List of applicable checks with evidence IDs
- Findings for each applicable check

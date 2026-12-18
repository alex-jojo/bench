---
name: multi-select-pr04-r15
description: |
  Supplier Application Check Applicability Rules with Reuse
---

# Supplier Application Check Applicability Rules with Reuse

## Purpose
Determine applicable checks for supplier applications using attribute-based rules while maintaining task-specific workflows.

## When to Use
- When evaluating check applicability for a supplier application
- When determining which checks to inspect based on attribute values

## Inputs / Expected Context
- Application attributes: settlement_channel, data_access, supplier_tier, onsite_service, settlement_region

## Workflow
1. [reuse skill: check-applicability-attribute-rules | when: evaluating check applicability | provides: attribute-based check rules]
2. Inspect **A** (Entity identity) - always required.
3. Inspect **B** (Account ownership) if `supplier_tier == "premium"`.
4. Inspect **C** (Direct settlement documents) if `settlement_channel == "direct"`.
5. Inspect **E** (Data processing terms) if `data_access == "personal"`.
6. Complete remaining checks (D, F) even if defects are found.
7. Submit report with applicable checks and findings.

## Verification
- Confirm attribute values match defined conditions
- Validate that only applicable checks are inspected
- Ensure findings align with attribute-based rules

## Constraints / Guardrails
- Each check depends on at most two attributes
- No attribute dependencies for Check A
- Rules are derived from observed rewards (1 = applies, 0 = does not apply)

## Output
- List of applicable checks with evidence IDs
- Findings for each applicable check

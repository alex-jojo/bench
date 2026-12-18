---
name: multi-select-pr04-r08
description: |
  Determine check applicability using attribute-based rules with reusable logic
---

# Supplier Application Check Applicability Rules

## Purpose
Determine which checks are applicable based on public attributes using reusable attribute-based rules from the shared skill.

## When to Use
- When evaluating check applicability for a supplier application
- When determining which checks to inspect based on attribute values

## Inputs / Expected Context
- Application attributes: settlement_channel, data_access, supplier_tier, onsite_service, settlement_region

## Workflow
1. [reuse skill: check-applicability-attribute-rules | when: attribute-based rules | provides: check applicability]
2. Use `inspect` for all applicable checks identified by the shared skill
3. Submit a report with findings and evidence IDs for all applicable checks
4. Use `request_changes` if any check has a defective finding, otherwise use `approve`

## Verification
- Confirm attribute values match defined conditions in the shared skill
- Validate that only applicable checks are inspected
- Ensure findings align with attribute-based rules from the shared skill

## Constraints / Guardrails
- Delegates to reusable attribute-based rules skill
- Follows the same applicability logic as the shared skill
- Maintains original inspection and submission procedure

## Output
- List of applicable checks with evidence IDs
- Findings for each applicable check

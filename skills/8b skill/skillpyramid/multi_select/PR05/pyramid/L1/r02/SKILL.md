---
name: multi-select-pr05-r02
description: |
  Supplier application review with attribute-based check applicability
---

# Provisional Skill for Supplier Application Review

## Purpose
Evaluates supplier applications by determining check applicability using attribute-based rules and submitting review findings

## When to Use
- When reviewing supplier applications with attribute-based check requirements
- When needing to determine which checks to inspect based on application attributes

## Inputs / Expected Context
- settlement_channel (platform/direct)
- data_access (none/anonymous/personal)
- supplier_tier (standard/premium)
- onsite_service (true/false)
- settlement_region (domestic/overseas)

## Workflow
1. [reuse skill: attribute-based-check-applicability | when: attribute values are available | provides: applicable check list]
2. Inspect all applicable checks from the determined list
3. Collect findings and evidence IDs for each inspected check
4. Submit report with findings, evidence IDs, and decision
5. Decision: approve if all applicable checks pass, request_changes if any check fails

## Verification
- Confirm checks are selected based on attribute values
- Ensure no checks are included that don't match defined conditions
- Validate report includes all applicable checks with proper evidence

## Constraints / Guardrails
- Relies on attribute-based-check-applicability for applicability determination
- Follows policy of at most two attribute dependencies per check
- Does not include task-specific logic beyond check execution

## Output
- Report with findings, evidence IDs, and decision (approve/request_changes)
- List of applicable checks with inspection results

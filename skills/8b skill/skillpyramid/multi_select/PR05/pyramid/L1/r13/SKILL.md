---
name: multi-select-pr05-r13
description: |
  Supplier Application Review Rules with attribute-based check applicability
---

## Purpose
Evaluates supplier applications by determining applicable checks using attribute-based rules and submitting review findings

## When to Use
- When reviewing supplier applications with attribute-based check requirements
- When determining which checks to inspect based on application attributes

## Inputs / Expected Context
- settlement_channel (platform/direct)
- data_access (none/anonymous/personal)
- supplier_tier (standard/premium)
- onsite_service (true/false)
- settlement_region (domestic/overseas)

## Workflow
1. [reuse skill: attribute-based-check-applicability | when: attributes are available | provides: check applicability determination]
2. For each applicable check:
   - Inspect required evidence using inspect(application_id, check_id)
   - Record findings and evidence IDs
3. Submit report with:
   - Applicable checks and their findings
   - Decision to approve or request changes based on defects
4. Handle unresolved checks (C, E, F) with additional attribute evaluations when new evidence arises

## Verification
- Confirm checks are selected based on attribute values from attribute-based-check-applicability
- Ensure report includes all applicable checks with valid evidence IDs
- Validate decision logic follows policy constraints

## Constraints / Guardrails
- Relies on attribute-based-check-applicability for applicability determination
- Follows policy of at most two attribute dependencies per check
- Maintains task-specific review procedures after extracting shared logic

## Output
- Report with applicable checks, findings, evidence IDs, and decision

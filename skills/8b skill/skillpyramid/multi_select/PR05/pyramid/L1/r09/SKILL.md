---
name: multi-select-pr05-r09
description: |
  Supplier Application Review Rules with attribute-based check applicability using shared determination
---

## Purpose
Applies review rules to supplier applications using attribute-based check applicability determination through a shared skill

## When to Use
- When evaluating supplier applications for review
- When determining which checks to perform based on application attributes

## Inputs / Expected Context
- Application attributes: settlement_channel, data_access, supplier_tier, onsite_service, settlement_region
- Check applicability rules from attribute-based-check-applicability

## Workflow
1. [reuse skill: attribute-based-check-applicability | when: attribute values are available | provides: applicable checks]
2. Select applicable checks based on returned list
3. Inspect each applicable check using inspect() with check_id
4. Collect findings and evidence IDs from successful inspections
5. Submit report with findings and evidence IDs
6. Use request_changes if any finding is defective
7. Complete all checks before submission

## Verification
- Confirm checks are selected based on attribute combinations from attribute-based-check-applicability
- Ensure all applicable checks are inspected
- Validate report contains correct findings and evidence IDs

## Constraints / Guardrails
- Relies on attribute-based-check-applicability for applicability determination
- Follows policy of at most two attribute dependencies per check
- Requires complete inspection of all applicable checks

## Output
- Report with findings and evidence IDs for applicable checks
- Decision to approve or request changes based on findings

---
name: multi-select-pr05-r05
description: |
  Supplier Application Check Applicability Rules with Reuse
---

## Purpose
Evaluates check applicability for supplier applications using attribute-based conditions and reuses a shared determination skill

## When to Use
- When assessing which checks to apply to a supplier application
- When determining inspection requirements based on attribute combinations

## Inputs / Expected Context
- settlement_channel (platform/direct)
- data_access (none/anonymous/personal)
- supplier_tier (standard/premium)
- onsite_service (true/false)
- settlement_region (domestic/overseas)

## Workflow
1. [reuse skill: attribute-based-check-applicability | when: attribute values are available | provides: applicable checks list]
2. For each applicable check from the shared skill:
   - Call inspect() with check_id and application_id
   - Record findings and evidence IDs
3. After inspecting all applicable checks:
   - Call submit_report() with findings and evidence IDs
   - Use decision "approve" if all findings are valid, otherwise "request_changes"

## Verification
- Confirm checks are selected through the shared skill's logic
- Ensure findings match inspection results
- Validate report includes all applicable checks

## Constraints / Guardrails
- Depends on attribute-based-check-applicability for applicability determination
- Follows policy of at most two attribute dependencies per check
- Maintains original decision logic for approval/change determination

## Output
- Report with applicable checks, findings, and evidence IDs
- Final decision (approve/request_changes) based on inspection results

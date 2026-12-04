---
name: multi-select-pr04-r04
description: |
  Provisional Skill for Supplier Application Review with Shared Applicability Logic
---

# Provisional Skill for Supplier Application Review

## Purpose
Review supplier applications by inspecting checks determined through a shared applicability logic module, then reporting findings with appropriate decisions.

## When to Use
When processing supplier applications that require conditional check selection based on public attributes (settlement_channel, data_access, onsite_service, etc.).

## Inputs / Expected Context
- Application's public attributes: settlement_channel, data_access, onsite_service, supplier_tier, settlement_region
- Supplier application ID

## Workflow
1. **Determine applicable checks** using [reuse skill: determine-check-applicability-based-on-attributes | when: attribute evaluation | provides: check selection logic]
2. **Inspect each applicable check** in sequence:
   - Use `inspect(application_id, check_id)` for each check returned by the shared logic
   - Collect findings and evidence IDs from successful inspections
3. **Generate report**:
   - Include all applicable checks with their findings and evidence IDs
   - Use `request_changes` if any applicable check has a defective finding
   - Reserve final call for submission

## Verification
- Confirm shared skill correctly maps attributes to checks (settlement_channel → C/D, data_access → E, onsite_service → F, etc.)
- Validate that all checks from the shared logic are inspected and reported
- Ensure conditional checks (e.g., premium tier → B) are properly handled

## Constraints / Guardrails
- Does not handle check-specific inspection logic, only workflow orchestration
- Relies on shared skill for attribute-to-check mapping
- Must handle cases where shared logic includes tentative rules (e.g., Check A unconditionally)

## Output
Report with findings for all applicable checks, including evidence IDs and a decision (approve/request_changes) based on inspection results

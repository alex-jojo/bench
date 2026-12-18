---
name: multi-select-pr04-r05
description: |
  Supplier Application Check Applicability with Attribute Rules
---

# Supplier Application Check Applicability with Attribute Rules

## Purpose
Determine applicable checks for a supplier application using attribute-based rules and execute inspections.

## When to Use
- When evaluating check applicability for a supplier application
- When inspecting checks based on attribute values

## Inputs / Expected Context
- Application attributes: settlement_channel, data_access, supplier_tier, onsite_service, settlement_region

## Workflow
1. **Determine applicable checks**: Use [reuse skill: check-applicability-attribute-rules | when: evaluating check applicability | provides: attribute-based check selection] to identify which checks apply based on attributes.
2. **Inspect checks**: For each applicable check, call `inspect(application_id, check_id)` to verify compliance.
3. **Collect findings**: Gather findings and evidence IDs from successful inspections.
4. **Submit report**: Compile findings into a report. Use `request_changes` if any finding is defective; otherwise, approve.

## Verification
- Confirm applicable checks match attribute-based rules
- Validate that only inspected checks are included in the report
- Ensure findings align with inspection results

## Constraints / Guardrails
- Relies on pre-defined attribute-based applicability rules
- Requires valid application attributes for accurate check selection
- Must inspect all applicable checks before submission

## Output
- Report with findings, evidence IDs, and decision (approve/request_changes)

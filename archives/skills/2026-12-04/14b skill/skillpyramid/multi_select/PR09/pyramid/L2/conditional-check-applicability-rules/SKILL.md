---
name: conditional-check-applicability-rules
description: |
  Determine supplier application check requirements using public attributes (settlement_region, settlement_channel, data_access, onsite_service, supplier_tier).
---

# Conditional Check Applicability Framework

## Purpose
Establish a standardized framework for determining which supplier application checks (A-F) are required based on combinations of public attributes.

## When to Use
When evaluating supplier applications and needing to determine which checks are conditionally required based on attribute values.

## Inputs / Expected Context
- Application attributes: `settlement_region`, `settlement_channel`, `data_access`, `onsite_service`, `supplier_tier`
- Access to `inspect()` tool for individual checks

## Workflow
1. **Attribute Evaluation**:
   - Map each check (A-F) to its attribute dependencies using observed patterns:
     - Check A: Always required (no attribute dependency)
     - Check B: Depends on `supplier_tier` and `data_access`
     - Check C: Triggers when `settlement_channel` is direct
     - Check D: Triggers when `settlement_channel` is platform
     - Check E: Triggers when `data_access` is personal or anonymous
     - Check F: Triggers when `onsite_service` is true

2. **Check Inspection**:
   - Use `inspect()` to validate applicability for each attribute-triggered check
   - Record findings and evidence IDs for all applicable checks

3. **Report Compilation**:
   - Include only checks with confirmed applicability (reward = 1)
   - Use `approve` if all findings are consistent
   - Use `request_changes` if any finding is defective

## Verification
- Confirm all checks with confirmed applicability are included in the report
- Validate that no checks are included without evidence of applicability
- Ensure decision aligns with findings (e.g., `request_changes` for defective findings)

## Constraints / Guardrails
- Attribute-based rules must be validated across multiple applications
- Unresolved check conditions require explicit testing
- Material validity does not override applicability (defective findings still require inclusion)

## Output
A structured report containing:
- Array of checks with `check_id`, `finding`, and `evidence_id` for applicable checks
- Decision of `approve` or `request_changes` based on findings
```

This abstract skill encapsulates the common pattern across all provisional skills: determining which supplier application checks are required based on specific combinations of public attributes. It establishes the overarching framework without replacing the lower-level skills that define specific check conditions. The skill emphasizes attribute-based evaluation, inspection workflow, and report submission while preserving constraints about validation requirements and material validity.

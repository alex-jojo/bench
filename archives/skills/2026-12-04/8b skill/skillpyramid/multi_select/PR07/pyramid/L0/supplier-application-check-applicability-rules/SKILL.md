---
name: supplier-application-check-applicability-rules
description: |
  Determine which checks are required for a supplier application based on attributes like tier, settlement channel, and data access.
---

# Supplier Application Check Applicability Rules

## Purpose
Identify applicable checks (A-F) for supplier applications using attribute-based conditions.

## When to Use
- When evaluating a supplier application's compliance requirements
- When determining which checks to perform based on application attributes

## Inputs / Expected Context
- Application ID
- Attributes: supplier_tier (standard/premium), settlement_channel (direct/platform), data_access (none/anonymous/personal), onsite_service (true/false), settlement_region (domestic/overseas)

## Workflow
1. **Identify Attributes**: Extract all relevant attributes from the application.
2. **Select Applicable Checks**:
   - **Check A (Entity Identity)**: Always required
   - **Check B (Account Ownership)**: Required if `supplier_tier == "premium"`
   - **Check C (Direct Settlement Documents)**: Required if `settlement_channel == "direct"`
   - **Check D (Platform Payment Authorization)**: Required if `settlement_channel == "platform"`
   - **Check E (Data Processing Terms)**: Required if `data_access != "none"`
   - **Check F (Onsite Staff Credentials)**: Required if `onsite_service == true`
3. **Inspect Checks**: Use `inspect(application_id, check_id)` for each applicable check.
4. **Submit Report**: Use `submit_report` with findings and evidence IDs. Decide `approve` if all findings are consistent, otherwise `request_changes`.

## Verification
- Confirm all applicable checks are inspected
- Validate findings against material evidence
- Ensure no defective findings are overlooked

## Constraints / Guardrails
- Each check depends on at most two attributes
- Always inspect mandatory checks (A, E)
- Handle defective findings by requesting changes
- Complete all applicable checks regardless of defects

## Output
- List of applicable checks with findings and evidence IDs
- Decision: `approve` or `request_changes`

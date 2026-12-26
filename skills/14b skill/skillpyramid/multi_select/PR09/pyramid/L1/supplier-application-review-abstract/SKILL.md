---
name: supplier-application-review-abstract
description: |
  Abstract Skill for Supplier Application Review with Attribute-Based Check Applicability
---

# Supplier Application Review Process with Attribute-Based Check Applicability

## Purpose
Define the overarching process for reviewing supplier applications by conditionally applying checks based on public attributes (supplier_tier, data_access, settlement_channel, onsite_service, settlement_region).

## When to Use
When reviewing supplier applications that require conditional checks based on predefined attributes, ensuring compliance through attribute-driven inspection workflows.

## Inputs / Expected Context
- Application ID
- Public attributes: settlement_region, settlement_channel, data_access, onsite_service, supplier_tier
- Reference material for check definitions and policy

## Workflow
1. **Identify Application Attributes**: Extract the five public attributes from the application.
2. **Map Attributes to Checks**: Use attribute values to determine which checks (A-F) are applicable based on predefined rules (e.g., data_access=personal → Check E).
3. **Conditional Inspection**: For each applicable check:
   - Call `inspect(application_id, check_id)`
   - Record findings and evidence IDs from successful inspections
4. **Compile Findings**: Aggregate all applicable checks with their findings and evidence IDs.
5. **Submit Report**: Use `submit_report` with:
   - All applicable checks (with findings and evidence IDs)
   - Decision: `approve` if all findings are consistent; `request_changes` if any finding is defective

## Verification
- Confirm that all checks with attribute-based applicability rules are correctly identified and inspected
- Ensure the report includes only applicable checks with valid evidence IDs
- Validate that the decision aligns with finding statuses (defective → request_changes, consistent → approve)

## Constraints / Guardrails
- Do not assume check applicability based on check names (e.g., "platform" in Check D does not automatically imply applicability)
- Only use attributes explicitly tied to checks in the evidence
- Limit inspections to 12 calls including submission

## Output
A structured report containing:
- All applicable checks with findings and evidence IDs
- A decision of "approve" or "request_changes" based on finding statuses

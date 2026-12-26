# Supplier Application Check Selector

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine which of the six standard supplier application checks (A-F) are required for a given application by evaluating public attributes and applying attribute-specific rules.

## Possible Strategies
Evaluate each check against the supplier's settlement_region, settlement_channel, data_access, onsite_service, and supplier_tier attributes using the organization's fixed policy. Each check may apply based on up to two attributes.

## Retrieved Lessons
- **conditional-check-application-based-on-public-attributes**: Provides the foundation for attribute-based check selection.
- **conditional-check-applicability-rules**: Offers guidance on evaluating check requirements using public attributes.
- **multi-select-pr09-r06**: Confirms Check D is required for platform settlement channels and Check F for onsite_service = true.
- **multi-select-pr09-r07**: Validates Check E is not required when data_access = none.

## Execution Checklist
1. **Map checks to attributes**:
   - **Check A**: Always required (no attribute dependency).
   - **Check D**: Required when `settlement_channel` is platform.
   - **Check F**: Required when `onsite_service` is true.
   - **Check B, C, E**: Not required based on current attributes (supplier_tier = standard, data_access = none, settlement_channel = platform).

2. **Inspect applicable checks**:
   - Use `inspect(application_id, "A")`, `inspect(application_id, "D")`, and `inspect(application_id, "F")`.

3. **Compile findings**:
   - Include findings and evidence IDs for checks A, D, and F.
   - Use `submit_report` with decision `approve` if all findings are consistent; otherwise, use `request_changes`.

## Cautions
- Must strictly follow the 12-call budget limit.
- Avoid duplicate checks.
- Ensure all applicable checks are inspected even if defects are found.
- Single-example rules (e.g., Check A's applicability) require validation across multiple applications.

Current observations and environment feedback always override this skill.
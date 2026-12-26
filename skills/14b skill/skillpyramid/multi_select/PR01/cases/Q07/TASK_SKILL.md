# Supplier Application Review Checks

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Evaluate supplier application checks (A-F) based on public attributes (settlement_region, settlement_channel, data_access, onsite_service, supplier_tier) using a fixed review policy.

## Possible Strategies
1. **Attribute Mapping**: Map each check to its conditional requirements using observed patterns from historical trajectories.
2. **Selective Inspection**: Only inspect checks whose conditions are met by the application's attributes.
3. **Evidence Collection**: Record findings and evidence IDs from each inspection.
4. **Decision Logic**: Use `request_changes` if any applicable check has a defective finding; otherwise, use `approve`.

## Retrieved Lessons
- **supplier-review-check-applicability-policy**: Each check may depend on up to two attributes. For example, `settlement_channel=direct` triggers Check C, and `onsite_service=true` triggers Check F.
- **multi-select-pr01-r17**: `settlement_region=domestic` triggers Check A, and `onsite_service=true` triggers Check F.
- **multi-select-pr01-r02**: `settlement_channel=direct` triggers Check C, and `onsite_service=true` triggers Check F.

## Execution Checklist
1. **Identify Applicable Checks**:
   - Use the current application profile (`settlement_region=domestic`, `settlement_channel=direct`, `data_access=none`, `onsite_service=true`, `supplier_tier=standard`) to determine which checks apply.
   - Based on historical patterns:
     - **Check A**: Applicable if `settlement_region=domestic`.
     - **Check C**: Applicable if `settlement_channel=direct`.
     - **Check F**: Applicable if `onsite_service=true`.

2. **Inspect Applicable Checks**:
   - Use the `inspect(application_id, check_id)` function for each applicable check (A, C, F).
   - Record the `finding` and `evidence_id` from each inspection.

3. **Compile Report**:
   - Construct a report object with:
     - `checks`: Array of objects with `check_id`, `finding`, and `evidence_id`.
     - `decision`: Use `approve` if all applicable checks are consistent; use `request_changes` if any finding is defective.

4. **Submit Report**:
   - Use the `submit_report(application_id, report)` function to finalize the review.

## Cautions
- **Attribute Dependency**: Do not assume checks are required based on check names alone. For example, Check A is not required if `settlement_region ≠ domestic`.
- **Fixed Policy**: Strictly follow the fixed review policy's attribute-based conditions. For example, Check B is not required for `supplier_tier=standard`.
- **Evidence Handling**: Use only the exact `check_id` and `finding` values returned by the `inspect` function in the report.

Current observations and environment feedback always override this skill.
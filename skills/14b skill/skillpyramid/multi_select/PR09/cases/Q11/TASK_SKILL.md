# Supplier Application Check Conditional Evaluation

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine which of the six standard supplier application checks (A-F) are required for a given application by evaluating public attributes and applying attribute-specific rules.

## Possible Strategies
Use public attributes to determine check requirements:
1. **Check A (Entity identity)**: Always required (no attribute dependency).
2. **Check C (Direct settlement documents)**: Required when `settlement_channel` is direct.
3. **Check E (Data processing terms)**: Required when `data_access` is personal or anonymous.
4. **Check B, D, F**: Evaluate based on other attributes (see below).

## Retrieved Lessons
- **conditional-check-application-based-on-public-attributes**: Determine which checks are conditionally required based on public attributes.
- **conditional-check-applicability-rules**: Use public attributes to determine check requirements.
- **multi-select-pr09-r06**: Check C is required for direct settlement channel, Check E for anonymous data access.
- **multi-select-pr09-r07**: Check E is inapplicable when data_access is none, but applicable for anonymous.

## Execution Checklist
1. **Identify applicable checks**:
   - **Check A**: Always required.
   - **Check C**: Required when `settlement_channel` is direct (current value: direct).
   - **Check E**: Required when `data_access` is anonymous (current value: anonymous).
   - **Check B**: Not required (supplier_tier is standard, data_access is anonymous).
   - **Check D**: Not required (settlement_channel is direct, not platform).
   - **Check F**: Not required (onsite_service is false).

2. **Inspect applicable checks**:
   - Call `inspect("P1", "A")` to verify entity identity.
   - Call `inspect("P1", "C")` to validate direct settlement documents.
   - Call `inspect("P1", "E")` to confirm data processing terms.

3. **Compile findings**:
   - Use returned `finding` and `evidence_id` from each inspection.
   - If any finding is defective (e.g., "subject_identity_mismatch", "data_terms_missing"), include in report.

4. **Submit report**:
   - Include only checks A, C, and E with their findings and evidence IDs.
   - Use `approve` if all findings are consistent; use `request_changes` if any finding is defective.

## Cautions
- Ensure checks are evaluated based on current application attributes.
- Do not assume checks are always required; validate based on attribute rules.
- Verify that each check's conditions match the application's attributes (e.g., Check E applies for anonymous data access).
- Material validity (e.g., defective findings) does not override applicability; include checks even if findings are defective.

Current observations and environment feedback always override this skill.
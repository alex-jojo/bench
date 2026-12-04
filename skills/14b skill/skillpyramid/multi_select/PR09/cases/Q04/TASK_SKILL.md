# Supplier Application Review Check Strategy

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine which of the six checks (A-F) are conditionally required using the five public attributes, inspect applicable checks, and compile a structured report with an appropriate decision.

## Possible Strategies
1. **Attribute Mapping**: Use the following rules to determine check applicability:
   - **Check A**: Always required (no attribute dependency)
   - **Check B**: Required if `data_access` is personal (current value: personal)
   - **Check C**: Required if `settlement_channel` is direct (current value: direct)
   - **Check D**: Required if `settlement_channel` is platform (current value: direct → skip)
   - **Check E**: Required if `data_access` is personal or anonymous (current value: personal)
   - **Check F**: Required if `onsite_service` is true (current value: false → skip)

2. **Inspection Workflow**:
   - Use `inspect()` for applicable checks (A, B, C, E)
   - Collect findings and evidence IDs for each check
   - Reserve final call for `submit_report()`

3. **Decision Logic**:
   - Use `approve` if all findings are consistent
   - Use `request_changes` if any finding is defective

## Retrieved Lessons
- **conditional-check-application-based-on-public-attributes**: Confirmed that Check A is always required, and Check B applies when `data_access` is personal.
- **conditional-check-applicability-rules**: Validated that Check C applies to direct settlement channels and Check E applies to personal data access.
- **multi-select-pr09-r06**: Observed that Check B is required for personal data access, even with standard supplier tiers.
- **multi-select-pr09-r07**: Confirmed Check E is inapplicable when `data_access` is none, but applicable for personal access.
- **multi-select-pr09-r04**: Noted that Check A may have unresolved dependencies but is required in current context.

## Execution Checklist
1. **Inspect Check A**: Use `inspect("P1", "A")` to verify entity identity (always required).
2. **Inspect Check B**: Use `inspect("P1", "B")` for account ownership (required due to personal data access).
3. **Inspect Check C**: Use `inspect("P1", "C")` for direct settlement documents (required due to direct channel).
4. **Inspect Check E**: Use `inspect("P1", "E")` for data processing terms (required due to personal access).
5. **Compile Report**: 
   - Include findings and evidence IDs from A, B, C, E
   - Use `submit_report("P1", {checks: [...], decision: "approve" or "request_changes"})`
6. **Budget Management**: Reserve final call for submission to ensure all checks are included.

## Cautions
- **Attribute Dependency Conflicts**: Some checks (e.g., B) have unresolved dependencies, but current rules prioritize `data_access` for B.
- **Material Validity vs. Applicability**: Defective findings (e.g., `subject_identity_mismatch`) still require inclusion in the report.
- **Single-Trajectory Limitations**: Rules are based on provisional data; validate with new applications if patterns change.
- **Call Budget**: Strictly limit to 12 calls, reserving final call for `submit_report()`.

Current observations and environment feedback always override this skill.
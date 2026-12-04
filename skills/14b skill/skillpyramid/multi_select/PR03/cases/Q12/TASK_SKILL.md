# Supplier Application Review Policy

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Review supplier applications using attribute-driven conditional checks and submit a decision based on findings.

## Possible Strategies
1. Identify applicable checks based on the supplier's profile attributes.
2. Use the inspect tool to evaluate each applicable check.
3. Compile findings and submit a report with a decision.

## Retrieved Lessons
- **supplier-review-policy-framework**: Each check is a Boolean function of up to two attributes (e.g., settlement_channel for platform authorization).
- **multi-select-pr03-r13**: Check applicability based on attributes like settlement_channel (platform), onsite_service (true), data_access (none), etc.
- **multi-select-pr03-r03**: Platform payment authorization checks are required when settlement_channel is platform.
- **multi-select-pr03-r06**: Onsite staff credentials checks are required when onsite_service is true.
- **multi-select-pr03-r09**: Data processing terms checks are not required when data_access is none.

## Execution Checklist
1. Identify applicable checks based on the supplier's profile:
   - **Check B (Account ownership)** is required if `settlement_channel` is **platform**.
   - **Check D (Platform payment authorization)** is required if `settlement_channel` is **platform**.
   - **Check F (Onsite staff credentials)** is required if `onsite_service` is **true**.
   - **Check E (Data processing terms)** is **not required** if `data_access` is **none**.
   - **Check C (Direct settlement documents)** is **not required** if `settlement_channel` is **platform**.
   - **Check A (Entity identity)** is **not required** for `supplier_tier` **standard** based on observed patterns.

2. Use the `inspect` function for each applicable check:
   - Call `inspect("P1", "B")` for Check B.
   - Call `inspect("P1", "D")` for Check D.
   - Call `inspect("P1", "F")` for Check F.

3. Collect findings and evidence IDs from each inspection.

4. Submit a report using `submit_report` with all applicable checks and a decision based on findings:
   - Include checks B, D, F with their findings and evidence IDs.
   - Use `approve` if all findings are consistent; use `request_changes` if any finding is defective.

## Cautions
- Ensure checks are evaluated in the correct order to avoid redundant calls.
- Avoid duplicate inspections to conserve the tool call budget.
- Reserve one call for submission to ensure the report is submitted within the budget limit.
- If any applicable finding is defective, use `request_changes` in the report.

Current observations and environment feedback always override this skill.
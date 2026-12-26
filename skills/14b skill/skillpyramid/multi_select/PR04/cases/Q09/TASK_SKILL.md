# Supplier Application Review Checker

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Supplier application review and report submission based on predefined checks and attributes.

## Possible Strategies
1. Identify applicable checks using the supplier's profile attributes.
2. Execute inspections for each applicable check.
3. Compile findings and submit a report with approval or request for changes.

## Retrieved Lessons
- **multi-select-pr04-r20**: Check A is always required, Check B applies to premium tier, Check C requires direct + overseas, Check D for platform channel, Check E for non-none data access, Check F for onsite_service true.
- **multi-select-pr04-r02**: Check C applies for direct + overseas, Check E for non-none data access, Check F for onsite_service true.
- **multi-select-pr04-r17**: Check C for direct channel, Check F for onsite_service true, Check E for non-none data access.

## Execution Checklist
1. **Identify applicable checks**:
   - **Check D (Platform payment authorization)**: Applicable when `settlement_channel == "platform"`.
   - **Check E (Data processing terms)**: Applicable when `data_access != "none"` (i.e., "anonymous" or "personal").
   - **Check A (Entity identity)**: Always required (tentative; requires more data).
   - **Check B (Account ownership)**: Unresolved; may depend on `supplier_tier` (untested for "standard").
   - **Check C (Direct settlement documents)**: Not applicable (`settlement_channel == "platform"`).
   - **Check F (Onsite staff credentials)**: Not applicable (`onsite_service == false`).

2. **Inspect applicable checks**:
   - Use `inspect(application_id, "D")` for Check D.
   - Use `inspect(application_id, "E")` for Check E.
   - Use `inspect(application_id, "A")` for Check A (tentative).
   - Use `inspect(application_id, "B")` for Check B (tentative).

3. **Compile findings**:
   - Record `finding` and `evidence_id` for each inspection.

4. **Submit report**:
   - Use `submit_report(application_id, report)` with:
     - `checks`: Array of applicable checks with findings and evidence IDs.
     - `decision`: "approve" if all findings are consistent; "request_changes" if any finding is defective.

## Cautions
- **Check A and B**: No clear attribute dependencies; apply with caution and note unresolved conditions.
- **Check D and E**: Confirmed applicable based on current profile attributes.
- **Check C and F**: Not applicable due to profile attributes.
- **Unresolved conditions**: Some checks (A, B) require further data to confirm applicability.

Current observations and environment feedback always override this skill.
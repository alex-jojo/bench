# Supplier Application Review Policy

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Review supplier applications using predefined checks aligned with organizational policy, and submit a report with findings.

## Possible Strategies
1. Identify applicable checks based on the supplier's profile attributes (settlement_region, settlement_channel, data_access, onsite_service, supplier_tier).
2. Use the inspect tool to evaluate each applicable check.
3. Compile findings and evidence IDs from inspections.
4. Submit a report with approval or request_changes based on findings.

## Retrieved Lessons
- multi-select-pr10-r02: Check applicability depends on attributes like settlement_channel (e.g., check D applies for platform payments) and data_access (e.g., check E may not apply for data_access: none).
- multi-select-pr10-r16: Ensure strict alignment with the organization's fixed review policy, which defines check dependencies on attributes.
- multi-select-pr10-r08: Submit reports only after inspecting all applicable checks, using evidence from this episode.

## Execution Checklist
1. **Identify applicable checks**:
   - Check D (Platform payment authorization) applies if settlement_channel is platform.
   - Check B (Account ownership) applies if data_access is none and supplier_tier is standard.
   - Check E (Data processing terms) does not apply if data_access is none.
   - Check F (Onsite staff credentials) does not apply if onsite_service is false.
   - Check C (Direct settlement documents) does not apply if settlement_channel is platform.
   - Check A (Entity identity) applicability is unresolved but may be required based on prior observations.

2. **Inspect checks**:
   - Use `inspect(application_id, check_id)` for each applicable check (D and B in this case).

3. **Compile findings**:
   - Record findings and evidence IDs from each inspection.

4. **Determine decision**:
   - Use `request_changes` if any applicable finding is defective; otherwise, use `approve`.

5. **Submit report**:
   - Use `submit_report(application_id, report)` with all applicable checks and the decision.

## Cautions
- Never assume check applicability based on check names; strictly follow attribute dependencies.
- Complete all applicable checks even if defects are found.
- Ensure the report includes only applicable checks with their findings and evidence IDs.
- Use the current application ID and avoid duplicate or extra report entries.

Current observations and environment feedback always override this skill.
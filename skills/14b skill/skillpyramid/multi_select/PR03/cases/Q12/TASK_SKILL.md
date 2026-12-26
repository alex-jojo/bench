# Supplier Application Review Checker

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Review supplier applications by evaluating checks against profile attributes and submitting reports with findings.

## Possible Strategies
1. Map each check (A-F) to the profile attributes using the organization's fixed policy
2. Execute inspections for applicable checks using the inspect function
3. Compile findings and evidence IDs from inspections
4. Submit a report with all applicable checks and a decision based on findings

## Retrieved Lessons
- Check applicability depends on specific attribute combinations (e.g., platform settlement channel triggers check D)
- Onsite service (true) requires verification of staff credentials (check F)
- Data access level (none) may determine if data processing terms (check E) are required
- Check D applies when settlement_channel is platform
- Check F applies when onsite_service is true
- Check E may apply based on data_access attribute
- Checks A and B may not apply based on current profile attributes

## Execution Checklist
1. Identify applicable checks based on profile attributes:
   - Check D (Platform payment authorization) applies when settlement_channel is platform
   - Check F (Onsite staff credentials) applies when onsite_service is true
   - Check E (Data processing terms) does not apply when data_access is none
   - Check C (Direct settlement documents) does not apply when settlement_channel is platform
   - Check A (Entity identity) and Check B (Account ownership) applicability is unresolved but may be required based on prior examples

2. For each applicable check:
   - Call inspect(application_id, check_id) to get findings and evidence
   - Record the check_id, finding, and evidence_id from the inspection

3. After all inspections:
   - If any finding is defective (e.g., platform_authorization_invalid, onsite_qualification_invalid), set decision to request_changes
   - If all findings are consistent, set decision to approve

4. Submit the report using submit_report with:
   - application_id from the current application
   - checks array containing all applicable checks with their findings and evidence_ids
   - decision based on inspection results

## Cautions
- Never assume check applicability based on check names; strictly follow attribute-based conditions
- Complete all applicable checks even if defects are found
- Use exactly 12 tool calls including submission (inspect calls + submit_report)
- Ensure each check in the report is included exactly once with correct evidence_id

Current observations and environment feedback always override this skill.
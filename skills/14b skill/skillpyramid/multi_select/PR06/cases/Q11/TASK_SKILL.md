# Supplier Application Review Checker

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Review supplier applications by evaluating checks (A-F) against profile attributes and submitting a report with findings.

## Possible Strategies
1. Use profile attributes (data_access, settlement_channel, etc.) to determine applicable checks.
2. Execute inspect calls for each applicable check.
3. Aggregate findings and evidence from inspections.
4. Submit report with approve or request_changes decision based on findings.

## Retrieved Lessons
- Check C (Direct settlement documents) applies when settlement_channel is direct.
- Check E (Data processing terms) applies when data_access is not none.
- All checks are evaluated independently based on profile attributes.

## Execution Checklist
1. Identify applicable checks based on profile attributes:
   - Check A: Always applicable (entity identity verification).
   - Check B: Not applicable (data_access is anonymous, onsite_service is false).
   - Check C: Applicable (settlement_channel is direct).
   - Check D: Not applicable (settlement_channel is direct, not platform).
   - Check E: Applicable (data_access is anonymous, not none).
   - Check F: Not applicable (onsite_service is false).

2. For each applicable check:
   - Call inspect(application_id, check_id) to get finding and evidence_id.
   - Record findings and evidence_ids.

3. Submit report:
   - Include all applicable checks with their findings and evidence_ids.
   - Decision is "approve" if all findings are consistent; otherwise, "request_changes".

## Cautions
- Do not include checks that are not applicable based on profile attributes.
- Ensure each check is included exactly once in the report.
- Use remaining calls efficiently to avoid budget exhaustion.
- If any finding is defective, include it in the report and request changes.

Current observations and environment feedback always override this skill.
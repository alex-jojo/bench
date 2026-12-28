# Supplier Review Check Applicability

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Identify which supplier review checks (A–F) apply based on public attributes and generate a report with findings and decision.

## Possible Strategies
1. Map each check to relevant attributes using predefined rules.
2. Evaluate attribute combinations against check conditions.
3. Identify applicable checks and inspect them.
4. Aggregate findings and submit a report.

## Retrieved Lessons
- Always apply checks A and B regardless of attributes.
- Check C applies when settlement_channel is direct; D applies when it's platform (mutually exclusive).
- Check E applies when data_access is not "none".
- Check F applies only when onsite_service is "true".

## Execution Checklist
1. **Check A (Entity Identity)**: Always apply. Compare applicant's name with credential (evidence: M1).
2. **Check B (Account Ownership)**: Always apply. Compare account owner's entity ID with applicant's (evidence: M2).
3. **Check C (Direct Settlement Documents)**: Apply because settlement_channel is direct (evidence: M3).
4. **Check E (Data Processing Terms)**: Apply because data_access is personal (evidence: M5).

## Cautions
- Attribute values must be explicitly provided in the application profile.
- Check conditions are independent of material quality or order.
- If any check's finding is inconsistent, use `request_changes`; otherwise, `approve`.

Current observations and environment feedback always override this skill.
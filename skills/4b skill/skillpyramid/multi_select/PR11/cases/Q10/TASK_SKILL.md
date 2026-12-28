# Supplier Application Review Skill

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Review supplier applications by inspecting applicable checks based on attribute mappings and submitting findings. Determine if the application is consistent or requires changes.

## Possible Strategies
1. Map supplier attributes to applicable checks using fixed rules.
2. Inspect each applicable check in sequence.
3. Compile findings and evidence from inspections.
4. Submit a report with findings and decision.

## Retrieved Lessons
- Check A (Entity identity) is always required.
- Check B (Account ownership) is required when supplier tier is standard.
- Check C (Direct settlement documents) is required when settlement channel is direct.
- Check E (Data processing terms) is required when data access is personal.
- Check F (Onsite staff credentials) is required when onsite service is true.

## Execution Checklist
1. **Check A**: Inspect entity identity by comparing applicant's name with credential.  
2. **Check B**: Inspect account ownership by comparing entity ID.  
3. **Check C**: Inspect direct settlement documents for validity.  
4. **Check E**: Inspect data processing terms for purpose limitations, access controls, and deletion terms.  
5. **Check F**: Inspect onsite staff credentials for employer and validity.  

**Note**: Skip Check D (Platform payment authorization) as settlement channel is direct, not platform.

## Cautions
- Ensure all applicable checks are inspected even if defects are found.
- Use the `inspect` tool with the correct `check_id` and `application_id`.
- Submit the report only after all applicable checks are completed.
- If any check returns a defective finding, the decision is `request_changes`; otherwise, `approve`.

Current observations and environment feedback always override this skill.
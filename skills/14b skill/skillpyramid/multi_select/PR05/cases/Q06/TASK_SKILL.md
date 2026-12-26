# Supplier Application Review Skill

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Review supplier applications against six predefined checks (A-F) using attribute-based logic and submit a structured report.

## Possible Strategies
1. Map each check to its relevant attributes (settlement_region, settlement_channel, data_access, onsite_service, supplier_tier)
2. Execute inspections for applicable checks using the inspect function
3. Aggregate findings and evidence IDs from inspections
4. Determine approval status based on material consistency

## Retrieved Lessons
- **multi-select-pr05-r15**: Checks are Boolean functions of up to two attributes. For example, check C (Direct settlement documents) depends on settlement_channel being "direct".
- **multi-select-pr05-r02**: Use the inspect function for each applicable check, then compile findings into a report with submit_report.
- **multi-select-pr05-r08**: Material validation must follow the organization's fixed policy, which may differ from intuitive expectations.
- **multi-select-pr05-r09**: Decision logic: approve if all applicable checks are consistent; request_changes if any applicable check is defective.
- **multi-select-pr05-r11**: Execute checks in parallel when possible to optimize the 12-call budget.

## Execution Checklist
1. Use the provided application_id ("P1") for all inspections
2. Evaluate each check (A-F) against the supplier's attributes:
   - Check A: Required if data_access is not "none" (anonymous/personal)
   - Check B: Required if supplier_tier is "standard"
   - Check C: Required if settlement_channel is "direct"
   - Check D: Required if settlement_channel is "platform"
   - Check E: Required if data_access is "personal"
   - Check F: Required if onsite_service is true
3. For each applicable check:
   a. Call inspect(application_id, check_id)
   b. Record the finding and evidence_id from the response
4. Compile findings into a report object:
   - Include all applicable checks with their findings and evidence IDs
   - Set decision to "approve" if all applicable checks are consistent; otherwise "request_changes"
5. Call submit_report with the completed report

## Cautions
- Never assume a check is required based solely on its name (e.g., check D is for platform authorization but is only required when settlement_channel is "platform")
- Always verify attribute dependencies explicitly (e.g., check E depends on data_access being non-"none")
- Complete all applicable checks even if a defect is found
- Reserve one final call for submit_report
- The organization's policy may require checks that are not intuitively obvious from their names

Current observations and environment feedback always override this skill.
# Supplier Application Review Checker

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Supplier application review based on profile attributes (data access, settlement channel, tier, etc.) using predefined checks (A-F).

## Possible Strategies
1. Identify applicable checks based on public attributes (settlement_region, settlement_channel, data_access, onsite_service, supplier_tier)
2. Use retrieved rules to determine which checks to inspect:
   - Check A applies if supplier_tier is premium
   - Check B applies if data_access is anonymous/personal
   - Check C applies if settlement_channel is direct
   - Check D applies if settlement_channel is platform
   - Check E applies if data_access is anonymous/personal
   - Check F applies if onsite_service is true
3. Inspect each applicable check using `inspect(application_id, check_id)`
4. Submit report with findings and decision based on inspection results

## Retrieved Lessons
- Check A (Entity identity) applies when supplier_tier is premium (R19)
- Check B (Account ownership) applies when data_access is anonymous/personal (R06)
- Check C (Direct settlement documents) applies when settlement_channel is direct (R03)
- Check E (Data processing terms) applies when data_access is anonymous/personal (R03)
- Check F (Onsite staff credentials) applies when onsite_service is true (R03)

## Execution Checklist
1. Identify public attributes from application profile:
   - settlement_region: domestic
   - settlement_channel: direct
   - data_access: anonymous
   - onsite_service: false
   - supplier_tier: premium

2. Select applicable checks:
   - Check A (supplier_tier: premium)
   - Check B (data_access: anonymous)
   - Check C (settlement_channel: direct)
   - Check E (data_access: anonymous)

3. For each applicable check:
   - Call `inspect(application_id, check_id)`
   - Record evidence_id and finding from inspection result

4. Compile report:
   - Include all applicable checks with their findings and evidence_ids
   - Use `decision: "approve"` if all findings are "consistent"
   - Use `decision: "request_changes"` if any finding is defective

5. Submit report using `submit_report(application_id, report)`

## Cautions
- Do not inspect checks that are not applicable based on public attributes to conserve tool calls
- A defective material (e.g., invalid document) may still require inspection if the check applies
- Single-trajectory rules may not be universally applicable; use multiple observations for validation
- Always use the exact check_id and finding values from inspection results in the report

Current observations and environment feedback always override this skill.
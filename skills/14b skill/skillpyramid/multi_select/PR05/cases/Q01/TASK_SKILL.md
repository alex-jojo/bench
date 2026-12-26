# Supplier Application Review Checker

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Supplier application review based on public attributes and inspection checks

## Possible Strategies
1. Identify applicable checks using public attributes
2. Inspect each applicable check using the inspect tool
3. Compile findings and evidence IDs from inspections
4. Submit report with decision (approve/request_changes) via submit_report

## Retrieved Lessons
- Check A (Entity identity) applies when data_access is anonymous or personal (from r15)
- Check D (Platform payment authorization) applies when settlement_channel is platform (from r09)
- Check F (Onsite staff credentials) applies when onsite_service is true (from r09)
- Check B (Account ownership) depends on data_access = personal (from r11)
- Check C (Direct settlement documents) applies only when settlement_channel is direct (from r02)
- Check E (Data processing terms) applies when data_access is personal (from r11)

## Execution Checklist
1. Identify public attributes: settlement_region, settlement_channel, data_access, onsite_service, supplier_tier
2. Select applicable checks:
   - Check A if data_access is anonymous or personal
   - Check D if settlement_channel is platform
   - Check F if onsite_service is true
   - Check B if data_access is personal
   - Check E if data_access is personal
   - Check C if settlement_channel is direct
3. For each applicable check:
   - Call inspect(application_id, check_id)
   - Record finding and evidence_id
4. Submit report:
   - Include all applicable checks with findings and evidence IDs
   - Use request_changes if any finding is defective
   - Use approve if all findings are consistent

## Cautions
- Do not assume check applicability based on check name alone
- Ensure all applicable checks are inspected even if material defects are found
- Respect the 12-call budget limit
- Check A's applicability for anonymous data_access is provisional and requires validation
- Check B and E are only required for personal data_access, not anonymous
- Platform payment authorization (Check D) is specifically required for platform settlement channels

Current observations and environment feedback always override this skill.
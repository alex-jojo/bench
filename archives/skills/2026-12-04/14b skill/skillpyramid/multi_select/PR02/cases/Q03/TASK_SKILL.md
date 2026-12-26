# Supplier Application Review Policy

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine which supplier application checks (A-F) are required based on public attributes (settlement_region, settlement_channel, data_access, onsite_service, supplier_tier) and submit findings with evidence.

## Possible Strategies
1. Identify public attributes from the application profile
2. Map checks to attributes using predefined rules (e.g., Check A applies when supplier_tier is premium)
3. Inspect applicable checks using inspect(application_id, check_id)
4. Submit report with findings and decision based on inspection results

## Retrieved Lessons
- Check A (Entity identity) applies when supplier_tier is premium
- Check D (Platform payment authorization) applies when settlement_channel is platform
- Check F (Onsite staff credentials) applies when onsite_service is true
- Check E (Data processing terms) applies when data_access is personal
- Check B (Account ownership) may require settlement_channel: platform and data_access: anonymous (not applicable in this case)
- Check C (Direct settlement documents) applies when settlement_channel is direct (not applicable in this case)

## Execution Checklist
1. Identify current application attributes:
   - settlement_region: domestic
   - settlement_channel: platform
   - data_access: personal
   - onsite_service: true
   - supplier_tier: premium

2. Determine applicable checks:
   - Check A (supplier_tier: premium)
   - Check D (settlement_channel: platform)
   - Check E (data_access: personal)
   - Check F (onsite_service: true)

3. Execute inspect calls for each applicable check:
   - inspect("P1", "A")
   - inspect("P1", "D")
   - inspect("P1", "E")
   - inspect("P1", "F")

4. Compile findings and evidence IDs from inspections

5. Submit report:
   - Include all applicable checks with findings and evidence IDs
   - Decision: approve if all findings are consistent, request_changes if any finding is defective

## Cautions
- Ensure checks are evaluated based on attributes, not material content
- Verify that all applicable checks are included in the report
- Do not assume checks apply if attributes do not meet conditions
- Reserve one call for submit_report to avoid budget exhaustion

Current observations and environment feedback always override this skill.
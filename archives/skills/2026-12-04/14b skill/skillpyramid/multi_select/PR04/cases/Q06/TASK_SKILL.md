# Supplier Application Review Checks

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Attribute-based check determination for supplier application reviews

## Possible Strategies
1. Map checks to attributes using observed rules from historical trajectories
2. Evaluate current application attributes (settlement_region, settlement_channel, data_access, onsite_service, supplier_tier)
3. Execute inspections for applicable checks
4. Submit report with findings and decision

## Retrieved Lessons
- Check C (Direct settlement documents) is only required when settlement_channel is "direct" (confirmed in multi-select-pr04-r20)
- Check D (Platform payment authorization) is required when settlement_channel is "platform" (confirmed in multi-select-pr04-r20)
- Check E (Data processing terms) is required when data_access is "anonymous" or "personal" (confirmed in multi-select-pr04-r20)
- Check F (Onsite staff credentials) is only required when onsite_service is "true" (confirmed in multi-select-pr04-r20)
- Check A and B applicability remains unresolved for "data_access: none" (as per multi-select-pr04-r10 and multi-select-pr04-r19)

## Execution Checklist
1. Identify current application attributes:
   - settlement_region: domestic
   - settlement_channel: platform
   - data_access: none
   - onsite_service: false
   - supplier_tier: standard

2. Determine applicable checks:
   - Check D (Platform payment authorization) is required (settlement_channel = platform)
   - All other checks (A, B, C, E, F) are not applicable based on current attributes

3. Execute inspections:
   - Call `inspect("P1", "D")` to verify platform payment authorization

4. Submit report:
   - Include only applicable check D with its finding and evidence_id
   - Use `submit_report("P1", { "checks": [...], "decision": "approve" })` if finding is consistent
   - Use `submit_report("P1", { "checks": [...], "decision": "request_changes" })` if finding is defective

## Cautions
- Ensure correct mapping of checks to attributes (e.g., Check D only applies to platform settlements)
- Avoid assuming checks are always required when they are attribute-dependent
- Validate that all applicable checks are included in the report
- Do not inspect checks that are not applicable based on attribute rules

Current observations and environment feedback always override this skill.
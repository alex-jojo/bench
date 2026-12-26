# Supplier Application Review Checker

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Supplier application review based on profile attributes (settlement_region, settlement_channel, data_access, onsite_service, supplier_tier) using a fixed policy of attribute-based check applicability.

## Possible Strategies
1. Map each check (A-F) to profile attributes using evidence from historical trajectories
2. Execute inspect calls for applicable checks based on attribute conditions
3. Submit report with findings and decision based on inspection results

## Retrieved Lessons
- Check C (Direct settlement documents) applies when settlement_channel == "direct" (multi-select-pr06-r04, r01, r05, r06)
- Check E (Data processing terms) applies when data_access == "personal" (multi-select-pr06-r04, r06)
- Check B (Account ownership) may apply when data_access == "personal" AND onsite_service == false (multi-select-pr06-r06)
- Check F (Onsite staff credentials) applies when onsite_service == true (multi-select-pr06-r01, r05)
- Check D (Platform payment authorization) applies when settlement_channel == "platform" (multi-select-pr06-r16)

## Execution Checklist
1. Identify applicable checks based on profile attributes:
   - Check B: If data_access == "personal" AND onsite_service == false
   - Check C: If settlement_channel == "direct"
   - Check E: If data_access == "personal"
   - Check F: If onsite_service == true
   - Check A/D: No clear attribute-based conditions from available evidence

2. For each applicable check:
   - Call `inspect(application_id, check_id)`
   - Record finding and evidence_id from successful inspection

3. Submit report:
   - Include all applicable checks with their findings and evidence_ids
   - Set decision to "request_changes" if any finding is defective
   - Set decision to "approve" if all applicable checks are consistent

## Cautions
- Do not assume check applicability based solely on check name
- Verify each check's conditions against the supplier's profile attributes
- Ensure all applicable checks are inspected before submission
- Check A and D have no confirmed attribute-based rules from available evidence

Current observations and environment feedback always override this skill.
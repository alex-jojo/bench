# Supplier Application Review Checks

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Supplier application review policy enforcement based on settlement, data access, and service attributes

## Possible Strategies
1. Identify applicable checks based on settlement_region, settlement_channel, data_access, onsite_service, and supplier_tier
2. Use inspect tool for each applicable check
3. Collect findings and evidence
4. Submit report with decision based on findings

## Retrieved Lessons
- multi-select-pr06-r06: Check applicability depends on settlement_region (domestic/overseas), settlement_channel (direct/platform), data_access (personal/anonymous/none), onsite_service (true/false), and supplier_tier (standard/premium)
- multi-select-pr06-r16: Domestic settlement_region requires direct settlement document verification (check C)
- multi-select-pr06-r04: Personal data_access requires data processing terms verification (check E)

## Execution Checklist
1. Use current application_id from observation
2. For each applicable check:
   a. Call inspect(application_id, check_id)
   b. Record finding and evidence_id from response
3. After all inspections:
   a. If any finding is defective (e.g., "direct_settlement_material_invalid", "data_terms_missing", "onsite_qualification_invalid"), set decision to "request_changes"
   b. Else set decision to "approve"
4. Call submit_report with all applicable checks and decision

## Cautions
- Must complete all applicable checks even if defects are found
- Must use exact check IDs (A-F) and valid finding codes
- Must reserve one call for final submission
- Must use current application_id from observation

Current observations and environment feedback always override this skill.
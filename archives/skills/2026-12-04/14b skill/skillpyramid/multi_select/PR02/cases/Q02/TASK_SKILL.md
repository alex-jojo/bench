# Supplier Application Review Checker

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine which of the six supplier application checks (A-F) apply based on the supplier's public attributes and submit a review report with findings.

## Possible Strategies
1. Map each check to its applicable attribute conditions using retrieved skills
2. Evaluate the current application profile (data_access: anonymous, settlement_channel: direct, settlement_region: domestic, supplier_tier: premium, onsite_service: false)
3. Execute inspect calls for applicable checks
4. Compile findings and evidence IDs
5. Submit report with decision based on findings

## Retrieved Lessons
- From supplier-review-check-applicability: Checks are determined by Boolean functions of up to two attributes
- From multi-select-pr02-r04: Anonymous data access and direct settlement channel indicate specific check requirements
- From multi-select-pr02-r06: Premium tier and direct settlement channel influence check applicability

## Execution Checklist
1. Determine applicable checks based on:
   - Check A (Entity identity) applies when supplier_tier is premium
   - Check C (Direct settlement documents) applies when settlement_channel is direct
   - Check B (Account ownership) applies when settlement_channel is platform AND data_access is anonymous (not applicable here)
   - Check D (Platform payment authorization) applies when settlement_channel is platform (not applicable here)
   - Check E (Data processing terms) applies when data_access is personal (not applicable here)
   - Check F (Onsite staff credentials) applies when onsite_service is true (not applicable here)
2. For each applicable check:
   - Call inspect(application_id, check_id)
   - Record finding and evidence_id from inspection
3. After all inspections:
   - If any finding is defective (e.g., "direct_settlement_material_invalid"), use request_changes
   - Otherwise, use approve
4. Submit report with all applicable checks and decision

## Cautions
- Only checks with conditions met by the current profile should be included
- Must not assume checks apply if their attribute conditions are not explicitly met
- Must complete all applicable checks even if a defective finding is found
- Must reserve one final call for submit_report

Current observations and environment feedback always override this skill.
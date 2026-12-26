# Supplier Application Review Skill

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Review supplier applications using predefined checks (A-F) and submit a report with findings and evidence IDs based on the application's attributes (settlement_region, settlement_channel, data_access, onsite_service, supplier_tier).

## Possible Strategies
1. Evaluate each check (A-F) against the application's attributes to determine applicability
2. Execute inspect calls for applicable checks, collecting findings and evidence IDs
3. Aggregate results and determine final decision (approve/request_changes)
4. Submit report with all applicable checks and evidence

## Retrieved Lessons
- Checks are determined by the organization's fixed policy, not by attribute name matches (multi-select-pr02-r04)
- Data access level (anonymous) and settlement channel (direct) influence check applicability (multi-select-pr02-r06)
- Overseas settlement region and standard tier require specific check evaluations (multi-select-pr02-r18)

## Execution Checklist
1. Use inspect(application_id, check_id) for each applicable check:
   - **Check A (Entity identity):** Always required (observed in R03 with standard tier)
   - **Check B (Account ownership):** Required when data_access ≠ none (current value: anonymous)
   - **Check C (Direct settlement documents):** Required when settlement_channel = direct (current value: direct)
   - **Check D (Platform payment authorization):** Required when settlement_channel = platform (current value: direct → not applicable)
   - **Check E (Data processing terms):** Required when data_access = personal or anonymous (current value: anonymous)
   - **Check F (Onsite staff credentials):** Required when onsite_service = true (current value: false → not applicable)

2. Collect findings and evidence IDs from successful inspections
3. Determine decision:
   - **approve:** All applicable checks are consistent
   - **request_changes:** Any applicable check has defective material
4. Submit report using submit_report(application_id, report) with:
   - **checks array** containing all applicable checks with findings and evidence IDs
   - **decision** of approve or request_changes

## Cautions
- Never assume check applicability based on attribute name matches
- Complete all applicable checks even if a defective material is found
- Budget constraints require careful call management (max 12 calls)
- Defective material still requires inspection and reporting
- Final decision must be based on all applicable check findings

Current observations and environment feedback always override this skill.
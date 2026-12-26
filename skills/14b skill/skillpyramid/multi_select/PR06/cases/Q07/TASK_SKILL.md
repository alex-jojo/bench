# Supplier Application Review Policy

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Supplier Application Review Policy Inference for standard-tier domestic direct settlements with no data access

## Possible Strategies
1. Map each check to its required attribute combinations using the fixed policy
2. Evaluate applicability based on current supplier profile (domestic, direct, none, onsite, standard)
3. Execute inspect calls for applicable checks
4. Make approval decision based on material consistency

## Retrieved Lessons
- Attribute-based policy mapping (multi-select-pr06-r18): Checks are Boolean functions of up to two attributes
- Check applicability determination (multi-select-pr06-r04): Requires explicit attribute matching, not name-based assumptions
- Domestic direct settlement handling (multi-select-pr06-r06): Check C applies when settlement_channel=direct and settlement_region=domestic

## Execution Checklist
1. Identify applicable checks based on:
   - Check C: settlement_channel=direct AND settlement_region=domestic
   - Check F: onsite_service=true
   - Check A: settlement_region=domestic (observed in R06)
   - Check B: data_access=personal or anonymous (not applicable here)
   - Check D: settlement_channel=platform (not applicable here)
   - Check E: data_access=personal (not applicable here)

2. For each applicable check:
   - Call inspect(application_id, check_id)
   - Record finding and evidence_id from response

3. Compile report with:
   - Applicable checks: A, C, F
   - Findings from inspections
   - Decision: approve if all findings are consistent, else request_changes

4. Submit report using submit_report with remaining_calls budget

## Cautions
- Strictly follow attribute-based policy, do not assume check requirements from check names
- Check A applies when settlement_region=domestic, regardless of supplier_tier
- Check B is not applicable when data_access=none
- Ensure at least one call remains for final submission
- Handle defective material by including findings but requesting changes

Current observations and environment feedback always override this skill.
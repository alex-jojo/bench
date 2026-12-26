# Supplier Application Review Checks

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Supplier application review and report submission based on profile attributes (settlement_region, settlement_channel, data_access, onsite_service, supplier_tier).

## Possible Strategies
1. Map profile attributes to applicable checks using the organization's fixed policy.
2. Execute inspections for each applicable check using the inspect tool.
3. Compile findings into a report with evidence IDs.
4. Submit report with approve or request_changes decision based on findings.

## Retrieved Lessons
- multi-select-pr04-r20: Use attribute-to-check mapping based on settlement_region, settlement_channel, data_access, and supplier_tier.
- multi-select-pr04-r17: For data_access=anonymous, check data processing terms (E) is required.
- multi-select-pr04-r18: Submit report with all applicable checks and their findings, using the submit_report tool.

## Execution Checklist
1. Identify applicable checks based on profile attributes:
   - Check C (Direct settlement documents) if settlement_channel=direct and settlement_region=overseas.
   - Check E (Data processing terms) if data_access=anonymous.
   - Check A (Entity identity) if always required (observed in R20).
2. For each applicable check:
   - Call inspect(application_id, check_id) to get finding and evidence_id.
   - Record finding (consistent or defective) and evidence_id.
3. If any finding is defective (e.g., direct_settlement_material_invalid or data_terms_missing), use request_changes in the report.
4. Submit report with all applicable checks and the decision using submit_report.

## Cautions
- Do not assume check applicability based on check names; follow the organization's fixed policy.
- Ensure all applicable checks are inspected even if a defect is found.
- Use only the current application's material handles (M1-M6) for evidence_ids.
- Reserve one call for final submit_report to avoid budget exhaustion.

Current observations and environment feedback always override this skill.
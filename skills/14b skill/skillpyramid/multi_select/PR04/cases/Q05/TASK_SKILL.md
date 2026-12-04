# Supplier Application Review Checker

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Review supplier applications by determining applicable checks based on profile attributes and submitting findings with appropriate decisions

## Possible Strategies
1. Identify applicable checks based on the five public attributes (settlement_region, settlement_channel, data_access, onsite_service, supplier_tier)
2. Use the inspect function for each applicable check to obtain findings and evidence IDs
3. Compile findings and make a decision (approve/request_changes) based on inspection results

## Retrieved Lessons
- multi-select-pr04-r10: Check applicability is determined by the five public attributes, with each check depending on at most two attributes
- multi-select-pr04-r18: Reused logic for attribute-based check applicability determination
- multi-select-pr04-r20: Report submission requires all applicable checks with their findings and evidence IDs

## Execution Checklist
1. Identify applicable checks based on profile attributes:
   - Check A (Entity identity): Not required (data_access = none)
   - Check B (Account ownership): Required (supplier_tier = premium)
   - Check C (Direct settlement documents): Required (settlement_channel = direct)
   - Check D (Platform payment authorization): Not required (settlement_channel = direct)
   - Check E (Data processing terms): Not required (data_access = none)
   - Check F (Onsite staff credentials): Required (onsite_service = true)

2. For each applicable check (B, C, F):
   - Call inspect(application_id, check_id) to get finding and evidence_id
   - Record the finding (consistent or defective) and evidence_id

3. Compile findings:
   - If any finding is defective, decision is request_changes
   - If all findings are consistent, decision is approve

4. Submit report using submit_report with:
   - Applicable checks B, C, F with their findings and evidence_ids
   - Correct decision (approve/request_changes)

## Cautions
- Strictly follow the 12-call budget constraint
- Ensure no duplicate checks in the report
- Use correct evidence IDs from inspection results
- Always complete all applicable checks even if a defect is found
- Reserve one call for final submission

Current observations and environment feedback always override this skill.
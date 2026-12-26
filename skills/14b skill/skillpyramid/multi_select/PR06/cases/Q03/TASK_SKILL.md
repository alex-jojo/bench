# Supplier Application Review Skill

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Supplier application review using attribute-based check applicability rules

## Possible Strategies
1. Map each check to its relevant attributes using observed patterns
2. Execute inspections for applicable checks
3. Compile findings and evidence IDs
4. Evaluate material consistency to determine approval status

## Retrieved Lessons
- Check C applies when settlement_channel is direct (multi-select-pr06-r17)
- Check E applies when data_access is personal (multi-select-pr06-r17)
- Check D applies when settlement_channel is platform (multi-select-pr06-r17)
- Check F applies when onsite_service is true (multi-select-pr06-r17)
- Evidence IDs must be tracked accurately for each check (multi-select-pr06-r08)

## Execution Checklist
1. Identify public attributes: 
   - settlement_region: domestic
   - settlement_channel: platform
   - data_access: personal
   - onsite_service: true
   - supplier_tier: premium

2. Select applicable checks based on attributes:
   - Check D (Platform payment authorization) - settlement_channel is platform
   - Check E (Data processing terms) - data_access is personal
   - Check F (Onsite staff credentials) - onsite_service is true

3. Execute inspections:
   - Call inspect(application_id, "D")
   - Call inspect(application_id, "E")
   - Call inspect(application_id, "F")

4. Compile findings:
   - For each check, record finding and evidence_id from inspection results

5. Evaluate material consistency:
   - If any finding is defective (e.g., platform_authorization_invalid, onsite_qualification_invalid), set decision to request_changes
   - If all findings are consistent, set decision to approve

6. Submit report:
   - Include all applicable checks with their findings and evidence IDs
   - Use submit_report(application_id, report) with appropriate decision

## Cautions
- Avoid assuming check applicability based on check names alone
- Ensure all applicable checks are inspected even with defects
- Track evidence IDs accurately for each check
- Do not inspect checks without confirmed attribute-based rules
- Reserve one call for final submission

Current observations and environment feedback always override this skill.
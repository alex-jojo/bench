# Supplier Application Review Checks

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Supplier application review using attribute-based check applicability rules.

## Possible Strategies
1. Identify applicable checks based on public attributes
2. Use inspect tool for each applicable check
3. Compile findings and evidence IDs
4. Submit report with approve or request_changes

## Retrieved Lessons
- Check D (Platform payment authorization) applies when settlement_channel is platform (multi-select-pr07-r03)
- Check F (Onsite staff credentials) applies when onsite_service is true (multi-select-pr07-r16)
- Check E applies when data_access is not "none" (multi-select-pr07-r03)
- Check C applies when settlement_channel is direct (multi-select-pr07-r03)
- A/B applicability remains unresolved but may require inspection (multi-select-pr07-r03)

## Execution Checklist
1. Identify application attributes: 
   - settlement_channel: platform
   - onsite_service: true
   - data_access: none
   - supplier_tier: standard
   - settlement_region: domestic

2. Determine applicable checks:
   - Check D (platform settlement channel)
   - Check F (onsite service true)
   - Check C (not applicable - channel is platform)
   - Check E (not applicable - data_access is none)

3. Execute inspections:
   - inspect(application_id, "D")
   - inspect(application_id, "F")

4. Compile findings:
   - For each check, record finding and evidence_id from inspection results

5. Submit report:
   - If any finding is defective (e.g., platform_authorization_invalid or onsite_qualification_invalid), use decision: request_changes
   - Otherwise, use decision: approve

## Cautions
- Do not assume check applicability based on check names
- Strictly follow attribute-based mappings from retrieved skills
- Ensure all inspections are completed within 12 call budget
- Always verify findings before submission
- Consider additional checks if new attributes emerge

Current observations and environment feedback always override this skill.
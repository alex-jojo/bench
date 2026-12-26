# Supplier Application Review Skill

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Supplier application review based on profile attributes (settlement_region, settlement_channel, data_access, onsite_service, supplier_tier) and applicable checks (A-F).

## Possible Strategies
1. Map profile attributes to applicable checks using observed rules
2. Execute inspections for each applicable check
3. Compile findings and make approval decision
4. Submit final report with findings and evidence

## Retrieved Lessons
- Check E (Data processing terms) applies when data_access is personal (from R13 and R09)
- Check F (Onsite staff credentials) applies when onsite_service is true (from R06 and R09)
- Check C (Direct settlement documents) applies when settlement_channel is direct (from R03 and R19)
- Check D applies only when settlement_channel is platform (from R13 and R19)
- Check A applies when supplier_tier is premium (from R09 and R19)
- Check B applicability is unresolved but may depend on data_access and onsite_service combinations (from R06 and R09)

## Execution Checklist
1. Identify current profile attributes:
   - settlement_channel: direct
   - data_access: personal
   - onsite_service: true

2. Determine applicable checks:
   - Check C (Direct settlement documents): settlement_channel = direct
   - Check E (Data processing terms): data_access = personal
   - Check F (Onsite staff credentials): onsite_service = true

3. Execute inspections:
   - Call inspect(application_id, "C")
   - Call inspect(application_id, "E")
   - Call inspect(application_id, "F")

4. Compile findings:
   - Use returned evidence_id and finding from each inspection
   - Check if any finding is defective (e.g., "direct_settlement_material_invalid", "onsite_qualification_invalid")

5. Submit report:
   - If all findings are "consistent", decision = "approve"
   - If any finding is defective, decision = "request_changes"
   - Use submit_report(application_id, report) with findings and evidence_ids

## Cautions
- Do not assume check applicability based on check names alone
- Follow policy that checks depend on at most two attributes
- Account for tool call budget limitations (max 12 calls)
- Unresolved checks (A, B, D) may require additional data but are not applicable in this profile
- Material validity does not affect applicability rules, only findings

Current observations and environment feedback always override this skill.
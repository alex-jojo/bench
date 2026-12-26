# Supplier Application Review Skill

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Supplier application review using attribute-based check applicability rules.

## Possible Strategies
1. Map public attributes to check requirements using observed rules
2. Execute inspections for applicable checks
3. Compile findings and evidence
4. Make approval decision based on findings

## Retrieved Lessons
- From multi-select-pr05-r11: 
  - Check D required when settlement_channel = platform
  - Check F required when onsite_service = true
  - Check E required when data_access = personal
- From multi-select-pr05-r14:
  - Check C required when settlement_channel = direct
  - Check B may be required when supplier_tier = standard
- From multi-select-pr05-r15:
  - Check A required when data_access ≠ none
  - Check B required when supplier_tier = standard

## Execution Checklist
1. Identify public attributes:
   - settlement_region: domestic
   - settlement_channel: platform
   - data_access: none
   - onsite_service: true
   - supplier_tier: standard

2. Determine applicable checks:
   - Check B: supplier_tier = standard (from r02)
   - Check D: settlement_channel = platform (from r11)
   - Check F: onsite_service = true (from r11)

3. Execute inspections:
   - inspect(application_id, "B")
   - inspect(application_id, "D")
   - inspect(application_id, "F")

4. Compile findings:
   - For each applicable check, record finding and evidence_id from inspection results

5. Make decision:
   - If all findings are "consistent" → approve
   - If any finding is defective → request_changes

## Cautions
- Check B applicability may depend on supplier_tier (standard) but this is not definitively confirmed
- Check A and E are not applicable due to data_access = none
- Check C is not applicable due to settlement_channel = platform
- Always verify check applicability against current attributes before inspection
- Never assume check requirements based solely on check names

Current observations and environment feedback always override this skill.
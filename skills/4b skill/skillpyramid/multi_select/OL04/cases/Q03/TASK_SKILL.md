# Onboarding Section Selector

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Select the correct onboarding sections based on company equipment and other flags.

## Possible Strategies
- Check company_equipment flag to determine equipment handover (d)
- Consider onboarding contact (b) as a standard requirement
- Verify other flags to determine additional sections

## Retrieved Lessons
- Equipment handover (d) is required when company_equipment is true
- Onboarding contact (b) is a standard onboarding requirement
- Relocation support (e) is not needed when support_requested is false

## Execution Checklist
- Check company_equipment flag: true → add d (Equipment handover)
- Check support_requested flag: false → do not add e (Relocation support)
- Add b (Onboarding contact) as standard requirement
- Verify other flags for additional requirements

## Cautions
- Do not assume section requirements based on option names
- Always verify against the company's fixed policy
- Ensure no duplicate or missing sections
Current observations and environment feedback always override this skill.
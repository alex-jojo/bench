# Onboarding Letter Preparation

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Generate an onboarding letter by selecting required sections based on employee attributes and populating them with reference data.

## Possible Strategies
1. Analyze employee attributes to determine required sections
2. Extract field values from work_order.reference
3. Validate section inclusion against policy constraints
4. Submit the completed letter

## Retrieved Lessons
- **Section a** (Position & Start Date): Always required (from onboarding-letter-section-inclusion-rules)
- **Section b** (Contact Info): Always required (from onboarding-letter-section-inclusion-rules)
- **Section d** (Handover): Required if company_equipment is true (from multi-select-ol05-r04)
- **Section f** (Access Slot): Required if normally_remote is true (from multi-select-ol05-r04)
- **Section e** (Relocation): Only required if both cross_city_move and support_requested are true (from onboarding-letter-section-inclusion-rules)

## Execution Checklist
1. **Write Section a** with position and start date from reference data
2. **Write Section b** with contact name and email from reference data
3. **Write Section d** with handover method and date (valid if company_equipment is true)
4. **Write Section f** with access slot (valid if normally_remote is true)
5. **Submit** when all required sections are included with correct fields

## Cautions
- Ensure no unneeded sections are added (e.g., section e when support_requested is false)
- Verify field values match reference data exactly
- Do not add duplicate sections
- The current observation shows cross_city_move=true, company_equipment=true, normally_remote=true, and support_requested=false, so sections a, b, d, and f are required

Current observations and environment feedback always override this skill.
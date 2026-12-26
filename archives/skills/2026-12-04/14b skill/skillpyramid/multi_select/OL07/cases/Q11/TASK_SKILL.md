# Onboarding Letter Section Inclusion Policy

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Evaluate work order attributes against fixed company policy to determine required sections for onboarding letters, ensuring exact section inclusion based on cross-city move, company equipment, and remote status flags.

## Possible Strategies
1. Always include sections a (position/start date) and b (contact info)
2. Include section d (handover method/date) when company_equipment is true
3. Include section e (relocation details) when cross_city_move is true
4. Include section f (access slot) when normally_remote is true
5. Exclude sections not triggered by these conditions

## Retrieved Lessons
- **onboarding-letter-section-inclusion-policy**: Provides core logic for attribute-based section inclusion
- **multi-select-ol07-r17**: Confirms cross-city move and company equipment trigger sections e and d respectively
- **multi-select-ol07-r15**: Validates that cross_city_move: true requires section e (relocation details)
- **multi-select-ol07-r01**: Confirms company_equipment: true requires section d (handover method/date)
- **multi-select-ol07-r20**: Confirms sections a and b are always required

## Execution Checklist
1. Verify work_order.flags: 
   - company_equipment: true → include section d
   - cross_city_move: true → include section e
   - normally_remote: true → include section f
2. Always include sections a and b
3. For each required section:
   - Use fields from work_order.reference
   - Ensure exact field names and values are used
   - Do not add duplicate sections
4. Submit when all required sections are included with correct values

## Cautions
- Must ensure field values are directly copied from work_order.reference without modification
- Avoid adding sections not mandated by the policy rules (e.g., training details, benefits)
- Double-check that cross_city_move: true triggers section e even when support_requested: false
- Confirm normally_remote: true triggers section f regardless of other attributes

Current observations and environment feedback always override this skill.
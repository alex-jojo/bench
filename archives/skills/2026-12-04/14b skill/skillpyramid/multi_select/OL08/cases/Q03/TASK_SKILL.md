# Onboarding Letter Section Inclusion Evaluation

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine which sections are required in the onboarding letter based on the work order flags and company equipment status.

## Possible Strategies
1. Use flag evaluation rules to determine required sections
2. Write each required section with fields from the work order reference
3. Submit the draft when all required sections are correctly included

## Retrieved Lessons
- The evaluate-flags-for-section-inclusion skill provides the core logic for mapping work order flags to required sections.
- Multi-select skills (r08, r11, r14, r16, r18) demonstrate patterns for flag-based section inclusion and shared evaluation logic.
- Section inclusion depends on flags like company_equipment, cross_city_move, and support_requested.

## Execution Checklist
1. Check work_order.flags for relevant attributes (company_equipment, cross_city_move, support_requested, etc.)
2. For each catalog section, determine if it's required based on flag evaluation rules:
   - Always include sections a (position/start date) and b (contact info)
   - Include section d (equipment issuance) if company_equipment is true
   - Include section e (relocation details) if cross_city_move or support_requested is true
   - Include section f (access slot) if normally_remote is true
   - Include section c (training details) if cohort_training is true
3. Use write_section() to add required sections with fields from work_order.reference:
   - Section a: position, start_date
   - Section b: contact_name, contact_email
   - Section d: handover_method, handover_date
4. Ensure each section is written exactly once with correct field values
5. Call submit() when all required sections are correctly included

## Cautions
- Incorrect field values will invalidate a section even if the correct section ID is used
- Duplicate sections earn zero credit
- Must follow the fixed company policy for section inclusion
- Always verify section requirements against current work order flags

Current observations and environment feedback always override this skill.
# Onboarding Letter Section Inclusion Evaluation

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Evaluate work order flags to determine which sections are required in the onboarding letter according to company policy

## Possible Strategies
1. Use flag evaluation logic from retrieved skills to map flags to sections
2. Apply policy rules that may involve combinations of up to two flags per section
3. Cross-reference with reference sheet for final validation

## Retrieved Lessons
- The evaluate-flags-for-section-inclusion skill provides the core logic for determining section inclusion based on flags
- Multi-select provisional skills (r08, r11, r17) implement specific rule sets for section inclusion
- Section inclusion may require evaluating combinations of flags like cross_city_move with support_requested or normally_remote

## Execution Checklist
1. Check work order flags for cross_city_move, support_requested, normally_remote, etc.
2. Apply policy rules that determine section requirements based on flag combinations:
   - Always include sections a (position/start date) and b (contact info)
   - Include section e (relocation details) if cross_city_move is true OR support_requested is true
   - Include section c (training details) if cohort_training is true
   - Include section d (equipment issuance) if company_equipment is true
   - Include section f (access slot) if normally_remote is true
3. Validate against reference sheet to ensure all fields are correctly populated
4. Ensure no duplicate sections are added to the draft

## Cautions
- Policy rules may involve complex flag combinations not explicitly stated in the context
- Must rely on reference sheet for final validation of section fields
- Incorrect flag evaluation will result in failed sections even if the correct section ID is used
- Duplicates or missing sections will result in zero credit for the letter

Current observations and environment feedback always override this skill.
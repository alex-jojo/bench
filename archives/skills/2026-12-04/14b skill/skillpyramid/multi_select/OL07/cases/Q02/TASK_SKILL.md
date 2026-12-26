# Onboarding Letter Section Policy Execution

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Document-generation for onboarding letters based on work order attributes and reference data fields

## Possible Strategies
Evaluate each catalog section against the company's inclusion policy using work order attributes, then write required sections with reference data fields

## Retrieved Lessons
- **onboarding-letter-section-inclusion-policy** (evaluates section requirements based on attributes): 
  - Always include sections a (position/start date) and b (contact info)
  - Include section c (training details) if cohort_training is true
  - Include section d (handover method/date) if company_equipment is true
  - Include section e (relocation details) if cross_city_move or support_requested is true
  - Include section f (access slot) if normally_remote is true

## Execution Checklist
1. **Verify mandatory sections** a and b are included regardless of attributes
2. **Check conditional sections**:
   - Include section c if `cohort_training: true`
   - Include section d if `company_equipment: true`
   - Include section e if `cross_city_move: true` OR `support_requested: true`
   - Include section f if `normally_remote: true`
3. **Populate fields** directly from work_order.reference data for each section
4. **Avoid duplicates** - only one copy of each required section
5. **Call submit()** when all required sections are correctly included

## Cautions
- Must ensure field values are directly copied from work_order.reference
- Avoid duplications as they earn zero credit
- Apply policy rules strictly to section inclusion
- Current observation overrides any conflicting retrieved skill assumptions

Current observations and environment feedback always override this skill.
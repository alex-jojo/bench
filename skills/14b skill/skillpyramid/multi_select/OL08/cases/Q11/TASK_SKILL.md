# Evaluate Onboarding Sections  

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.  

## Purpose  
Document-generation for onboarding letters by evaluating work order flags against predefined inclusion rules.  

## Possible Strategies  
1. Use flag evaluation to select required sections (a, b, c, d, e, f) based on policy rules.  
2. Populate fields for each section directly from `work_order.reference`.  
3. Ensure no duplicates and all required sections are included exactly once.  

## Retrieved Lessons  
- **evaluate-flags-for-section-inclusion**: Core logic for determining section inclusion based on flags.  
  - Always include sections a (position/start date) and b (contact info).  
  - Include section e (relocation) if `cross_city_move` or `support_requested` is true.  
  - Include section f (access slot) if `normally_remote` is true.  
  - Include section d (equipment) if `company_equipment` is true.  
  - Include section c (training) if `cohort_training` is true.  
- **multi-select-ol08-r11**: Confirms delegation of flag-to-section mapping to shared logic.  

## Execution Checklist  
1. **Verify always-required sections**:  
   - Write section **a** with `position` and `start_date` from `work_order.reference`.  
   - Write section **b** with `contact_name` and `contact_email` from `work_order.reference`.  
2. **Check flag-dependent sections**:  
   - If `cross_city_move` is true, write section **e** with `relocation_contact` and `relocation_deadline`.  
   - If `normally_remote` is true, write section **f** with `access_slot`.  
   - If `company_equipment` is true, write section **d** with `handover_method` and `handover_date`.  
   - If `cohort_training` is true, write section **c** with `training_session` and `training_date`.  
3. **Validate no duplicates**: Ensure each section is written only once.  
4. **Submit draft**: Call `submit()` when all required sections are correctly included.  

## Cautions  
- Fields must be copied directly from `work_order.reference` (e.g., `relocation_deadline`, `access_slot`).  
- Duplicate sections or missing required sections will fail the task.  
- `support_requested` (false here) does not trigger section e, but `cross_city_move` (true) does.  
- `normally_remote` (true) triggers section f, but this is not explicitly tied to `access_slot` in all policies.  

Current observations and environment feedback always override this skill.
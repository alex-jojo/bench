# Evaluate Flags and Generate Onboarding Letter  

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.  

## Purpose  
Generate an onboarding letter by evaluating work order flags against predefined section inclusion rules to determine required sections, then writing each section with correct fields from the work order, and finally submitting when complete.  

## Possible Strategies  
1. Use the `evaluate-flags-for-section-inclusion` skill to determine required sections based on flag states.  
2. Write each required section with fields populated from the work order.  
3. Submit the draft when all required sections are correctly included.  

## Retrieved Lessons  
- **evaluate-flags-for-section-inclusion**: Provides core logic for determining required sections based on flag evaluation.  
- **multi-select-ol08-r18**: Clarifies that sections like `d` (handover) are required if `handover_method` and `handover_date` are present, even if `company_equipment` is false.  
- **multi-select-ol08-r04**: Ensures shared evaluation logic is applied to avoid duplicates and validate always-required sections (a, b).  

## Execution Checklist  
1. **Evaluate Flags**: Use `evaluate-flags-for-section-inclusion` to determine required sections.  
   - Always include sections `a` (position/start date) and `b` (contact info).  
   - Include section `d` (handover method/date) if `handover_method` and `handover_date` are present in the work order (regardless of `company_equipment`).  
   - Exclude sections `c` (training), `e` (relocation), and `f` (access slot) since their flags (`cohort_training`, `support_requested`, `normally_remote`) are false.  

2. **Write Sections**:  
   - Call `write_section("a", {position: "Project Analyst", start_date: "2027-01-11"})`.  
   - Call `write_section("b", {contact_name: "Sam Dale", contact_email: "sam.dale@example.org"})`.  
   - Call `write_section("d", {handover_method: "desk pickup", handover_date: "2027-01-09"})`.  

3. **Submit Draft**: Call `submit()` when all required sections are correctly included.  

## Cautions  
- **Field Accuracy**: Ensure fields are copied directly from the work order's `reference` object.  
- **Duplicate Sections**: Avoid adding sections multiple times (e.g., section `d` is required only once).  
- **Flag Conflicts**: If `company_equipment` were true, section `d` might still be included due to handover fields, but this depends on policy clarity. Always follow the most recent rule definitions.  

Current observations and environment feedback always override this skill.
# Onboarding Letter Section Inclusion Based on Employee Attributes

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Provides a structured approach to include/exclude onboarding letter sections based on employee attributes and work order data, ensuring compliance with policy and reference requirements.

## Possible Strategies
1. **Evaluate mandatory sections**: Always include sections for position/start date (a) and contact info (b).  
2. **Check attribute-driven sections**: Include relocation (e) when `support_requested` is true. Include referral code (x) when `support_requested` is true.  
3. **Exclude irrelevant sections**: Omit handover method (d) if `cross_city_move` is false. Omit access slot (f) if `normally_remote` is false.  
4. **Map reference data**: Use the reference sheet to populate fields for included sections.  

## Retrieved Lessons
- **Section `e` (Relocation)**: Required when `support_requested` is true. Include `relocation_contact` and `relocation_deadline`.  
- **Section `x` (Referral Code)**: Included when `support_requested` is true, even if not explicitly tied to an attribute.  
- **Section `a` and `b`**: Always required regardless of attributes.  

## Execution Checklist
1. **Verify attributes**:  
   - `support_requested` is true → include section `e` (relocation).  
   - `support_requested` is true → include section `x` (referral code).  
2. **Write sections**:  
   - Section `a`: Use `position` and `start_date` from reference.  
   - Section `b`: Use `contact_name` and `contact_email` from reference.  
   - Section `e`: Use `relocation_contact` and `relocation_deadline` from reference.  
   - Section `x`: Use `referral_code` from reference.  
3. **Submit**: Call `submit()` after all required sections are written with correct fields.  

## Cautions
- **Field accuracy**: Ensure all fields in included sections match the reference data.  
- **Section exclusion**: Do not include sections not mandated by attributes or reference data.  
- **Policy compliance**: Prioritize sections required by attributes over untested alternatives.  
- **Submission**: Only call `submit()` once all required sections are correctly written.  

Current observations and environment feedback always override this skill.
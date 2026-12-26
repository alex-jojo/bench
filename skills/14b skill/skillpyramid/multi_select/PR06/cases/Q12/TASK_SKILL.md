# Supplier Application Review Policy  

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.  

## Purpose  
Review supplier applications using a fixed policy that determines check applicability based on profile attributes.  

## Possible Strategies  
1. Identify applicable checks using the five public attributes (`settlement_region`, `settlement_channel`, `data_access`, `onsite_service`, `supplier_tier`).  
2. For each applicable check, use the `inspect` function to get findings and evidence.  
3. Make an approval decision based on whether any applicable checks have defective findings.  

## Retrieved Lessons  
- **Check D** (Platform payment authorization) applies when `settlement_channel == "platform"`.  
- **Check F** (Onsite staff credentials) applies when `onsite_service == true`.  
- **Check E** (Data processing terms) may not apply when `data_access == "none"`.  
- **Check C** (Direct settlement documents) applies only when `settlement_channel == "direct"`.  
- **Checks A and B** (Entity identity, Account ownership) lack clear attribute-based rules but were applicable in some examples.  

## Execution Checklist  
1. **Determine applicable checks based on attributes**:  
   - **Check D** if `settlement_channel == "platform"` (current profile: yes).  
   - **Check F** if `onsite_service == true` (current profile: yes).  
   - **Check E** if `data_access != "none"` (current profile: no).  
   - **Check C** if `settlement_channel == "direct"` (current profile: no).  
   - **Checks A and B** are unresolved but may require inspection if material evidence suggests applicability (not triggered here).  

2. **For each applicable check**:  
   a. Call `inspect(application_id, check_id)`.  
   b. Record `finding` and `evidence_id` from the response.  

3. **Submit report**:  
   - Include findings for **Check D** and **Check F**.  
   - Use `decision: "request_changes"` if any finding is defective (e.g., `platform_authorization_invalid`, `onsite_qualification_invalid`).  
   - Use `decision: "approve"` if all applicable checks are consistent.  

## Cautions  
- Never assume check applicability based on check names alone.  
- Must use actual attribute values to determine check requirements.  
- Must complete all applicable checks even if defects are found.  
- Must use exactly the `inspect` and `submit_report` functions as defined in the action space.  

Current observations and environment feedback always override this skill.
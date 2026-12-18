# Supplier Application Review Skill  

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.  

## Purpose  
Evaluate supplier applications by determining applicable checks (A-F) based on public attributes and submit a compliant report with approval or change request decision.  

## Possible Strategies  
1. **Determine applicable checks** using attribute combinations:  
   - Always required: Check A (Entity Identity)  
   - Required if `settlement_region == "overseas"`: Check B (Account Ownership)  
   - Required if `settlement_channel == "platform"`: Check D (Platform Payment Authorization)  
   - Required if `data_access != "none"`: Check E (Data Processing Terms)  
   - Required if `onsite_service == true`: Check F (Onsite Staff Credentials)  
2. **Inspect each applicable check** using `inspect(application_id, check_id)` to gather findings and evidence IDs.  
3. **Submit a report** with findings, evidence IDs, and decision (`approve` or `request_changes`).  

## Retrieved Lessons  
- **Check A**: Always required. Verify applicant name matches credential.  
- **Check B**: Required if `settlement_region == "overseas"` (current value: overseas).  
- **Check C**: Not applicable (settlement_channel is platform).  
- **Check D**: Required (settlement_channel is platform).  
- **Check E**: Required (data_access is anonymous).  
- **Check F**: Required (onsite_service is true).  

## Execution Checklist  
1. **Check A**: Call `inspect("P1", "A")` to verify entity identity.  
2. **Check B**: Call `inspect("P1", "B")` to verify account ownership.  
3. **Check D**: Call `inspect("P1", "D")` to verify platform authorization.  
4. **Check E**: Call `inspect("P1", "E")` to verify data processing terms.  
5. **Check F**: Call `inspect("P1", "F")` to verify onsite staff credentials.  
6. **Submit Report**: After inspecting all applicable checks, call `submit_report("P1", {checks: [...], decision: "approve/request_changes"})`.  

## Cautions  
- **Defective material**: Inspect even if findings are inconsistent.  
- **Budget**: Reserve one call for submission (total 6 calls for 5 checks + submission).  
- **Policy**: Checks depend on at most two attributes (e.g., Check B depends on `settlement_region`).  
- **Decision**: Use `request_changes` if any applicable finding is defective; otherwise, `approve`.  

Current observations and environment feedback always override this skill.
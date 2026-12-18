# Supplier Application Review Framework

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Evaluate supplier applications by applying conditional checks based on attributes while reusing mandatory entity verification operations.

## Possible Strategies
1. Execute mandatory checks A (Entity Identity) and B (Account Ownership) first
2. Inspect conditional checks based on application attributes:
   - Check C (Direct Settlement Documents) if settlement_channel is "direct"
   - Check F (Onsite Staff Credentials) if onsite_service is "true"
3. Aggregate findings from all applicable checks
4. Submit report with findings and evidence IDs

## Retrieved Lessons
- Mandatory checks A and B must always be executed first
- Conditional checks depend on specific attribute values:
  - C: settlement_channel == "direct"
  - F: onsite_service == "true"
- Premium tier applications require additional verification
- Overseas settlements require direct channel verification
- Data access level affects check requirements

## Execution Checklist
1. **Inspect Check A (Entity Identity)**  
   - Verify applicant name matches credential  
   - Use `inspect("P1", "A")`  

2. **Inspect Check B (Account Ownership)**  
   - Compare entity ID with account owner  
   - Use `inspect("P1", "B")`  

3. **Conditional Check C (Direct Settlement Documents)**  
   - Since settlement_channel is "direct", inspect documents  
   - Use `inspect("P1", "C")`  

4. **Conditional Check F (Onsite Staff Credentials)**  
   - Since onsite_service is "true", verify credentials  
   - Use `inspect("P1", "F")`  

5. **Submit Report**  
   - Include all applicable checks with findings and evidence IDs  
   - Use `submit_report("P1", {checks: [...], decision: "approve/request_changes"})`  

## Cautions
- Always execute mandatory checks (A/B) before conditional checks
- Verify attribute conditions exactly match check requirements
- Use "request_changes" if any check has defective findings
- Reserve one call for submission

Current observations and environment feedback always override this skill.
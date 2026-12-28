# Supplier Review Check Applicability

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Review the supplier application and submit a report based on the five public attributes: settlement_region, settlement_channel, data_access, onsite_service, and supplier_tier. Identify applicable checks, inspect them, and submit findings with a decision to approve or request changes.

## Possible Strategies
1. **Check A (Entity Identity)**: Always required, as no public attribute directly ties to this check.  
2. **Check B (Account Ownership)**: Always required, as no public attribute directly ties to this check.  
3. **Check C (Direct Settlement Documents)**: Required when `settlement_channel = "direct"`.  
4. **Check E (Data Processing Terms)**: Required when `data_access = "personal"`.  
5. **Check F (Onsite Staff Credentials)**: Not required when `onsite_service = false`.  
6. **Check D (Platform Payment Authorization)**: Not required when `settlement_channel = "direct"`.  

## Retrieved Lessons
- **Check C** applies when `settlement_channel = "direct"` (current profile: "direct").  
- **Check E** applies when `data_access = "personal"` (current profile: "personal").  
- **Check A** and **Check B** are always required, regardless of attributes.  
- **Check F** is not required when `onsite_service = false` (current profile: "false").  
- **Check D** is not required when `settlement_channel = "direct"` (current profile: "direct").  

## Execution Checklist
1. **Inspect Check A**: Confirm entity identity consistency.  
   - Use `inspect("P1", "A")`.  
   - Expected finding: "consistent" (based on trajectory R18).  

2. **Inspect Check B**: Confirm account ownership consistency.  
   - Use `inspect("P1", "B")`.  
   - Expected finding: "consistent" (based on trajectory R18).  

3. **Inspect Check C**: Validate direct settlement documents.  
   - Use `inspect("P1", "C")`.  
   - Expected finding: "consistent" (based on trajectory R18).  

4. **Inspect Check E**: Verify data processing terms.  
   - Use `inspect("P1", "E")`.  
   - Expected finding: "consistent" (based on trajectory R18).  

5. **Submit Report**: Aggregate findings and decide.  
   - Use `submit_report("P1", {checks: [A, B, C, E], decision: "approve" if all consistent, else "request_changes"})`.  

## Cautions
- **Check A** and **Check B** are always required, even if no public attribute ties to them.  
- **Check C** and **Check E** depend on specific attributes (`settlement_channel` and `data_access`).  
- **Check F** and **Check D** are not required in this profile.  
- If any check returns a defective finding (e.g., "subject_identity_mismatch"), use `request_changes`.  
- Always inspect all applicable checks, even if some are defective.  
- The policy allows checks to depend on at most two attributes, but some checks (A, B) are exceptions.  

Current observations and environment feedback always override this skill.
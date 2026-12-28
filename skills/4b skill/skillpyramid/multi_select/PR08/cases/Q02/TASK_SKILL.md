# Supplier Review Check Applicability

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Evaluate supplier applications for review checks (A–F) based on five public attributes: settlement_region, settlement_channel, data_access, onsite_service, and supplier_tier. Submit findings and a decision after inspecting applicable checks.

## Possible Strategies
1. Identify applicable checks using attribute combinations.  
2. Inspect each applicable check using the `inspect` tool.  
3. Compile findings and evidence into a report.  
4. Submit the report with a decision: `approve` if all checks are consistent, otherwise `request_changes`.

## Retrieved Lessons
- **Always apply checks A and B** regardless of attributes.  
- **Check C (Direct settlement documents)** applies when settlement_channel is "direct".  
- **Check E (Data processing terms)** applies when data_access is not "none".  
- **Check F (Onsite staff credentials)** applies only when onsite_service is "true".  
- **Check C and D are mutually exclusive** based on settlement_channel.  

## Execution Checklist
1. **Check A (Entity identity)**:  
   - Call `inspect("P1", "A")` to verify applicant's name matches the credential.  
   - Record finding and evidence ID.  

2. **Check B (Account ownership)**:  
   - Call `inspect("P1", "B")` to compare account owner's entity ID with the applicant's.  
   - Record finding and evidence ID.  

3. **Check C (Direct settlement documents)**:  
   - Call `inspect("P1", "C")` to validate document number, issuer verification, and validity.  
   - Record finding and evidence ID.  

4. **Check E (Data processing terms)**:  
   - Call `inspect("P1", "E")` to confirm purpose limitations, access controls, and deletion terms are present.  
   - Record finding and evidence ID.  

5. **Submit Report**:  
   - Compile findings from all applicable checks.  
   - Use `submit_report("P1", {checks: [A, B, C, E], decision: "approve" or "request_changes"})`.  

## Cautions
- Complete all applicable checks even if defects are found.  
- Inspect checks in any order.  
- If any check returns a defective finding (e.g., "subject_identity_mismatch"), use `request_changes`.  
- Ensure checks are only applied when their conditions are met (e.g., data_access is "anonymous" for Check E).  
- Use the `inspect` tool strictly for material verification, not for attribute validation.  

Current observations and environment feedback always override this skill.
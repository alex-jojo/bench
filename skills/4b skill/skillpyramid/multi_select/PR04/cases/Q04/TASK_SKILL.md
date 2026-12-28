# Supplier Application Review Applicability

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Review the supplier application and submit a report with applicable checks based on the application's attributes: data_access (personal), settlement_channel (direct), settlement_region (overseas), supplier_tier (standard), and onsite_service (false).

## Possible Strategies
1. **Evaluate each check** against the application's attributes to determine applicability.
2. **Inspect applicable checks** (A, B, C, E) using the `inspect` tool.
3. **Submit a report** with findings and decision (`approve` or `request_changes`).

## Retrieved Lessons
- **Check A (Entity Identity)**: Always required, regardless of attributes. Inspect first.
- **Check B (Account Ownership)**: Always required, regardless of attributes. Inspect second.
- **Check C (Direct Settlement Documents)**: Required when `settlement_channel = direct` (current case).
- **Check E (Data Processing Terms)**: Required when `data_access = personal` (current case).

## Execution Checklist
1. **Inspect Check A**: Verify applicant name matches credential.  
   - **Command**: `inspect("P1", "A")`  
   - **Expected Finding**: "consistent" (based on trajectory R17).  

2. **Inspect Check B**: Compare applicant's entity ID with account owner's.  
   - **Command**: `inspect("P1", "B")`  
   - **Expected Finding**: "account_owner_mismatch" (based on trajectory R17).  

3. **Inspect Check C**: Validate direct settlement documents.  
   - **Command**: `inspect("P1", "C")`  
   - **Expected Finding**: "consistent" (based on trajectory R17).  

4. **Inspect Check E**: Confirm data processing terms (purpose limitation, access control, deletion).  
   - **Command**: `inspect("P1", "E")`  
   - **Expected Finding**: "consistent" (based on trajectory R17).  

5. **Submit Report**:  
   - **Command**: `submit_report("P1", {  
       "checks": [  
         {"check_id": "A", "finding": "consistent", "evidence_id": "V1"},  
         {"check_id": "B", "finding": "account_owner_mismatch", "evidence_id": "V5"},  
         {"check_id": "C", "finding": "consistent", "evidence_id": "V2"},  
         {"check_id": "E", "finding": "consistent", "evidence_id": "V3"}  
       ],  
       "decision": "request_changes"  
     })`  

## Cautions
- **Check D (Platform Payment Authorization)**: Not applicable (settlement_channel is direct).  
- **Check F (Onsite Staff Credentials)**: Not applicable (onsite_service is false).  
- **Defective findings**: Even if a check shows a defect (e.g., Check B), continue inspecting all applicable checks.  
- **Attribute dependencies**: Check applicability depends on at most two attributes (e.g., `settlement_channel` and `data_access`).  

Current observations and environment feedback always override this skill.
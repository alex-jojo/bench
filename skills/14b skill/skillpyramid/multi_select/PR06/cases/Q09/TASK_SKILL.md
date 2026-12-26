# Supplier Application Review Policy  

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.  

## Purpose  
Review supplier applications using attribute-based checks and submit a compliance report  

## Possible Strategies  
1. Map each check to its required attributes using the fixed policy  
2. Execute inspections for applicable checks in any order  
3. Aggregate findings and evidence from inspections  
4. Make approval decision based on findings  

## Retrieved Lessons  
- Check applicability depends on specific attribute combinations (e.g., `data_access=personal` triggers check E)  
- `settlement_channel=platform` requires check D  
- `onsite_service=false` may eliminate check F  
- Always verify material consistency through inspection calls  

## Execution Checklist  
1. **Identify applicable checks based on attributes**:  
   - **Check D (Platform payment authorization)**: Required when `settlement_channel == "platform"` (current profile: **yes**).  
   - **Check E (Data processing terms)**: Required when `data_access == "personal"` (current profile: **yes**).  
   - **Check B (Account ownership)**: May apply when `data_access == "personal"` **and** `onsite_service == false` (current profile: **yes**).  
   - **Check C (Direct settlement documents)**: Only applies if `settlement_channel == "direct"` (current profile: **no**).  
   - **Check F (Onsite staff credentials)**: Only applies if `onsite_service == true` (current profile: **no**).  
   - **Check A (Entity identity)**: No clear attribute rule confirmed; not required in this case.  

2. **For each applicable check**:  
   - Call `inspect(application_id, check_id)` for **D, E, B**.  
   - Record `finding` and `evidence_id` from responses.  
   - Example:  
     - `inspect("P1", "D")` → returns `platform_authorization_invalid` or `consistent`.  
     - `inspect("P1", "E")` → returns `data_terms_missing` or `consistent`.  
     - `inspect("P1", "B")` → returns `account_owner_mismatch` or `consistent`.  

3. **Aggregate findings**:  
   - If **any** finding is defective (e.g., `platform_authorization_invalid`, `data_terms_missing`, `account_owner_mismatch`), set decision to `request_changes`.  
   - If all findings are `consistent`, set decision to `approve`.  

4. **Construct report**:  
   - Include only checks **D, E, B** with their findings and `evidence_id`s.  
   - Example report structure:  
     ```json  
     {  
       "checks": [  
         {"check_id": "D", "finding": "consistent", "evidence_id": "M4"},  
         {"check_id": "E", "finding": "data_terms_missing", "evidence_id": "M5"},  
         {"check_id": "B", "finding": "consistent", "evidence_id": "M2"}  
       ],  
       "decision": "request_changes"  
     }  
     ```  

## Cautions  
- Never assume check applicability based on check name alone.  
- Always use actual inspection results for findings.  
- Complete all applicable checks even if defects are found.  
- Reserve final call for `submit_report`.  
- Follow strict attribute-based policy rules (e.g., `data_access` and `onsite_service` conditions).  

Current observations and environment feedback always override this skill.
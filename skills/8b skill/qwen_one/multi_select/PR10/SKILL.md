

### Reusable Skill for Supplier Application Review

#### **Applicability Rules**
1. **Check A (Entity Identity)**  
   - **Rule**: Always applicable.  
   - **Reason**: Inspected in all trajectories (R01–R20) regardless of attributes.  
   - **Evidence**: Consistent application across all cases (e.g., R01, R03, R05, R14, R20).  

2. **Check B (Account Ownership)**  
   - **Rule**: Always applicable.  
   - **Reason**: Inspected in all trajectories (R01–R20) regardless of attributes.  
   - **Evidence**: Consistent application across all cases (e.g., R01, R03, R05, R14, R20).  

3. **Check F (Onsite Staff Credentials)**  
   - **Rule**: Applicable if `onsite_service` is `true`.  
   - **Reason**: Inspected only when `onsite_service` was `true` (e.g., R03, R05, R06, R07, R09, R10, R11, R15, R20).  
   - **Evidence**: R08 and R16–R18 (where `onsite_service` was `false`) did not apply this check.  

4. **Check C (Direct Settlement Documents)**  
   - **Rule**: Applicable if `settlement_channel` is `direct` **and** `data_access` is not `none`.  
   - **Unresolved**: Conflicts in R08 (data_access `none` but applied) and R16/R18 (platform channel but applied).  
   - **Evidence**: Applied in R06, R07, R08, R10, R14, R16, R18 (mixed conditions).  

5. **Check D (Platform Payment Authorization)**  
   - **Rule**: Applicable if `settlement_channel` is `platform` **or** `data_access` is `personal`.  
   - **Unresolved**: Conflicts in R02 (direct channel but applied) and R08 (data_access `none` but applied).  
   - **Evidence**: Applied in R02, R04, R05, R08, R09, R10, R12, R15, R16, R18, R20 (mixed conditions).  

6. **Check E (Data Processing Terms)**  
   - **Rule**: Applicable if `data_access` is `personal` or `anonymous`.  
   - **Unresolved**: Conflicts in R01 (data_access `anonymous` but reward 0), R08 (data_access `none` but applied), and R14 (data_access `none` but applied).  
   - **Evidence**: Applied in R01–R03, R05–R07, R09, R10, R12–R13, R15, R20 (mixed conditions).  

#### **Procedure for Applying the Rules**
1. **Identify Attributes**: Extract `settlement_region`, `settlement_channel`, `data_access`, `onsite_service`, and `supplier_tier` from the application.  
2. **Determine Applicable Checks**:  
   - Always include **A** and **B**.  
   - Include **F** if `onsite_service` is `true`.  
   - Include **C** if `settlement_channel` is `direct` and `data_access` is not `none` (unresolved).  
   - Include **D** if `settlement_channel` is `platform` or `data_access` is `personal` (unresolved).  
   - Include **E** if `data_access` is `personal` or `anonymous` (unresolved).  
3. **Inspect and Submit**:  
   - Inspect each applicable check in any order.  
   - Submit the report with findings and evidence IDs after completing all applicable checks, even if defects are found.  
   - Use `request_changes` if any finding is defective; otherwise, use `approve`.  

#### **Unresolved Cases**
- **Check C, D, E**: Conditions are not definitively determined due to conflicting evidence (e.g., R08, R16, R18). Further data is required to resolve ambiguities.  

#### **Example Report for New Application**
```json
{
  "checks": [
    {"check_id": "A", "finding": "consistent", "evidence_id": "V1"},
    {"check_id": "B", "finding": "consistent", "evidence_id": "V2"},
    {"check_id": "F", "finding": "consistent", "evidence_id": "V3"}
  ],
  "decision": "approve"
}
```  
*Note: Adjust checks based on the application's attributes and unresolved rules.*
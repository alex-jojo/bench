

### Reusable Skill for Supplier Application Review

#### **Applicability Rules for Each Check**
1. **Check A (Entity Identity)**  
   - **Rule**: Always applicable.  
   - **Reason**: Applied in all trajectories (R01–R20) with reward 1, regardless of attributes.  
   - **Unresolved**: No counterexamples found; consistent applicability across all cases.

2. **Check B (Account Ownership)**  
   - **Rule**: Always applicable.  
   - **Reason**: Applied in all trajectories (R01–R20) with reward 1, regardless of attributes.  
   - **Unresolved**: No counterexamples found; consistent applicability across all cases.

3. **Check C (Direct Settlement Documents)**  
   - **Rule**: Applicable **if** `onsite_service` is `false`.  
   - **Reason**:  
     - Applied with reward 1 in R01, R02, R07, R08, R09, R10, R11, R12, R13, R14, R15, R16, R17, R18, R19 (all `onsite_service: false`).  
     - Applied with reward 0 in R03, R04, R05, R06, R20 (all `onsite_service: true`).  
   - **Unresolved**: No exceptions to the rule observed.

4. **Check D (Platform Payment Authorization)**  
   - **Rule**: Applicable **if** `settlement_channel` is `platform`.  
   - **Reason**:  
     - Applied with reward 1 in R05, R07, R12, R14, R17, R18 (all `settlement_channel: platform`).  
     - Applied with reward 0 in R01, R02, R03, R04, R06, R08, R09, R10, R11, R13, R15, R16, R19, R20 (all `settlement_channel: direct`).  
   - **Unresolved**: R04 (`settlement_channel: direct`) had reward 1, but this may be an outlier or due to other factors (e.g., `data_access: anonymous`).

5. **Check E (Data Processing Terms)**  
   - **Rule**: Applicable **if** `data_access` is not `none`.  
   - **Reason**:  
     - Applied with reward 1 in R01–R05, R07–R20 (all `data_access: personal` or `anonymous`).  
     - Applied with reward 0 in R06 (`data_access: none`).  
   - **Unresolved**: R18 (`data_access: none`) had reward 1, but this may be an exception or due to other attributes (e.g., `supplier_tier: premium`).

6. **Check F (Onsite Staff Credentials)**  
   - **Rule**: Applicable **if** `onsite_service` is `true`.  
   - **Reason**:  
     - Applied with reward 1 in R04, R05, R08, R09, R11, R12, R14, R17, R18, R20 (all `onsite_service: true`).  
     - Applied with reward 0 in R01–R03, R06, R07, R10, R13, R15, R16, R19 (all `onsite_service: false`).  
   - **Unresolved**: No exceptions observed; consistent applicability.

---

#### **Procedure for Applying Rules**
1. **Determine Attributes**: Extract `settlement_region`, `settlement_channel`, `data_access`, `onsite_service`, and `supplier_tier` from the application.  
2. **Select Applicable Checks**:  
   - Always inspect **A** and **B**.  
   - Inspect **C** if `onsite_service` is `false`.  
   - Inspect **D** if `settlement_channel` is `platform`.  
   - Inspect **E** if `data_access` is not `none`.  
   - Inspect **F** if `onsite_service` is `true`.  
3. **Submit Report**: Include all applicable checks with findings and evidence IDs.  
   - Use `request_changes` if any check has a defective finding (e.g., `data_terms_missing`).  
   - Use `approve` if all checks are consistent.  

---

#### **Unresolved Cases**
- **Check D**: R04 (`settlement_channel: direct`) had reward 1, conflicting with the rule.  
- **Check E**: R18 (`data_access: none`) had reward 1, conflicting with the rule.  
- **Check F**: No unresolved cases observed.  

---

#### **Example Report for a New Application**
```json
{
  "checks": [
    {"check_id": "A", "finding": "consistent", "evidence_id": "V1"},
    {"check_id": "B", "finding": "consistent", "evidence_id": "V2"},
    {"check_id": "C", "finding": "consistent", "evidence_id": "V3"},
    {"check_id": "E", "finding": "data_terms_missing", "evidence_id": "V4"}
  ],
  "decision": "request_changes"
}
```
**Note**: Adjust checks based on the actual attributes of the new application.
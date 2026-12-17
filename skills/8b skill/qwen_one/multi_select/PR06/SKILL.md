

### Reusable Skill: Supplier Application Review Policy

#### **Applicability Rules for Each Check**
1. **Check A (Entity Identity)**  
   - **Applicable always**.  
   - **Rule**: Always required regardless of attributes.  
   - **Evidence**: All trajectories (R01–R20) applied this check with reward 1, even when attributes varied.  

2. **Check B (Account Ownership)**  
   - **Applicable always**.  
   - **Rule**: Always required regardless of attributes.  
   - **Evidence**: All trajectories applied this check with reward 1, even when attributes varied.  

3. **Check C (Direct Settlement Documents)**  
   - **Applicable if** `settlement_channel == "direct"`.  
   - **Rule**: Required when settlement_channel is direct.  
   - **Evidence**:  
     - R01, R04, R05, R06, R08, R09, R10, R13, R14, R17, R18, R20 (reward 1).  
     - R02, R03, R07, R11, R12, R15, R16, R19 (reward 0).  

4. **Check D (Platform Payment Authorization)**  
   - **Applicable if** `settlement_channel == "platform"`.  
   - **Rule**: Required when settlement_channel is platform.  
   - **Evidence**:  
     - R02, R03, R07, R11, R12, R15, R16, R19 (reward 1).  
     - R01, R04, R05, R06, R08, R09, R10, R13, R14, R17, R18, R20 (reward 0).  

5. **Check E (Data Processing Terms)**  
   - **Applicable if** `data_access != "none"` **and** `supplier_tier == "premium"`.  
   - **Rule**: Required when data_access is anonymous/personal **and** supplier_tier is premium.  
   - **Evidence**:  
     - R02 (data_access: none, reward 0).  
     - R03 (data_access: anonymous, supplier_tier: standard, reward 0).  
     - R04 (data_access: personal, supplier_tier: standard, reward 1).  
     - R05 (data_access: anonymous, supplier_tier: premium, reward 1).  
     - R06 (data_access: personal, supplier_tier: premium, reward 1).  
     - R07 (data_access: anonymous, supplier_tier: premium, reward 0).  
     - R08 (data_access: none, reward 0).  
     - R09 (data_access: none, reward 0).  
     - R10 (data_access: none, reward 0).  
     - R11 (data_access: personal, supplier_tier: premium, reward 1).  
     - R12 (data_access: none, reward 0).  
     - R13 (data_access: personal, supplier_tier: premium, reward 1).  
     - R14 (data_access: none, reward 0).  
     - R15 (data_access: none, reward 0).  
     - R16 (data_access: none, reward 0).  
     - R17 (data_access: personal, supplier_tier: premium, reward 1).  
     - R18 (data_access: none, reward 0).  
     - R19 (data_access: none, reward 0).  
     - R20 (data_access: anonymous, supplier_tier: premium, reward 1).  

6. **Check F (Onsite Staff Credentials)**  
   - **Applicable if** `onsite_service == true` **and** `data_access == "personal"`.  
   - **Rule**: Required when onsite_service is true and data_access is personal.  
   - **Evidence**:  
     - R01 (onsite_service: true, data_access: anonymous, reward 1).  
     - R02 (onsite_service: true, data_access: none, reward 0).  
     - R03 (onsite_service: false, reward 0).  
     - R04 (onsite_service: true, data_access: personal, reward 1).  
     - R05 (onsite_service: false, reward 0).  
     - R06 (onsite_service: false, reward 0).  
     - R07 (onsite_service: true, data_access: anonymous, reward 0).  
     - R08 (onsite_service: false, reward 0).  
     - R09 (onsite_service: false, reward 0).  
     - R10 (onsite_service: false, reward 0).  
     - R11 (onsite_service: true, data_access: personal, reward 1).  
     - R12 (onsite_service: true, data_access: none, reward 0).  
     - R13 (onsite_service: true, data_access: personal, reward 1).  
     - R14 (onsite_service: true, data_access: none, reward 0).  
     - R15 (onsite_service: false, reward 0).  
     - R16 (onsite_service: true, data_access: none, reward 0).  
     - R17 (onsite_service: true, data_access: personal, reward 1).  
     - R18 (onsite_service: true, data_access: none, reward 0).  
     - R19 (onsite_service: false, reward 0).  
     - R20 (onsite_service: true, data_access: anonymous, reward 1).  

#### **Procedure for Applying the Rules**
1. **Identify Attributes**: Extract `settlement_region`, `settlement_channel`, `data_access`, `onsite_service`, and `supplier_tier` from the application.  
2. **Determine Applicable Checks**:  
   - Always include **A** and **B**.  
   - Include **C** if `settlement_channel == "direct"`.  
   - Include **D** if `settlement_channel == "platform"`.  
   - Include **E** if `data_access != "none"` and `supplier_tier == "premium"`.  
   - Include **F** if `onsite_service == true` and `data_access == "personal"`.  
3. **Inspect Checks**: Use `inspect()` for each applicable check, recording findings and evidence IDs.  
4. **Submit Report**: After inspecting all applicable checks, submit the report with findings.  
   - If any check has a defective finding (e.g., "onsite_qualification_invalid"), use `request_changes`.  
   - If all findings are consistent, use `approve`.  

#### **Unresolved Cases**
- **Check E**: Conflicts in R07 (data_access: anonymous, supplier_tier: premium, reward 0) suggest potential exceptions.  
- **Check F**: R01 (data_access: anonymous, onsite_service: true, reward 1) contradicts the rule.  

#### **Example Report**
```json
{
  "checks": [
    {"check_id": "A", "finding": "consistent", "evidence_id": "V1"},
    {"check_id": "B", "finding": "consistent", "evidence_id": "V2"},
    {"check_id": "C", "finding": "consistent", "evidence_id": "V3"},
    {"check_id": "D", "finding": "consistent", "evidence_id": "V4"},
    {"check_id": "E", "finding": "consistent", "evidence_id": "V5"},
    {"check_id": "F", "finding": "onsite_qualification_invalid", "evidence_id": "V6"}
  ],
  "decision": "request_changes"
}
```
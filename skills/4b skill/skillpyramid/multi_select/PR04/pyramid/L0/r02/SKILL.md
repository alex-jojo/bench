---
name: multi-select-pr04-r02
description: |
  Provisional Skill: Applicability Rules for Supplier Review Checks
---

### Provisional Skill: Applicability Rules for Supplier Review Checks

#### **Applicability Rules**
1. **Check A (Entity Identity)**  
   - **Applicable** when `data_access` is `anonymous` (as in this case).  
   - **Rule**: Always required, regardless of attributes.  
   - **Evidence**: Inspected and found consistent (reward 1).  

2. **Check B (Account Ownership)**  
   - **Applicable** when `supplier_tier` is `premium` (as in this case).  
   - **Rule**: Required when supplier tier is premium.  
   - **Evidence**: Inspected and found consistent (reward 1).  

3. **Check C (Direct Settlement Documents)**  
   - **Applicable** when `settlement_channel` is `direct` (as in this case).  
   - **Rule**: Required if settlement channel is direct.  
   - **Evidence**: Inspected and found consistent (reward 1).  

4. **Check D (Platform Payment Authorization)**  
   - **Not applicable** in this case.  
   - **Rule**: Required when `settlement_channel` is `platform`.  
   - **Evidence**: Not inspected; no evidence of applicability (reward 0 for first inspection).  

5. **Check E (Data Processing Terms)**  
   - **Applicable** when `data_access` is `anonymous` (as in this case).  
   - **Rule**: Required if data access is anonymous (access controls are part of data processing terms).  
   - **Evidence**: Inspected and found defective (data_terms_missing, reward 1).  

6. **Check F (Onsite Staff Credentials)**  
   - **Not applicable** in this case.  
   - **Rule**: Required when `onsite_service` is `true`.  
   - **Evidence**: Inspected and found consistent (reward 0 for first inspection).  

---

### **Unresolved Cases**
- **Check F**: The finding was consistent, but the reward was 0. This may indicate a defective material (as per policy), but the check is not applicable due to `onsite_service` being `false`.  
- **Check D**: Not inspected in this case, but the rule is that it applies only when `settlement_channel` is `platform`.  

---

### **Procedure for Applying Rules**
1. **Check A**: Always required.  
2. **Check B**: Required if `supplier_tier` is `premium`.  
3. **Check C**: Required if `settlement_channel` is `direct`.  
4. **Check E**: Required if `data_access` is `anonymous`.  
5. **Check D and F**: Not required in this case due to attribute mismatches.  

---

### **Final Report Submission**
- **Applicable Checks**: A, B, C, E.  
- **Findings**:  
  - **A**: Consistent (evidence ID: V4).  
  - **B**: Consistent (evidence ID: V5).  
  - **C**: Consistent (evidence ID: V1).  
  - **E**: Data terms missing (evidence ID: V2).  
- **Decision**: `request_changes` (due to data_terms_missing).  

**Note**: All checks are based on the recorded attributes and trajectory evidence. Uninspected checks (e.g., D, F) are not included as they are ruled out by attribute conditions.

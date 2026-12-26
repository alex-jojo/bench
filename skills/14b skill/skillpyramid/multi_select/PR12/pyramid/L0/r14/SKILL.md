---
name: multi-select-pr12-r14
description: |
  Provisional Skill for Supplier Application Review
---

### Provisional Skill for Supplier Application Review

#### **Applicability Rules for Checks**
Based on the observations from trajectory **R14**, the following provisional rules apply for each check:

---

#### **Check A: Entity Identity**  
- **Applicable when:**  
  - **Supplier_tier is premium** (observed in this case).  
- **Observation:**  
  - Inspected with reward **1**, indicating the check applies.  
  - Finding: `subject_identity_mismatch` (defective material, but applicability confirmed).  
- **Unresolved:**  
  - No other attributes (e.g., `supplier_name`, `credential_name`) are explicitly tied to this check. Further data is needed to confirm if `supplier_tier` is the sole condition or if other attributes (e.g., `data_access`) interact.

---

#### **Check B: Account Ownership**  
- **Applicable when:**  
  - **Data_access is personal** (observed in this case).  
- **Observation:**  
  - Inspected with reward **1**, confirming applicability.  
  - Finding: `consistent` (valid material).  
- **Unresolved:**  
  - No explicit link to other attributes (e.g., `settlement_region`, `supplier_tier`). Requires more trajectories to confirm if `data_access` is the sole condition.

---

#### **Check C: Direct Settlement Documents**  
- **Applicable when:**  
  - **Settlement_channel is direct** (observed in this case).  
- **Observation:**  
  - Inspected with reward **0**, indicating the check **does not apply** here.  
  - Contradiction: Despite `settlement_channel` being direct, the check was deemed inapplicable.  
- **Unresolved:**  
  - No clear rule for this check. May require interaction with other attributes (e.g., `data_access`) or be context-dependent. Further data is needed.

---

#### **Check D: Platform Payment Authorization**  
- **Applicable when:**  
  - **Settlement_channel is platform** (not observed in this case).  
- **Observation:**  
  - Inspected with reward **0**, confirming inapplicability.  
  - Settlement_channel is `direct`, so this check is not required.  

---

#### **Check E: Data Processing Terms**  
- **Applicable when:**  
  - **Data_access is personal** (observed in this case).  
- **Observation:**  
  - Inspected with reward **1**, confirming applicability.  
  - Finding: `consistent` (valid material).  

---

#### **Check F: Onsite Staff Credentials**  
- **Applicable when:**  
  - **Onsite_service is true** (observed in this case).  
- **Observation:**  
  - Inspected with reward **1**, confirming applicability.  
  - Finding: `consistent` (valid material).  

---

### **Procedure for Applying Rules**
1. **Identify public attributes** (`settlement_region`, `settlement_channel`, `data_access`, `onsite_service`, `supplier_tier`) from the application.  
2. **Apply checks based on the rules above:**  
   - **Always inspect** checks **E** (if `data_access` is personal) and **F** (if `onsite_service` is true).  
   - **Inspect D** only if `settlement_channel` is `platform`.  
   - **Inspect A** and **B** with caution:  
     - **A** if `supplier_tier` is `premium` (provisional).  
     - **B** if `data_access` is `personal` (provisional).  
   - **Avoid C** unless further evidence confirms its conditions.  
3. **Submit report** with findings, evidence IDs, and decision:  
   - Use `request_changes` if any applicable check has a defective finding (e.g., `subject_identity_mismatch` for **A**).  
   - Use `approve` if all applicable checks are `consistent`.  

---

### **Unresolved Cases**  
- **Check A** and **B** depend on unclear attributes (`supplier_tier` vs. others).  
- **Check C**’s applicability is contradicted by its reward in this trajectory.  
- No evidence for interactions between attributes (e.g., `data_access` + `settlement_channel`).  

**Note:** This skill is provisional. Additional trajectories are required to confirm rules for **A**, **B**, and **C**.

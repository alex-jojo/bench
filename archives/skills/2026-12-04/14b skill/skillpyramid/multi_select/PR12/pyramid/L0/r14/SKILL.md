---
name: multi-select-pr12-r14
description: |
  Provisional Skill for Supplier Application Review
---

### Provisional Skill for Supplier Application Review

#### **Applicability Rules**
Each check is determined by **at most two** of the five public attributes: `settlement_region`, `settlement_channel`, `data_access`, `onsite_service`, and `supplier_tier`. Below are the inferred conditions based on **trajectory R14** (application `P1`):

---

#### **Check A: Entity identity**  
- **Applies when**: `data_access` is **personal**  
- **Observation**: Reward = 1 (applicable). The check was performed on `data_access: personal`, and the finding was `subject_identity_mismatch`.  
- **Unresolved**: No evidence of when this check is **not** required (e.g., if `data_access` is `none` or `anonymous`).  

---

#### **Check B: Account ownership**  
- **Applies when**: `data_access` is **personal**  
- **Observation**: Reward = 1 (applicable). The check was performed on `data_access: personal`, and the finding was `consistent`.  
- **Unresolved**: No evidence of when this check is **not** required.  

---

#### **Check C: Direct settlement documents**  
- **Does not apply when**: `settlement_channel` is **direct**  
- **Observation**: Reward = 0 (inapplicable). The check was performed on `settlement_channel: direct`, but the reward indicated it was not required.  
- **Unresolved**: No evidence of when this check **is** required (e.g., if `settlement_channel` is **platform**).  

---

#### **Check D: Platform payment authorization**  
- **Does not apply when**: `settlement_channel` is **direct**  
- **Observation**: Reward = 0 (inapplicable). The check was performed on `settlement_channel: direct`, but the reward indicated it was not required.  
- **Unresolved**: No evidence of when this check **is** required (e.g., if `settlement_channel` is **platform**).  

---

#### **Check E: Data processing terms**  
- **Applies when**: `data_access` is **personal**  
- **Observation**: Reward = 1 (applicable). The check was performed on `data_access: personal`, and the finding was `consistent`.  
- **Unresolved**: No evidence of when this check is **not** required.  

---

#### **Check F: Onsite staff credentials**  
- **Applies when**: `onsite_service` is **true**  
- **Observation**: Reward = 1 (applicable). The check was performed on `onsite_service: true`, and the finding was `consistent`.  
- **Unresolved**: No evidence of when this check is **not** required (e.g., if `onsite_service` is **false**).  

---

### **Procedure for Applying Rules**
1. **Identify attributes** of the current application:  
   - `data_access`, `onsite_service`, `settlement_channel`.  
2. **Select applicable checks** based on the above rules.  
3. **Inspect each applicable check** using `inspect(application_id, check_id)`.  
4. **Submit a report** with:  
   - All applicable checks (with their `finding` and `evidence_id`).  
   - Decision:  
     - `request_changes` if any finding is **defective** (e.g., `subject_identity_mismatch`).  
     - `approve` otherwise.  

---

### **Unresolved Cases**
- **Check C and D**: No evidence of conditions where they **are** required (e.g., `settlement_channel: platform`).  
- **Checks A, B, E**: No evidence of when they are **not** required (e.g., `data_access: none` or `anonymous`).  
- **Check F**: No evidence of when it is **not** required (e.g., `onsite_service: false`).  

**Note**: A single trajectory cannot confirm always/never rules. These rules are provisional and require further validation with additional data.

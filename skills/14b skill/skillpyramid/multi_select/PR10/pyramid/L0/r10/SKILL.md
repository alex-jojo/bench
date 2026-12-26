---
name: multi-select-pr10-r10
description: |
  Provisional Skill for Supplier Application Review
---

### Provisional Skill for Supplier Application Review

#### **Applicability Rules Derived from Trajectory R10**
Each check's applicability is determined by **at most two public attributes** (from `settlement_region`, `settlement_channel`, `data_access`, `onsite_service`, `supplier_tier`). Observations are based on the single trajectory provided (R10), with **no further generalization** beyond this data.

---

#### **Check A: Entity identity**  
- **Observation**: Applicable (reward = 1).  
- **Rule**: Always required.  
- **Evidence**: The supplier name (`S1`) matched the credential name. No attribute dependency observed.  
- **Unresolved**: No counterexamples; assume always required unless contradicted.

---

#### **Check B: Account ownership**  
- **Observation**: Applicable (reward = 1).  
- **Rule**: Always required.  
- **Evidence**: Applicant and account owner entity IDs matched (`U1`).  
- **Unresolved**: No attribute dependency inferred; may be required regardless of other attributes.

---

#### **Check C: Direct settlement documents**  
- **Observation**: Applicable (reward = 1).  
- **Rule**: Required if `settlement_channel == "direct"`.  
- **Evidence**: Trajectory R10 had `settlement_channel: direct`, and the check was applicable.  
- **Untested**: Not required if `settlement_channel == "platform"`.

---

#### **Check D: Platform payment authorization**  
- **Observation**: Inapplicable (reward = 0).  
- **Rule**: Not required if `settlement_channel == "direct"`.  
- **Evidence**: Trajectory R10 had `settlement_channel: direct`, and the check was not applicable.  
- **Untested**: May be required if `settlement_channel == "platform"`.

---

#### **Check E: Data processing terms**  
- **Observation**: Inapplicable (reward = 0).  
- **Rule**: Not required if `data_access == "anonymous"`.  
- **Evidence**: Trajectory R10 had `data_access: anonymous`, and the check was not applicable.  
- **Untested**: May be required if `data_access == "personal"`.

---

#### **Check F: Onsite staff credentials**  
- **Observation**: Applicable (reward = 1).  
- **Rule**: Required if `onsite_service == true`.  
- **Evidence**: Trajectory R10 had `onsite_service: true`, and the check was applicable.  
- **Untested**: Not required if `onsite_service == false`.

---

### **Procedure for Applying the Rules**
1. **Identify attributes** from the current application:  
   - `settlement_channel`, `data_access`, `onsite_service`.  
2. **Apply rules** to determine which checks are required:  
   - **Check C**: If `settlement_channel == "direct"`.  
   - **Check D**: If `settlement_channel == "platform"`.  
   - **Check E**: If `data_access == "personal"`.  
   - **Check F**: If `onsite_service == true`.  
   - **Checks A and B**: Always required.  
3. **Inspect each applicable check** using `inspect(application_id, check_id)`.  
4. **Submit report** with findings and evidence IDs:  
   - Use `submit_report(application_id, report)` with only applicable checks.  
   - If any check has a **defective finding** (e.g., `direct_settlement_material_invalid`), set `decision: "request_changes"`.  

---

### **Unresolved Cases**
- **Check E**: No evidence for `data_access == "personal"`.  
- **Check D**: No evidence for `settlement_channel == "platform"`.  
- **Checks A/B**: No evidence of inapplicability (assume always required unless contradicted).  

---

### **Citations**
- **Trajectory R10**:  
  - Check C: `settlement_channel == "direct"` → reward = 1.  
  - Check D: `settlement_channel == "direct"` → reward = 0.  
  - Check E: `data_access == "anonymous"` → reward = 0.  
  - Check F: `onsite_service == true` → reward = 1.

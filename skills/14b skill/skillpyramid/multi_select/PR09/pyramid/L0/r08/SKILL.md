---
name: multi-select-pr09-r08
description: |
  Provisional Skill for Supplier Application Review
---

### Provisional Skill for Supplier Application Review

#### **Applicability Rules**  
Each check's applicability is determined by the following conditions, inferred from the single observed trajectory (R08). Rules are derived from the first successful inspection reward (1 = applicable, 0 = not applicable) and the application's attributes.

---

**Check A: Entity identity**  
- **Applicable if**: Always required (no attributes explicitly determine this check).  
- **Observation**: Reward = 1 in trajectory R08 (step 4). The check compared the applicant's name (`supplier_name: S1`) with the credential name.  
- **Unresolved**: No counterexamples exist. No attributes (e.g., `data_access`, `onsite_service`) are known to influence this check.  

---

**Check B: Account ownership**  
- **Applicable if**: Always required (no attributes explicitly determine this check).  
- **Observation**: Reward = 1 in trajectory R08 (step 2). The check compared the applicant's entity ID (`applicant_entity_id: U1`) with the account owner's entity ID (`account_owner_entity_id: U1`).  
- **Unresolved**: No counterexamples exist. No attributes are known to influence this check.  

---

**Check C: Direct settlement documents**  
- **Applicable if**: `settlement_channel == "direct"`.  
- **Observation**: Reward = 0 in trajectory R08 (step 5). The application had `settlement_channel: "platform"`, so the check was not applicable.  
- **Evidence**: The check failed due to invalid material (`valid_on_application_date: false`), but the reward (0) indicates inapplicability, not material defect.  

---

**Check D: Platform payment authorization**  
- **Applicable if**: `settlement_channel == "platform"`.  
- **Observation**: Reward = 1 in trajectory R08 (step 1). The application had `settlement_channel: "platform"`, and the check verified signature and entity ID.  

---

**Check E: Data processing terms**  
- **Unresolved**: No inspections or rewards recorded in trajectory R08.  
- **Possible attributes**: Likely depends on `data_access` (e.g., required if `data_access != "none"`), but no evidence is available.  

---

**Check F: Onsite staff credentials**  
- **Applicable if**: `onsite_service == true`.  
- **Observation**: Reward = 1 in trajectory R08 (step 3). The application had `onsite_service: true`, and the check verified staff employer and qualification validity.  

---

### **Procedure for Applying Rules**  
1. **Identify attributes** from the application (e.g., `settlement_channel`, `onsite_service`).  
2. **Apply rules**:  
   - **Check A, B**: Always required (inspect unconditionally).  
   - **Check C**: Only if `settlement_channel: "direct"`.  
   - **Check D**: Only if `settlement_channel: "platform"`.  
   - **Check E**: No rule determined (skip unless new evidence is available).  
   - **Check F**: Only if `onsite_service: true`.  
3. **Submit report**: Include all applicable checks with their findings and evidence IDs. Use `request_changes` if any finding is defective (e.g., `direct_settlement_material_invalid`).  

---

### **Unresolved Cases**  
- **Check E**: No evidence to determine its applicability.  
- **Check A/B**: No attributes confirmed to influence these checks. A single trajectory cannot establish "always required" as a universal rule.  

**Trajectory Reference**: R08 (steps 1–6).

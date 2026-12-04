---
name: multi-select-pr05-r03
description: |
  Provisional Skill for Supplier Application Review
---

### Provisional Skill for Supplier Application Review

#### Applicability Rules (Based on Trajectory R03)
Each check is evaluated based on the **public attributes** of the application:  
- `settlement_region` (domestic/overseas)  
- `settlement_channel` (direct/platform)  
- `data_access` (none/anonymous/personal)  
- `onsite_service` (true/false)  
- `supplier_tier` (standard/premium)  

---

#### **Check A: Entity identity**  
- **Observation**: Applied in this case (reward = 1).  
- **Unresolved Condition**: No clear dependency on public attributes.  
- **Possibility**: May always apply or depend on `supplier_tier` (premium in this case).  
- **Untested**: Cannot confirm an "always" or "never" rule with limited data.  

---

#### **Check B: Account ownership**  
- **Observation**: Applied in this case (reward = 1).  
- **Dependency**: Likely triggered by `data_access = personal` (as in this case).  
- **Evidence**: Check B was required when `data_access` was personal.  

---

#### **Check C: Direct settlement documents**  
- **Observation**: Applied in this case (reward = 1).  
- **Dependency**: Required when `settlement_channel = direct` (as in this case).  
- **Evidence**: Direct settlement checks are mandatory for direct payment channels.  

---

#### **Check D: Platform payment authorization**  
- **Observation**: Not required (reward = 0).  
- **Dependency**: Likely required only when `settlement_channel = platform`.  
- **Evidence**: Not triggered in this case (`settlement_channel = direct`).  

---

#### **Check E: Data processing terms**  
- **Observation**: Applied in this case (reward = 1).  
- **Dependency**: Required when `data_access = personal` (as in this case).  
- **Evidence**: Data processing checks are mandatory for personal data access.  

---

#### **Check F: Onsite staff credentials**  
- **Observation**: Not required (reward = 0).  
- **Dependency**: Likely required only when `onsite_service = true`.  
- **Evidence**: Not triggered in this case (`onsite_service = false`).  

---

### Procedure for Applying the Rules  
1. **Inspect checks based on public attributes**:  
   - **Check C**: If `settlement_channel = direct`, inspect.  
   - **Check D**: If `settlement_channel = platform`, inspect.  
   - **Check B & E**: If `data_access = personal`, inspect.  
   - **Check F**: If `onsite_service = true`, inspect.  
   - **Check A**: Inspect (applicability unresolved; assume required unless evidence rules it out).  

2. **Submit Report**:  
   - Include all applicable checks (with findings and evidence IDs).  
   - Use `request_changes` if any finding is defective (e.g., `direct_settlement_material_invalid`).  

---

### Unresolved Cases  
- **Check A**: Applicability not determined by attributes; requires further data.  
- **Check B**: Confirmed for `data_access = personal`, but no other attribute dependencies tested.  

---

### Example Application (Trajectory R03)  
- **Checks Applied**: A, B, C, E (due to `data_access = personal` and `settlement_channel = direct`).  
- **Defect Found**: Check C failed (`valid_on_application_date = false`).  
- **Decision**: `request_changes` due to defective material.  

**Cited Trajectory**: R03 (steps 1–7).

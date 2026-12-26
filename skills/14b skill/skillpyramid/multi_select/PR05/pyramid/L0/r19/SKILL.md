---
name: multi-select-pr05-r19
description: |
  Provisional Skill for Supplier Application Review
---

### Provisional Skill for Supplier Application Review

#### **Applicability Rules**
Based on the trajectory **R19**, the following checks apply under specific conditions. These rules are inferred from the first successful inspection of each check and its reward. A single example does not establish an *always* or *never* rule, but the observed conditions suggest the following dependencies:

---

#### **Check A: Entity identity**
- **Observed Condition**: Applied in this case (reward = 1).  
- **Attributes**: No direct attribute link is evident (supplier name not a public attribute).  
- **Unresolved**: Cannot confirm if this check is always required or depends on attributes like `supplier_tier` or `data_access`.  
- **Action**: Perform this check for all applications until further evidence rules out its dependency on attributes.

---

#### **Check B: Account ownership**
- **Observed Condition**: Applied (reward = 1).  
- **Attributes**: `supplier_tier` = **premium**, `data_access` = **personal**.  
- **Possibility**: May apply when `supplier_tier` is **premium** and `data_access` is **personal**.  
- **Unresolved**: No other examples confirm this dependency.  
- **Action**: Inspect this check for applications with `supplier_tier` = **premium** and `data_access` = **personal**.

---

#### **Check C: Direct settlement documents**
- **Observed Condition**: Applied (reward = 1).  
- **Attribute**: `settlement_channel` = **direct**.  
- **Rule**: **Always applies** when `settlement_channel` is **direct**.  
- **Action**: Inspect this check for all applications with `settlement_channel` = **direct**.

---

#### **Check D: Platform payment authorization**
- **Observed Condition**: Not inspected in this case.  
- **Attribute**: `settlement_channel` = **direct** (not **platform**).  
- **Rule**: **Does not apply** when `settlement_channel` is **direct**.  
- **Unresolved**: Not tested in this case.  
- **Action**: Inspect this check only when `settlement_channel` = **platform**.

---

#### **Check E: Data processing terms**
- **Observed Condition**: Applied (reward = 1).  
- **Attribute**: `data_access` = **personal**.  
- **Rule**: **Always applies** when `data_access` is **personal**.  
- **Action**: Inspect this check for all applications with `data_access` = **personal**.

---

#### **Check F: Onsite staff credentials**
- **Observed Condition**: Applied (reward = 1).  
- **Attribute**: `onsite_service` = **true**.  
- **Rule**: **Always applies** when `onsite_service` is **true**.  
- **Action**: Inspect this check for all applications with `onsite_service` = **true**.

---

### **Procedure for Applying Rules**
1. **Identify attributes** of the current application (e.g., `settlement_channel`, `data_access`, `onsite_service`, `supplier_tier`).  
2. **Select checks** based on the above rules:  
   - **Always apply**: C (direct), E (personal data), F (onsite).  
   - **Conditional**: B (premium + personal data), D (platform).  
   - **Unresolved**: A (entity identity) — inspect for all applications.  
3. **Inspect** each applicable check using `inspect(application_id, check_id)`.  
4. **Submit report** with findings and evidence IDs. If any check has a **defective finding** (e.g., F’s `onsite_qualification_invalid`), set `decision` to `request_changes`.  

---

### **Example from R19**
- **Application ID**: `P1`  
- **Attributes**:  
  - `settlement_region`: overseas  
  - `settlement_channel`: direct  
  - `data_access`: personal  
  - `onsite_service`: true  
  - `supplier_tier`: premium  
- **Checks Performed**: A, B, C, E, F (all applicable).  
- **Decision**: `request_changes` (due to F’s defective finding).  

---

### **Unresolved Cases**
- **Check A**: No attribute dependency confirmed.  
- **Check B**: Dependency on `supplier_tier` and `data_access` is unverified.  
- **Check D**: Not tested in this case; assume inapplicable for `settlement_channel` = **direct**.  

Use this skill as a provisional guide and refine with additional trajectories.

---
name: multi-select-pr12-r01
description: |
  Provisional Skill for Supplier Application Review
---

### Provisional Skill for Supplier Application Review

#### **Applicability Rules for Checks**
Based on the single observed trajectory (R01), the following provisional rules are inferred. **Unresolved conditions** are noted where evidence is insufficient.

---

#### **Check A: Entity identity**
- **Observations**: No inspection or reward data in the provided trajectory.
- **Unresolved**: Cannot determine conditions for applicability. Requires further data.

---

#### **Check B: Account ownership**
- **Observations**: Applied in R01 (reward 1). The `onsite_service` attribute was `true` in the application.
- **Provisional Rule**: **Applies when `onsite_service` is `true`**.
- **Unresolved**: No counterexamples. Cannot confirm if `supplier_tier` or other attributes influence this.

---

#### **Check C: Direct settlement documents**
- **Observations**: Not inspected in R01. Application had `settlement_channel` = `platform`, not `direct`.
- **Provisional Rule**: **Applies when `settlement_channel` is `direct`**.
- **Unresolved**: No evidence for `settlement_region` or other attributes affecting this check.

---

#### **Check D: Platform payment authorization**
- **Observations**: Applied in R01 (reward 1). Application had `settlement_channel` = `platform`.
- **Provisional Rule**: **Applies when `settlement_channel` is `platform`**.
- **Confirmed**: Directly tied to the `settlement_channel` attribute in this case.

---

#### **Check E: Data processing terms**
- **Observations**: Applied in R01 (reward 1). Application had `data_access` = `anonymous`.
- **Provisional Rule**: **Applies when `data_access` is `anonymous` or `personal`**.
- **Unresolved**: No evidence for `supplier_tier` or other attributes influencing this.

---

#### **Check F: Onsite staff credentials**
- **Observations**: Not inspected in R01. Application had `onsite_service` = `true`.
- **Provisional Rule**: **Applies when `onsite_service` is `true`**.
- **Unresolved**: No evidence to confirm or refute this rule.

---

### **Procedure for Applying Rules**
1. **Check Attributes**: For the current application, evaluate the five public attributes (`settlement_region`, `settlement_channel`, `data_access`, `onsite_service`, `supplier_tier`).
2. **Apply Rules**:
   - **Check B**: If `onsite_service` is `true`, inspect.
   - **Check D**: If `settlement_channel` is `platform`, inspect.
   - **Check E**: If `data_access` is `anonymous` or `personal`, inspect.
   - **Check F**: If `onsite_service` is `true`, inspect.
   - **Check C**: If `settlement_channel` is `direct`, inspect.
   - **Check A**: No rule inferred; skip unless further data is available.
3. **Submit Report**: Include only checks with applicable findings. Use `approve` unless a defective finding is observed (e.g., inconsistent entity IDs, missing terms).

---

### **Unresolved Cases**
- **Check A** and **Check C** lack evidence to confirm their rules.
- **Check B** and **Check F** are provisionally tied to `onsite_service` but require more data to validate.
- **Check E** may depend on `data_access` but needs confirmation across other applications.

---

### **Example Application**
For an application with:
- `settlement_channel` = `platform`
- `data_access` = `anonymous`
- `onsite_service` = `true`

**Required Checks**: B, D, E, F.  
**Optional Checks**: A, C (unless attributes change).

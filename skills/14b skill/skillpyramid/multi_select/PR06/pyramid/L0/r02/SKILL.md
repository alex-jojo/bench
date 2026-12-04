---
name: multi-select-pr06-r02
description: |
  Provisional Skill for Supplier Application Review
---

### Provisional Skill for Supplier Application Review

#### **Applicability Rules**
Based on the trajectory `R02` (application `P1`) and its inspection outcomes, the following provisional rules are inferred for each check. Unresolved conditions are noted where evidence is insufficient.

---

#### **Check A: Entity identity**
- **Observation**: Applicable (reward = 1) in this case.
- **Attributes**: No clear dependency on the five public attributes (settlement_region, settlement_channel, data_access, onsite_service, supplier_tier) is resolved. The check was applicable even with `data_access: none`.
- **Unresolved**: Cannot determine if this check is always required or depends on specific attributes. Further data needed.

---

#### **Check B: Account ownership**
- **Observation**: Applicable (reward = 1) in this case.
- **Attributes**: No dependency on the five public attributes is resolved. The check was applicable with `supplier_tier: premium` and `onsite_service: true`.
- **Unresolved**: Cannot determine if this check is always required or depends on specific attributes. Further data needed.

---

#### **Check C: Direct settlement documents**
- **Observation**: Inapplicable (reward = 0) in this case.
- **Attributes**: **Settlement_channel** is the key factor. This check applies **only when `settlement_channel: direct`**.
  - In this case, `settlement_channel: platform` → check not required.
- **Confirmed**: Applicability is determined solely by `settlement_channel`.

---

#### **Check D: Platform payment authorization**
- **Observation**: Applicable (reward = 1) in this case.
- **Attributes**: **Settlement_channel** is the key factor. This check applies **only when `settlement_channel: platform`**.
  - In this case, `settlement_channel: platform` → check required.
- **Confirmed**: Applicability is determined solely by `settlement_channel`.

---

#### **Check E: Data processing terms**
- **Observation**: Inapplicable (reward = 0) in this case.
- **Attributes**: **Data_access** is the key factor. This check applies **only when `data_access: anonymous` or `data_access: personal`**.
  - In this case, `data_access: none` → check not required.
- **Confirmed**: Applicability is determined solely by `data_access`.

---

#### **Check F: Onsite staff credentials**
- **Observation**: Applicable (reward = 1) in this case.
- **Attributes**: **Onsite_service** is the key factor. This check applies **only when `onsite_service: true`**.
  - In this case, `onsite_service: true` → check required.
- **Confirmed**: Applicability is determined solely by `onsite_service`.

---

### **Procedure for Applying Rules**
1. **Check C and D**:
   - If `settlement_channel: direct`, inspect **C**.
   - If `settlement_channel: platform`, inspect **D**.
   - These checks are mutually exclusive based on `settlement_channel`.

2. **Check E**:
   - If `data_access: anonymous` or `data_access: personal`, inspect **E**.
   - If `data_access: none`, skip **E**.

3. **Check F**:
   - If `onsite_service: true`, inspect **F**.
   - If `onsite_service: false`, skip **F**.

4. **Checks A and B**:
   - **No resolved conditions**. Inspect **A** and **B** in all cases until further evidence is available.

---

### **Report Submission**
- Include all applicable checks (C, D, E, F based on attributes; A and B tentatively included).
- Use findings and evidence IDs from inspections.
- **Decision**:
  - `approve` if all applicable checks are consistent.
  - `request_changes` if any applicable check is defective (e.g., inconsistent findings).

---

### **Unresolved Cases**
- **Checks A and B**: No attribute-based rule can be inferred from this single trajectory. Further data is required to determine their applicability conditions.

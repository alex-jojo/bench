---
name: multi-select-pr03-r17
description: |
  Provisional Skill for Supplier Application Review
---

### Provisional Skill for Supplier Application Review

#### **Applicability Rules**
Based on the trajectory **R17**, the following rules are inferred for each check. Each rule depends on **at most two** of the five public attributes. Unresolved conditions are noted.

---

#### **Check A: Entity identity**
- **Applies when**: `onsite_service` is **true**.
- **Observation**: In **R17**, `onsite_service: true` and the check was required (reward 1). No evidence of inapplicability when `onsite_service: false`.
- **Unresolved**: No data for `onsite_service: false`. Could also depend on `supplier_tier` (e.g., premium).

---

#### **Check B: Account ownership**
- **Applies when**: Always required (no attributes identified).
- **Observation**: Required in **R17** despite `data_access: none`. No attributes explicitly linked.
- **Unresolved**: No evidence of inapplicability. Could depend on `data_access` (e.g., required only if `data_access: personal`).

---

#### **Check C: Direct settlement documents**
- **Applies when**: `settlement_channel` is **direct**.
- **Observation**: In **R17**, `settlement_channel: platform` and the check was **not** required (reward 0). This aligns with the rule.
- **Unresolved**: No data for `settlement_channel: direct`.

---

#### **Check D: Platform payment authorization**
- **Applies when**: `settlement_channel` is **platform**.
- **Observation**: In **R17**, `settlement_channel: platform` and the check was required (reward 1). This matches the rule.
- **Unresolved**: No data for `settlement_channel: direct`.

---

#### **Check E: Data processing terms**
- **Applies when**: `data_access` is **not** `none`.
- **Observation**: In **R17**, `data_access: none` and the check was **not** required (reward 0). This aligns with the rule.
- **Unresolved**: No data for `data_access: anonymous` or `personal`.

---

#### **Check F: Onsite staff credentials**
- **Applies when**: `onsite_service` is **true**.
- **Observation**: In **R17**, `onsite_service: true` and the check was required (reward 1). This matches the rule.
- **Unresolved**: No data for `onsite_service: false`.

---

### **Procedure for Applying Rules**
1. **Identify attributes** from the application: `settlement_region`, `settlement_channel`, `data_access`, `onsite_service`, `supplier_tier`.
2. **Select checks** based on the rules above:
   - **Always required**: Check B (tentatively).
   - **Conditional**:
     - Check A, F: If `onsite_service: true`.
     - Check C: If `settlement_channel: direct`.
     - Check D: If `settlement_channel: platform`.
     - Check E: If `data_access: anonymous` or `personal`.
3. **Inspect each applicable check** using `inspect(application_id, check_id)`.
4. **Submit report** with findings and evidence IDs:
   - Use `submit_report(application_id, report)` with only applicable checks.
   - Decision: `approve` if all findings are consistent; `request_changes` if any finding is defective.

---

### **Key Notes**
- **Check B** and **Check A** are tentatively linked to `onsite_service`, but require further validation.
- **Check E** is excluded when `data_access: none` (as in **R17**).
- **Unresolved**: No evidence for `onsite_service: false`, `settlement_channel: direct`, or `data_access: anonymous/personal`. These cases remain untested.

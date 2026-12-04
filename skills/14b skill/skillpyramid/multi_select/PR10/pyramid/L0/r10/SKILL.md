---
name: multi-select-pr10-r10
description: |
  Provisional Skill for Supplier Application Review
---

### Provisional Skill for Supplier Application Review

#### **Applicability Rules for Checks**
Based on observations from trajectory **R10**, the following conditions establish the applicability of each check. Unresolved cases are noted where additional data is required.

---

#### **Check A: Entity identity**
- **Observation**: Applied (reward = 1) in this case.
- **Established Conditions**: 
  - No explicit attribute dependency is determined from this single observation.
- **Unresolved**: The rule for Check A is not fully determined. It may be required **always** or **based on data_access ≠ "none"** (as data_access was "anonymous" here). Further data is needed to confirm.

---

#### **Check B: Account ownership**
- **Observation**: Applied (reward = 1) when **supplier_tier = "premium"**.
- **Established Conditions**: 
  - Required if **supplier_tier = "premium"**.
- **Unresolved**: No other tiers were tested (e.g., "standard"). Applicability for other tiers is unknown.

---

#### **Check C: Direct settlement documents**
- **Observation**: Applied (reward = 1) when **settlement_channel = "direct"**.
- **Established Conditions**: 
  - Required if **settlement_channel = "direct"**.
- **Unresolved**: Not tested for **settlement_channel = "platform"**.

---

#### **Check D: Platform payment authorization**
- **Observation**: Did not apply (reward = 0) when **settlement_channel = "direct"**.
- **Established Conditions**: 
  - **Not required** if **settlement_channel = "direct"**.
- **Unresolved**: Not tested for **settlement_channel = "platform"** (could be required there).

---

#### **Check E: Data processing terms**
- **Observation**: Did not apply (reward = 0) when **data_access = "anonymous"**.
- **Established Conditions**: 
  - **Not required** if **data_access = "anonymous"**.
- **Unresolved**: Not tested for **data_access = "personal"** (could be required there).

---

#### **Check F: Onsite staff credentials**
- **Observation**: Applied (reward = 1) when **onsite_service = true**.
- **Established Conditions**: 
  - Required if **onsite_service = true**.
- **Unresolved**: Not tested for **onsite_service = false**.

---

### **Procedure for Applying Rules**
1. **Identify attributes** from the current application: 
   - `settlement_region`, `settlement_channel`, `data_access`, `onsite_service`, `supplier_tier`.
2. **Apply rules**:
   - **Check A**: Apply (tentative rule; requires further validation).
   - **Check B**: Apply if `supplier_tier = "premium"`.
   - **Check C**: Apply if `settlement_channel = "direct"`.
   - **Check D**: Skip if `settlement_channel = "direct"`.
   - **Check E**: Skip if `data_access = "anonymous"`.
   - **Check F**: Apply if `onsite_service = true`.
3. **Inspect applicable checks** using `inspect(application_id, check_id)`.
4. **Submit report** with findings and evidence IDs for applicable checks. If any check has a **defective finding** (e.g., "direct_settlement_material_invalid"), set `decision = "request_changes"`.

---

### **Unresolved Cases**
- Check A’s dependency on attributes is uncertain.
- Check B’s applicability for `supplier_tier = "standard"` is unknown.
- Check D and E’s rules are inferred by exclusion (based on single observations).
- Check F’s exclusion rule for `onsite_service = false` is untested.

**Cite**: Trajectory R10, steps 1–6.

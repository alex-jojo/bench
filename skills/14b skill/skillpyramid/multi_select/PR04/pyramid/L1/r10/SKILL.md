---
name: multi-select-pr04-r10
description: |
  Provisional Skill for Supplier Application Review
---

### Provisional Skill for Supplier Application Review

**Applicability Rules for Checks (Based on Trajectory R10):**

#### **Check A: Entity Identity**
- **Observations**: Applicable (reward=1) when `data_access` is **anonymous** (as in R10).
- **Hypothesis**: Required when `data_access` is **not "none"** (i.e., anonymous or personal).  
- **Unresolved**: No other examples to confirm dependency on `data_access` or other attributes.

#### **Check B: Account Ownership**
- **Observations**: Applicable (reward=1) when `data_access` is **anonymous** and `supplier_tier` is **standard** (as in R10).  
- **Hypothesis**: Required when `data_access` is **not "none"** and `supplier_tier` is **standard**.  
- **Unresolved**: No evidence for other combinations (e.g., premium tier, personal data access).

#### **Check C: Direct Settlement Documents**
- **Observations**: Inapplicable (reward=0) when `settlement_channel` is **platform** (as in R10).  
- **Rule**: Required **only when** `settlement_channel` is **direct**.  
- **Confirmed**: Settlement channel directly determines applicability.

#### **Check D: Platform Payment Authorization**
- **Observations**: Inapplicable (reward=0) when `settlement_region` is **domestic** and `settlement_channel` is **platform** (as in R10).  
- **Hypothesis**: Required when `settlement_channel` is **platform** **and** `settlement_region` is **overseas**.  
- **Unresolved**: No examples for overseas settlement region to confirm.

#### **Check E: Data Processing Terms**
- **Observations**: Applicable (reward=1) when `data_access` is **anonymous** (as in R10).  
- **Rule**: Required when `data_access` is **not "none"** (i.e., anonymous or personal).  
- **Confirmed**: Direct dependency on `data_access`.

#### **Check F: Onsite Staff Credentials**
- **Observations**: Inapplicable (reward=0) when `onsite_service` is **false** (as in R10).  
- **Rule**: Required **only when** `onsite_service` is **true**.  
- **Confirmed**: Direct dependency on `onsite_service`.

---

### **Procedure for Applying Rules**
1. **Identify attributes** of the application: `settlement_region`, `settlement_channel`, `data_access`, `onsite_service`, `supplier_tier`.
2. **Determine applicable checks** using [reuse skill: determine-check-applicability-based-on-attributes | when: before inspecting checks | provides: check ID list].
3. **Inspect** each applicable check using the `inspect` tool, recording `finding` and `evidence_id`.
4. **Submit report** with all applicable checks and their findings. Use `approve` if all findings are consistent; `request_changes` if any finding is defective.

---

### **Unresolved Cases**
- **Check A & B**: Dependency on `data_access` and `supplier_tier` is inferred from one example; more data needed.
- **Check D**: Hypothesized rule (platform + overseas) not confirmed due to lack of overseas examples.
- **Check B**: No evidence for `supplier_tier = premium` or `data_access = personal`.

---

### **Example Application**
For an application with:
- `settlement_channel = direct` → **Check C** is required.
- `data_access = personal` → **Check E** is required.
- `onsite_service = true` → **Check F** is required.

**Report**: Include checks C, E, F (if applicable), and submit with findings.

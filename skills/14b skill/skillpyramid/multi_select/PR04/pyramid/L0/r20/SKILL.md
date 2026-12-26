---
name: multi-select-pr04-r20
description: |
  Provisional Skill for Supplier Application Review
---

### Provisional Skill for Supplier Application Review

#### **Applicability Rules for Checks**
Based on the observed trajectory **R20** and the policy constraints, the following provisional rules are derived. Each rule is grounded in the first successful inspection and its reward, while acknowledging unresolved conditions due to limited data.

---

#### **Check A: Entity identity**
- **Applicable when**: Always required (no public attribute dependency observed).
- **Observation**: Applied (reward 1) in **R20**. The check was included in the report.  
- **Unresolved**: No counterexamples or attribute dependencies identified. Requires further validation.

---

#### **Check B: Account ownership**
- **Applicable when**: Supplier tier is **premium**.
- **Observation**: Applied (reward 1) in **R20** (supplier_tier = premium).  
- **Unresolved**: No data confirms this rule applies to other tiers. Cannot confirm if it is required for **standard** tier.

---

#### **Check C: Direct settlement documents**
- **Applicable when**: `settlement_channel = direct` **AND** `settlement_region = overseas`.
- **Observation**: Not applied (reward 0) in **R20** (settlement_region = domestic).  
- **Unresolved**: No evidence confirms applicability for `overseas` region. Requires further data.

---

#### **Check D: Platform payment authorization**
- **Applicable when**: `settlement_channel = platform`.
- **Observation**: Not applied (reward 0) in **R20** (settlement_channel = direct).  
- **Unresolved**: No data confirms applicability for `platform` channel. Requires further validation.

---

#### **Check E: Data processing terms**
- **Applicable when**: `data_access` is **not** `none` (i.e., `anonymous` or `personal`).
- **Observation**: Applied (reward 1) in **R20** (data_access = anonymous).  
- **Unresolved**: No evidence confirms behavior for `data_access = personal`. Rule is plausible but untested.

---

#### **Check F: Onsite staff credentials**
- **Applicable when**: `onsite_service = true`.
- **Observation**: Applied (reward 1) in **R20** (onsite_service = true).  
- **Unresolved**: The check was **not included in the report** despite being applied (reward 1). This contradicts the policy, suggesting either an error in the example or an unobserved rule (e.g., check may only apply if `data_access = personal`).

---

### **Procedure for Applying Rules**
1. **Inspect checks based on public attributes**:
   - Use the rules above to determine which checks apply.
   - Example: If `onsite_service = true`, inspect **Check F**.

2. **Submit report**:
   - Include **only applicable checks** (those with reward 1 or required by rule).
   - If any check has a **defective finding** (e.g., `data_terms_missing`), submit **request_changes**.

3. **Handle unresolved conditions**:
   - For checks with unresolved conditions (e.g., Check B for `standard` tier), defer to further data or note as **untested**.

---

### **Key Observations**
- **Check F** was applied (reward 1) but omitted from the report in **R20**, which violates the policy. This discrepancy requires further investigation.
- **Check B** and **Check E** show clear dependencies on `supplier_tier` and `data_access`, respectively.
- **Check C** and **Check D** are conditionally required based on `settlement_region` and `settlement_channel`.

---

### **Example Application**
For a new application with:
- `settlement_region = overseas`
- `settlement_channel = direct`
- `data_access = personal`
- `onsite_service = true`
- `supplier_tier = standard`

**Applicable checks**:
- **Check C** (direct + overseas).
- **Check E** (data_access = personal).
- **Check F** (onsite_service = true).
- **Check B** (untested for `standard` tier; **not included**).

**Report**: Include checks **C**, **E**, **F**. If any finding is defective, submit **request_changes**.

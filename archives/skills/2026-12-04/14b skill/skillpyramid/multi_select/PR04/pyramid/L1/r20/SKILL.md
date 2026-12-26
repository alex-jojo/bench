---
name: multi-select-pr04-r20
description: |
  Provisional Skill for Supplier Application Review
---

### Provisional Skill for Supplier Application Review

#### **Applicability Rules (Based on Trajectory R20)**

| **Check** | **Applicable Conditions** | **Observations** | **Unresolved Cases** |
|----------|---------------------------|------------------|----------------------|
| **A (Entity identity)** | Likely always required (no attributes directly tied to this check in the policy). | Applied in this case (reward 1). | No attributes explicitly link to this check; requires more data. |
| **B (Account ownership)** | Possibly required when `supplier_tier` is **premium**. | Applied in this case (reward 1). | No other examples to confirm dependency on `supplier_tier`. |
| **C (Direct settlement documents)** | **Not** required when `settlement_region` is **domestic** and `settlement_channel` is **direct**. | Reward 0 for this case. | Unclear if required for overseas settlements. |
| **D (Platform payment authorization)** | Required when `settlement_channel` is **platform**. | Not applicable here (`settlement_channel` is **direct**, reward 0). | Confirmed by absence of reward in this case. |
| **E (Data processing terms)** | Required when `data_access` is **anonymous** or **personal**. | Applied here (`data_access` is **anonymous**, reward 1). | No evidence of inapplicability for `data_access` = **none**. |
| **F (Onsite staff credentials)** | Required when `onsite_service` is **true**. | Applied here (`onsite_service` is **true**, reward 1). | Confirmed by presence of `onsite_service` = **true**. |

---

#### **Procedure for Applying Rules**

1. **Determine Applicable Checks**:  
   [reuse skill: determine-check-applicability-based-on-attributes | when: before inspecting checks | provides: list of applicable checks]  
   Use this skill to evaluate the application's public attributes (settlement_channel, data_access, onsite_service, supplier_tier, settlement_region) and determine which checks are required.

2. **Inspect Applicable Checks**:  
   For each check identified in step 1, call `inspect(application_id, check_id)` to verify compliance and collect findings and evidence IDs.

3. **Submit Report**:  
   Include only the checks identified as applicable in step 1. Use findings and evidence IDs from inspections. If any applicable check has a defective finding, submit `request_changes`. Complete all applicable checks even if a defect is found.

---

#### **Report Submission**

- Include **only applicable checks** (as determined by the reuse skill).
- Use **findings** and **evidence IDs** from inspections.
- If **any applicable check** has a **defective finding** (e.g., E had `data_terms_missing`), submit **`request_changes`**.
- Even if a defect is found, complete **all applicable checks** before submission.

---

#### **Unresolved Cases**

- **Check A**: No attribute dependency confirmed; requires more examples.
- **Check B**: Dependency on `supplier_tier` is speculative; requires additional data.
- **Check C**: No evidence for overseas settlements; cannot rule out applicability.
- **Check E**: No evidence for `data_access` = **none**; cannot confirm inapplicability.

---

#### **Citations**

- Trajectory R20, steps 1–7: Observations for checks A, B, C, D, E, F.
- Reward values and findings from `inspect` calls guide applicability.

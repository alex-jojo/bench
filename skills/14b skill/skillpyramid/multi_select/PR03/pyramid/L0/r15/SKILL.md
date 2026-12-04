---
name: multi-select-pr03-r15
description: |
  Provisional Skill for Supplier Review Checks
---

### Provisional Skill for Supplier Review Checks

#### Applicability Rules (Inferred from Trajectory R15)

| **Check** | **Applicability Condition** | **Observation Evidence** | **Unresolved Cases** |
|----------|-----------------------------|--------------------------|----------------------|
| **A: Entity identity** | Always required? (Reward=1 in this case) | Applicant name matched credential name. | No attribute explicitly tied; requires more data to confirm. |
| **B: Account ownership** | Required when applicant's entity ID matches account owner's? | Applicant and account owner had same entity ID (U1). | Unclear if this is a rule or a material fact. |
| **C: Direct settlement documents** | Required when `settlement_channel` is **direct** | `settlement_channel: direct` → reward=1. | Confirmed rule: **settlement_channel=direct** → applicable. |
| **D: Platform payment authorization** | Required when `settlement_channel` is **platform** | `settlement_channel: direct` → reward=0 (inapplicable). | Confirmed rule: **settlement_channel=platform** → applicable. |
| **E: Data processing terms** | Required when `data_access` is **personal** | `data_access: personal` → reward=1. | Confirmed rule: **data_access=personal** → applicable. |
| **F: Onsite staff credentials** | Required when `onsite_service` is **true** | `onsite_service: true` → reward=1. | Confirmed rule: **onsite_service=true** → applicable. |

---

#### Procedure for Applying Rules

1. **Identify Public Attributes**: Extract `settlement_region`, `settlement_channel`, `data_access`, `onsite_service`, and `supplier_tier` from the application profile.
2. **Map Checks to Conditions**:
   - **Check C**: Inspect if `settlement_channel` is **direct**.
   - **Check D**: Inspect if `settlement_channel` is **platform**.
   - **Check E**: Inspect if `data_access` is **personal**.
   - **Check F**: Inspect if `onsite_service` is **true**.
   - **Check A**: Always inspect (requires confirmation with more data).
   - **Check B**: Inspect if applicant entity ID matches account owner (requires further validation).
3. **Submit Report**:
   - Include only checks with confirmed applicability (e.g., C, D, E, F based on attributes).
   - Use findings and evidence IDs from inspections.
   - Decision: **approve** if all applicable checks are consistent; **request_changes** if any finding is defective.

---

#### Key Inferences from R15
- **Confirmed Rules**:
  - `settlement_channel=direct` → **Check C** required.
  - `settlement_channel=platform` → **Check D** required.
  - `data_access=personal` → **Check E** required.
  - `onsite_service=true` → **Check F** required.
- **Unresolved**:
  - **Check A** and **Check B** lack explicit attribute triggers; their applicability may depend on other factors (e.g., name matching, entity ID alignment).

---

#### Notes
- **Check D** was inapplicable in R15 (`settlement_channel=direct`), confirming it is only required for **platform**.
- A single example (R15) cannot confirm **always/never** rules for **A** or **B**; further trajectories are needed.

---
name: multi-select-pr08-r01
description: |
  Provisional Skill for Supplier Application Review
---

### Provisional Skill for Supplier Application Review

#### Applicability Rules for Each Check

| **Check** | **Applicability Conditions** | **Evidence from R01** |
|----------|-------------------------------|------------------------|
| **A: Entity identity** | **Always required** (no attributes identified in this example; reward=1 applied regardless of attributes). | Applied in R01 (reward=1), but no public attribute directly linked. |
| **B: Account ownership** | **Required when `data_access` is `personal`**. | In R01, `data_access=personal` and check B was applied (reward=1). |
| **C: Direct settlement documents** | **Required when `settlement_channel` is `direct`**. | In R01, `settlement_channel=direct` and check C was applied (reward=1). |
| **D: Platform payment authorization** | **Required when `settlement_channel` is `platform`**. | In R01, `settlement_channel=direct` and check D was applied (reward=0, indicating inapplicability). |
| **E: Data processing terms** | **Required when `data_access` is `personal`**. | In R01, `data_access=personal` and check E was applied (reward=1). |
| **F: Onsite staff credentials** | **Required when `onsite_service` is `true`**. | In R01, `onsite_service=false` and check F was applied (reward=0, indicating inapplicability). |

---

#### Key Observations

- **Check A** is applied in this example (reward=1) but **no public attribute** is clearly linked. This may indicate a **fixed requirement** or a dependency on an unobserved attribute (e.g., `supplier_tier`). Further data is needed to resolve this.
- **Check B and E** are both required when `data_access=personal` (R01: reward=1 for both). This suggests a shared dependency on `data_access`.
- **Check C and D** are mutually exclusive based on `settlement_channel`: C applies for `direct`, D for `platform`.
- **Check F** is inapplicable when `onsite_service=false` (R01: reward=0). This implies it applies only when `onsite_service=true`.

---

#### Unresolved Cases

- **Check A** lacks a clear attribute dependency. The reward=1 in R01 does not conclusively establish a rule (e.g., `supplier_tier=premium` or always required).
- **Check B** may depend on `data_access` and another attribute (e.g., `supplier_tier`), but no evidence exists to confirm this.

---

#### Procedure for Applying Rules

1. **Check A**: Always include in the report unless new data contradicts this.
2. **Check B**: Apply if `data_access=personal`.
3. **Check C**: Apply if `settlement_channel=direct`.
4. **Check D**: Apply if `settlement_channel=platform`.
5. **Check E**: Apply if `data_access=personal`.
6. **Check F**: Apply if `onsite_service=true`.

**Report Decision**:
- If any check (e.g., C in R01) returns a **defective finding** (e.g., `direct_settlement_material_invalid`), submit `request_changes`.
- If all applicable checks are consistent, submit `approve`.

---

#### Example from R01

- **Checks Applied**: A (reward=1), B (reward=1), C (reward=1), E (reward=1).
- **Defective Finding**: C (`direct_settlement_material_invalid`) → Decision: `request_changes`.
- **Unapplied Checks**: D (reward=0), F (reward=0).

---

#### Notes

- A **zero reward** (e.g., D in R01) does **not** rule out a check unless it is the **first valid inspection** for that check on the application.
- **Check A** remains unresolved in terms of attribute dependency. This must be clarified with additional data.

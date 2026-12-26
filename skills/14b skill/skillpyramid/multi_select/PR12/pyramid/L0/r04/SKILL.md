---
name: multi-select-pr12-r04
description: |
  Provisional Skill for Supplier Application Review
---

### Provisional Skill for Supplier Application Review

#### **Applicability Rules**
Each check applies based on **public attributes** (not material quality or action order). Rules inferred from trajectory **R04** (application `P1` with attributes: `settlement_region=domestic`, `settlement_channel=direct`, `data_access=personal`, `onsite_service=false`, `supplier_tier=premium`):

| **Check**              | **Applicability Condition**                                                                 | **Evidence from R04**                                                                 |
|------------------------|---------------------------------------------------------------------------------------------|---------------------------------------------------------------------------------------|
| **A: Entity identity** | Required when `data_access=personal`.                                                       | Reward=1 for A (applicable).                                                        |
| **B: Account ownership** | Required when `data_access=personal`.                                                       | Reward=1 for B (applicable).                                                        |
| **C: Direct settlement documents** | Required when `settlement_channel=direct`.                                                | Reward=1 for C (applicable).                                                        |
| **D: Platform payment authorization** | Required when `settlement_channel=platform`.                                             | Reward=0 for D (inapplicable, `settlement_channel=direct`).                         |
| **E: Data processing terms** | Required when `data_access=personal`.                                                       | Reward=1 for E (applicable).                                                        |
| **F: Onsite staff credentials** | Required when `onsite_service=true`.                                                        | Reward=0 for F (inapplicable, `onsite_service=false`).                               |

---

#### **Unresolved Cases**
- **Check A/B/E**: All three checks depend on `data_access=personal` in this case. However, the policy allows up to **two attributes** per check. Further data is needed to confirm if `supplier_tier` or other attributes influence these checks.
- **Check F**: `onsite_service=false` made it inapplicable, but no other examples exist to confirm if `onsite_service=true` would trigger it.
- **Check D**: Only one example (`settlement_channel=direct`) shows inapplicability. No evidence for `platform` yet.

---

#### **Procedure for New Applications**
1. **Inspect checks based on attributes**:
   - If `settlement_channel=direct`, inspect **C**.
   - If `settlement_channel=platform`, inspect **D**.
   - If `data_access=personal`, inspect **A, B, E**.
   - If `onsite_service=true`, inspect **F**.
2. **Submit report**:
   - Include only checks with `reward=1` (applicable) from the first valid inspection.
   - If any applicable check has a **defective finding** (e.g., `account_owner_mismatch`), set `decision=request_changes`.
   - Example from R04: Checks **A, E** were consistent, but **B** had a mismatch → `request_changes`.

---

#### **Key Constraints**
- **No assumption**: A check's name (e.g., "Platform payment authorization") does not imply it is required for `settlement_channel=platform` unless confirmed by evidence.
- **No generalization**: A single example (R04) cannot confirm "always" or "never" rules. For instance, **A/B/E** might depend on other attributes not tested here.
- **Preserve alternatives**: If `data_access=personal` and `supplier_tier=standard`, it is unknown whether **A/B/E** still apply. Further data is needed.

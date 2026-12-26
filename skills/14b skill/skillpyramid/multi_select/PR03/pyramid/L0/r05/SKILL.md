---
name: multi-select-pr03-r05
description: |
  Provisional Skill for Supplier Application Review
---

### Provisional Skill for Supplier Application Review

#### **Applicability Rules**
Based on the observed trajectory **R05** and the attributes in the application **P1**, the following rules govern check applicability:

| Check | Applicability Condition | Evidence from R05 |
|------|-------------------------|-------------------|
| **A: Entity identity** | Always required (no attribute dependency observed). | Inspected in R05 despite no explicit attribute link. |
| **B: Account ownership** | Required when `onsite_service` is `true`. | Observed in R05 where `onsite_service: true`. |
| **C: Direct settlement documents** | Required when `settlement_channel` is `direct`. | Not inspected in R05 (channel was `platform`). |
| **D: Platform payment authorization** | Required when `settlement_channel` is `platform`. | Inspected in R05 where `settlement_channel: platform`. |
| **E: Data processing terms** | Required when `data_access` is `personal`. | Inspected in R05 where `data_access: personal`. |
| **F: Onsite staff credentials** | Required when `onsite_service` is `true`. | Inspected in R05 where `onsite_service: true`. |

---

#### **Observations and Resolved Conditions**
- **Check A** was applied without clear attribute linkage. No counterexamples exist to rule out always being required.
- **Check B** and **F** both depend on `onsite_service: true`. This may reflect a policy requiring identity/ownership checks for on-site services.
- **Check D** and **E** align with channel/data access attributes. No conflicting evidence.
- **Check C** remains untested in this trajectory; its condition (`settlement_channel: direct`) is not confirmed.

---

#### **Unresolved Cases**
- **Check A** lacks attribute-based conditions. No evidence rules out always being required.
- **Check B**’s dependency on `onsite_service` is inferred from R05 but requires validation with other applications.

---

#### **Procedure for Future Applications**
1. **Inspect checks** based on the above rules:
   - If `onsite_service: true`, inspect **B** and **F**.
   - If `settlement_channel: platform`, inspect **D**.
   - If `data_access: personal`, inspect **E**.
   - Always inspect **A**.
   - Skip **C** unless `settlement_channel: direct`.
2. **Submit a report** including only applicable checks with their findings and evidence IDs.
3. **Decision**:
   - Use `request_changes` if any finding is defective (e.g., **B** in R05).
   - Use `approve` if all applicable checks are consistent.

---

#### **Citations**
- **R05** (Trajectory ID): 
  - Step 1: Check **E** applied with `data_access: personal` (reward 1).
  - Step 2: Check **B** applied with `onsite_service: true` (reward 1).
  - Step 3: Check **F** applied with `onsite_service: true` (reward 1).
  - Step 4: Check **D** applied with `settlement_channel: platform` (reward 1).
  - Step 5: Check **A** applied (no attribute link, reward 1).

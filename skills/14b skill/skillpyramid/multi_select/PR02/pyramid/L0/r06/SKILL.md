---
name: multi-select-pr02-r06
description: |
  Provisional Skill for Supplier Application Review
---

### Provisional Skill for Supplier Application Review

#### **Applicability Rules (Inferred from Trajectory R06)**
1. **Check F (Onsite Staff Credentials)**  
   - **Applies when**: `onsite_service` is **true**.  
   - **Observation**: In R06, `onsite_service: true` triggered Check F, which verified staff credentials (employer match and valid qualification).  
   - **Unresolved**: No evidence yet for cases where `onsite_service: false`. Could Check F still apply under other conditions? (Unconfirmed.)

2. **Check B (Account Ownership)**  
   - **Applies when**: Unclear. In R06, `data_access: anonymous` and `supplier_tier: premium` were present, but no direct link to Check B’s requirement.  
   - **Observation**: Check B was inspected and rewarded (1) despite no clear attribute trigger.  
   - **Unresolved**: No evidence yet for conditions where Check B is inapplicable. Could it be universally required? (Unconfirmed.)

3. **Check A (Entity Identity)**  
   - **Applies when**: Unclear. In R06, `settlement_region: domestic` and `supplier_tier: premium` were present, but no direct link to Check A’s requirement.  
   - **Observation**: Check A was inspected and rewarded (1), but no attributes explicitly tied to its applicability.  
   - **Unresolved**: No evidence yet for conditions where Check A is inapplicable. Could it be universally required? (Unconfirmed.)

4. **Checks C, D, E**  
   - **No evidence** in R06 for applicability. No attributes (e.g., `settlement_channel`, `data_access`, or `supplier_tier`) were tested for these checks.  
   - **Unresolved**: Their conditions remain unknown. Could they depend on combinations like `settlement_channel: platform` or `data_access: personal`? (Unconfirmed.)

---

#### **Procedure for Applying Rules**
1. **Inspect Check F** if `onsite_service: true` (confirmed in R06).  
2. **Inspect Checks A and B** if no other attributes rule them out (current evidence insufficient to exclude them).  
3. **Skip Checks C, D, E** unless attributes like `settlement_channel: platform`, `data_access: personal`, or `supplier_tier: standard` are present (untested in R06).  
4. **Submit Report**: Include all applicable checks (with findings and evidence IDs) and decide `request_changes` if any finding is defective (e.g., Check B’s `account_owner_mismatch` in R06).

---

#### **Key Notes**
- **Ruled Out**: No evidence suggests Check F is inapplicable when `onsite_service: true`.  
- **Untested Possibilities**:  
  - Check A/B may depend on attributes not observed (e.g., `settlement_region`, `supplier_tier`).  
  - Checks C/D/E may depend on `settlement_channel`, `data_access`, or `supplier_tier` combinations.  
- **Preserve Alternatives**: Rules inferred here are provisional. Additional trajectories are needed to confirm or refute dependencies.  

**Cited Trajectory**: R06 (steps 1–4).

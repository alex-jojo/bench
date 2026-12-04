---
name: multi-select-pr05-r12
description: |
  Provisional Skill for Supplier Application Review
---

### Provisional Skill for Supplier Application Review

#### **Applicability Rules**
Each check's applicability is determined by the following conditions, inferred from **trajectory R12** (application `P1` with attributes: `settlement_region=overseas`, `settlement_channel=platform`, `data_access=personal`, `onsite_service=false`, `supplier_tier=standard`):

1. **Check A (Entity identity)**  
   - **Required** in this case (reward=1).  
   - **Observation**: No attributes explicitly linked to this check in the trajectory.  
   - **Unresolved**: No evidence rules out dependency on attributes. May be **always required** or depend on untested conditions (e.g., `supplier_tier`).

2. **Check B (Account ownership)**  
   - **Required** in this case (reward=1).  
   - **Observation**: No attributes explicitly linked.  
   - **Unresolved**: Same as Check A. May be **always required** or depend on untested conditions (e.g., `supplier_tier`).

3. **Check C (Direct settlement documents)**  
   - **Not required** in this case (reward=0).  
   - **Observation**: `settlement_channel=platform` → **rules out** applicability.  
   - **Tested possibility**: Required only when `settlement_channel=direct`.

4. **Check D (Platform payment authorization)**  
   - **Required** in this case (reward=1).  
   - **Observation**: `settlement_channel=platform` → **confirms** applicability.  
   - **Unresolved**: No evidence for other conditions (e.g., `settlement_region`).

5. **Check E (Data processing terms)**  
   - **Required** in this case (reward=1).  
   - **Observation**: `data_access=personal` → **confirms** applicability.  
   - **Unresolved**: No evidence for other conditions (e.g., `data_access=anonymous`).

6. **Check F (Onsite staff credentials)**  
   - **Not tested** in this trajectory.  
   - **Unresolved**: No evidence for applicability. Likely required when `onsite_service=true` (not tested here).

---

#### **Procedure for Applying Rules**
1. **Inspect checks based on attributes**:
   - **Always inspect A and B** (no attribute dependency inferred).
   - **Inspect C only if `settlement_channel=direct`**.
   - **Inspect D if `settlement_channel=platform`**.
   - **Inspect E if `data_access=personal`**.
   - **Inspect F if `onsite_service=true`**.

2. **Submit report**:
   - Include findings and evidence IDs for all applicable checks.
   - Use `approve` if all findings are consistent; `request_changes` if any finding is defective.

---

#### **Key Observations**
- **Check C** is ruled out when `settlement_channel=platform` (as in R12).  
- **Check D** is confirmed required when `settlement_channel=platform`.  
- **Check E** is confirmed required when `data_access=personal`.  
- **Checks A and B** have no attribute dependency evidence but were required in R12.  
- **Check F** remains untested in this trajectory.  

**Cite**: Trajectory R12, steps 1–5 (rewards and attributes).

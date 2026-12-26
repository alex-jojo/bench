---
name: multi-select-pr06-r06
description: |
  Provisional Skill for Supplier Application Review
---

### Provisional Skill for Supplier Application Review

#### **Observed Applicability Rules**
Based on **trajectory R06**, the following checks were applied and their findings recorded. The rules inferred are provisional and require further validation.

---

**A: Entity identity**  
- **Applicable in this case** (reward: 1).  
- **Observed conditions**:  
  - `settlement_region` = domestic  
  - `supplier_tier` = premium  
- **Possibility**: May apply when `settlement_region` is domestic or `supplier_tier` is premium.  
- **Unresolved**: No evidence rules out other conditions (e.g., `data_access` or `onsite_service`).  

---

**B: Account ownership**  
- **Applicable in this case** (reward: 1).  
- **Observed conditions**:  
  - `data_access` = personal  
  - `onsite_service` = false  
- **Possibility**: May apply when `data_access` is personal **and** `onsite_service` is false.  
- **Unresolved**: No evidence confirms whether `onsite_service` is a required condition.  

---

**C: Direct settlement documents**  
- **Applicable in this case** (reward: 1).  
- **Observed condition**:  
  - `settlement_channel` = direct  
- **Rule**: **Always applies** when `settlement_channel` is direct.  
- **Confirmed**: No conflicting evidence.  

---

**D: Platform payment authorization**  
- **Not inspected** in this trajectory.  
- **Unresolved**: No evidence to determine applicability.  

---

**E: Data processing terms**  
- **Applicable in this case** (reward: 1).  
- **Observed condition**:  
  - `data_access` = personal  
- **Rule**: **Always applies** when `data_access` is personal.  
- **Confirmed**: No conflicting evidence.  

---

**F: Onsite staff credentials**  
- **Not inspected** in this trajectory.  
- **Unresolved**: No evidence to determine applicability.  

---

### **Procedure for Applying Rules**
1. **Inspect checks based on observed attributes**:  
   - Use `inspect` for **C** if `settlement_channel` is direct.  
   - Use `inspect` for **E** if `data_access` is personal.  
   - Use `inspect` for **B** if `data_access` is personal **and** `onsite_service` is false.  
   - Use `inspect` for **A** if `settlement_region` is domestic or `supplier_tier` is premium (provisional).  

2. **Submit report**:  
   - Include findings and evidence IDs from applicable checks.  
   - Use `decision: request_changes` if any finding is defective (e.g., `account_owner_mismatch` in B).  

---

### **Unresolved Cases**
- **A, B, D, F**: Require additional trajectories to confirm rules.  
- **No single example establishes always/never rules** (per instructions).  

--- 

**Cite**: Trajectory R06, steps 1–5.

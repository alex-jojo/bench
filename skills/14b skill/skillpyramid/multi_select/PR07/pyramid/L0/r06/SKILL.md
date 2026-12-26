---
name: multi-select-pr07-r06
description: |
  Provisional Skill for Supplier Application Review (Instance R06)
---

### Provisional Skill for Supplier Application Review (Instance R06)

#### **Established Applicability Rules**
1. **Check C (Direct settlement documents)** applies when `settlement_channel` is **direct**.  
   - *Evidence*: In this episode, `settlement_channel` was "direct," and the first inspection of Check C returned `reward=1` (indicating applicability). The check validated document details for a direct payment scenario.  
   - *Trajectory ID*: R06, Step 1.

---

#### **Unresolved Conditions**
- **Checks A, B, D, E, F**: No definitive conditions can be inferred from this single episode.  
  - *Example*: Check A (Entity identity) was applicable here (`reward=1`), but the attributes `supplier_tier=premium` and `data_access=none` do not uniquely determine its applicability. Other attributes (e.g., `onsite_service`, `settlement_region`) are not yet linked to this check.  
  - *Limitation*: A single episode cannot establish or rule out dependencies for these checks.  

---

#### **Untested Possibilities**
- **Check D (Platform payment authorization)** might apply if `settlement_channel=platform`, but this was not tested in this episode.  
- **Check E (Data processing terms)** could depend on `data_access=personal`, but this case had `data_access=none`.  
- **Check F (Onsite staff credentials)** might be required if `onsite_service=true`, but this case had `onsite_service=false`.

---

#### **Procedure for Future Applications**
1. **Always inspect Check C** if `settlement_channel=direct`.  
2. **Inspect Checks A, B, D, E, F** based on additional attributes (e.g., `supplier_tier`, `data_access`, `onsite_service`) once more data is available.  
3. **Submit a report** with only applicable checks (e.g., include Check C here) and decide `approve` if all findings are consistent.  

---

#### **Caveats**
- This skill is provisional and limited to the observed conditions in R06.  
- A failed inspection or zero reward for a check does not definitively rule out its applicability (e.g., defective material may still earn `reward=1`).  
- Multiple attributes may interact in ways not yet observed.  

--- 

**Trajectory Reference**: R06 (Steps 1–4).

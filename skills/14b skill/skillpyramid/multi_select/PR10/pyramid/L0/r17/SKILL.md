---
name: multi-select-pr10-r17
description: |
  Provisional Skill for Supplier Review Checks
---

### Provisional Skill for Supplier Review Checks

#### **Observed Applicability Rules**
1. **Check D (Platform payment authorization)**  
   - **Applies when** `settlement_channel` is **platform**.  
   - **Evidence**: In trajectory **R17**, `settlement_channel` was "platform" and the check was applicable (reward 1).  
   - **Unobserved condition**: If `settlement_channel` is "direct", this check may be **inapplicable** (not tested in this instance).  

2. **Check A (Entity identity)**  
   - **Observation**: Applicable in this case (reward 1), but **no attributes** (e.g., `supplier_tier`, `data_access`) were directly linked to its applicability.  
   - **Unresolved**: Cannot confirm if it is always required or conditional on other attributes (e.g., `supplier_tier`).  

3. **Check B (Account ownership)**  
   - **Observation**: Applicable in this case (reward 1), but **no attributes** (e.g., `supplier_tier`, `data_access`) were directly linked to its applicability.  
   - **Unresolved**: Cannot confirm if it is always required or conditional on other attributes (e.g., `supplier_tier`).  

---

#### **Untested Possibilities**
- **Check C (Direct settlement documents)**:  
  - **Possibly applicable** if `settlement_channel` is "direct" (not tested here).  
  - **Not applicable** in this instance (`settlement_channel` was "platform").  

- **Check E (Data processing terms)**:  
  - **Possibly applicable** if `data_access` is "anonymous" or "personal" (not tested here).  
  - **Not applicable** in this instance (`data_access` was "none").  

- **Check F (Onsite staff credentials)**:  
  - **Possibly applicable** if `onsite_service` is **true** (not tested here).  
  - **Not applicable** in this instance (`onsite_service` was **false**).  

---

#### **Procedure for Applying Rules**
1. **Inspect checks based on observed attributes**:  
   - If `settlement_channel` is **platform**, inspect **Check D**.  
   - If `data_access` is **personal** or **anonymous**, inspect **Check E**.  
   - If `onsite_service` is **true**, inspect **Check F**.  
   - If `settlement_channel` is **direct**, inspect **Check C**.  

2. **Always inspect Checks A and B** (based on this instance), unless evidence rules them out (e.g., missing material).  

3. **Submit report** with findings for all applicable checks.  
   - If any finding is **defective**, use `request_changes`.  
   - Otherwise, approve.  

---

#### **Unresolved Cases**
- **Checks A and B**: Cannot confirm if they are always required or conditional on attributes (e.g., `supplier_tier`).  
- **Check C, E, F**: No evidence to confirm applicability rules beyond the observed conditions.  

**Cite**: Trajectory **R17** (steps 1–4) for observed conditions.

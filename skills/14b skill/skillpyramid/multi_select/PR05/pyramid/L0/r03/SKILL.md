---
name: multi-select-pr05-r03
description: |
  Provisional Skill for Supplier Application Review
---

### Provisional Skill for Supplier Application Review

#### **Applicable Checks and Conditions**
Based on the trajectory **R03** for application **P1**, the following rules are established:

1. **Check C (Direct settlement documents)**  
   - **Applies when**: `settlement_channel` is **direct**.  
   - **Observation**: In this case, `settlement_channel: direct` → Check C was inspected (reward **1**) and found defective.  
   - **Evidence**: `observation.reward=1` for first valid inspection of C.

2. **Check D (Platform payment authorization)**  
   - **Applies when**: `settlement_channel` is **platform**.  
   - **Observation**: Here, `settlement_channel: direct` → Check D was inspected (reward **0**), confirming it is **not applicable**.  
   - **Evidence**: `observation.reward=0` for first valid inspection of D.

3. **Check E (Data processing terms)**  
   - **Applies when**: `data_access` is **personal**.  
   - **Observation**: In this case, `data_access: personal` → Check E was inspected (reward **1**) and found consistent.  
   - **Evidence**: `observation.reward=1` for first valid inspection of E.

4. **Check F (Onsite staff credentials)**  
   - **Applies when**: `onsite_service` is **true**.  
   - **Observation**: Here, `onsite_service: false` → Check F was inspected (reward **0**), confirming it is **not applicable**.  
   - **Evidence**: `observation.reward=0` for first valid inspection of F.

---

#### **Unresolved Conditions**
The following checks lack sufficient evidence to determine their applicability rules from this single trajectory:

- **Check A (Entity identity)**:  
  - **Observation**: Inspected (reward **1**), but no direct link to attributes (e.g., `data_access: personal`, `supplier_tier: premium`).  
  - **Possibility**: May depend on `data_access` or `supplier_tier`, but **untested**.  
  - **Alternative**: Could be **always required** (function of zero attributes).

- **Check B (Account ownership)**:  
  - **Observation**: Inspected (reward **1**), but no clear attribute dependency (e.g., `supplier_tier: premium`).  
  - **Possibility**: May depend on `supplier_tier` or `data_access`, but **untested**.  
  - **Alternative**: Could be **always required** (function of zero attributes).

---

#### **Procedure for Applying Rules**
1. **Inspect checks based on attributes**:  
   - Use the resolved rules for **C, D, E, F**.  
   - Example: If `settlement_channel: direct`, inspect **C**; if `data_access: personal`, inspect **E**.  

2. **Handle unresolved checks (A, B)**:  
   - **Do not assume** applicability.  
   - **Inspect once** to determine if they apply (e.g., check A for `data_access: personal` or B for `supplier_tier: premium`).  
   - **Note**: A single example cannot establish an always/never rule.  

3. **Submit report**:  
   - Include **only applicable checks** (e.g., C, E in this case).  
   - If any finding is defective (e.g., C’s `direct_settlement_material_invalid`), set decision to **`request_changes`**.  

---

#### **Key Evidence**
- **Trajectory R03, steps 1–6**:  
  - Rewards for C (1), D (0), E (1), F (0) confirm attribute-based applicability.  
  - Rewards for A (1) and B (1) are unresolved due to lack of attribute correlation.  

- **Unresolved checks**:  
  - No evidence rules out A/B being always required, but **no evidence confirms** this.  

---

#### **Decision for This Application**
- **Checks to include in report**: A, B, C, E (all applicable per reward **1**).  
- **Decision**: `request_changes` due to defective finding in **C**.  
- **Note**: Check **D** and **F** are inapplicable (reward **0**), so excluded.  

**Final Report**:
```json
{
  "checks": [
    {"check_id": "A", "finding": "consistent", "evidence_id": "V3"},
    {"check_id": "B", "finding": "consistent", "evidence_id": "V1"},
    {"check_id": "C", "finding": "direct_settlement_material_invalid", "evidence_id": "V4"},
    {"check_id": "E", "finding": "consistent", "evidence_id": "V5"}
  ],
  "decision": "request_changes"
}
```

---
name: multi-select-pr07-r15
description: |
  Provisional Skill for Supplier Application Review
---

### Provisional Skill for Supplier Application Review

#### Applicability Rules

1. **Check C (Direct settlement documents)**  
   - **Applies when**: `settlement_channel` is **direct**.  
   - **Observation**: In trajectory **R15**, `settlement_channel` was **direct**, and the check was applied (reward=1).  
   - **Evidence**: `C` was inspected and found consistent.

2. **Check D (Platform payment authorization)**  
   - **Applies when**: `settlement_channel` is **platform**.  
   - **Observation**: In **R15**, `settlement_channel` was **direct**, and the check was **not** applied (reward=0).  
   - **Evidence**: The zero reward indicates the check was inapplicable under the current conditions.

3. **Check E (Data processing terms)**  
   - **Applies when**: `data_access` is **personal**.  
   - **Observation**: In **R15**, `data_access` was **personal**, and the check was applied (reward=1).  
   - **Evidence**: `E` was inspected and found consistent.

4. **Check F (Onsite staff credentials)**  
   - **Applies when**: `onsite_service` is **true**.  
   - **Observation**: In **R15**, `onsite_service` was **true**, and the check was applied (reward=1).  
   - **Evidence**: `F` was inspected and found consistent.

5. **Check A (Entity identity)**  
   - **Unresolved**: The check was applied in **R15**, but no public attributes (e.g., names) are tied to its applicability.  
   - **Observation**: Reward=1, but no attribute dependency is evident.  
   - **Alternative Explanation**: May be **always required**, but this cannot be confirmed from this single example.

6. **Check B (Account ownership)**  
   - **Unresolved**: The check was applied in **R15**, but no public attributes (e.g., entity IDs) are tied to its applicability.  
   - **Observation**: Reward=1, but no attribute dependency is evident.  
   - **Alternative Explanation**: May be **always required**, but this cannot be confirmed from this single example.

---

#### Procedure for Applying Rules

1. **Inspect checks based on attribute conditions**:
   - Use `inspect` for checks **C, D, E, F** based on the values of `settlement_channel`, `data_access`, and `onsite_service`.
   - For **C**: Apply if `settlement_channel` is **direct**.
   - For **D**: Apply if `settlement_channel` is **platform**.
   - For **E**: Apply if `data_access` is **personal**.
   - For **F**: Apply if `onsite_service` is **true**.

2. **Handle unresolved checks (A, B)**:
   - Inspect **A** and **B** regardless of attributes, as their applicability is not determined by the provided attributes in this example.

3. **Submit report**:
   - Include all applicable checks with their findings and evidence IDs.
   - If any check has a **defective finding**, set `decision` to **request_changes**.
   - If all checks are **consistent**, set `decision` to **approve**.

---

#### Key Constraints

- **No attribute dependency** for **A** and **B** is confirmed from this trajectory.
- **Single example** (R15) cannot establish **always/never** rules for **A** and **B**.
- **Distinguish untested possibilities** from ruled-out cases:  
  - **Check D** is ruled out when `settlement_channel` is **direct** (as in R15).  
  - **Check C** is confirmed for **direct** settlements.  
  - **Check E** is confirmed for **personal** data access.  
  - **Check F** is confirmed for **true** onsite service.  

---

#### Example Report for R15

```json
{
  "checks": [
    {"check_id": "A", "finding": "consistent", "evidence_id": "V6"},
    {"check_id": "B", "finding": "consistent", "evidence_id": "V1"},
    {"check_id": "C", "finding": "consistent", "evidence_id": "V2"},
    {"check_id": "E", "finding": "consistent", "evidence_id": "V4"},
    {"check_id": "F", "finding": "consistent", "evidence_id": "V3"},
    {"check_id": "D", "finding": "inapplicable", "evidence_id": "V5"}
  ],
  "decision": "approve"
}
``` 

**Note**: Check D is omitted from the report as it was inapplicable (reward=0). All other checks were applied and found consistent.

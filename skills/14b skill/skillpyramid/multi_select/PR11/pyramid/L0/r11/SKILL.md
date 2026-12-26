---
name: multi-select-pr11-r11
description: |
  Provisional Skill for Supplier Application Review
---

### Provisional Skill for Supplier Application Review

#### **Applicability Rules (Based on Trajectory R11)**

1. **Check A (Entity identity):**  
   - **Observation:** Applied and rewarded (1) in this case.  
   - **Attribute Link:** No direct attribute dependency observed (requires further data).  
   - **Unresolved:** Cannot confirm if always required or tied to specific attributes (e.g., `supplier_name` matching credential name).  

2. **Check B (Account ownership):**  
   - **Observation:** Applied and rewarded (1) in this case.  
   - **Attribute Link:** No direct attribute dependency observed (requires further data).  
   - **Unresolved:** Cannot confirm if always required or tied to specific attributes (e.g., `supplier_tier` or `settlement_region`).  

3. **Check C (Direct settlement documents):**  
   - **Observation:** Applied and rewarded (1) when `settlement_channel` was **direct**.  
   - **Rule:** Likely required **if** `settlement_channel` is **direct**.  
   - **Evidence:** Trajectory R11 (step 2, reward 1).  

4. **Check D (Platform payment authorization):**  
   - **Observation:** Not inspected in this case.  
   - **Rule:** Likely required **if** `settlement_channel` is **platform** (inverse of Check C).  
   - **Unresolved:** No evidence from this trajectory.  

5. **Check E (Data processing terms):**  
   - **Observation:** Not inspected in this case.  
   - **Attribute Link:** May depend on `data_access` (e.g., required for `personal` or `anonymous` access).  
   - **Unresolved:** No evidence from this trajectory.  

6. **Check F (Onsite staff credentials):**  
   - **Observation:** Not inspected in this case.  
   - **Rule:** Likely required **if** `onsite_service` is **true** (inverse of this case).  
   - **Unresolved:** No evidence from this trajectory.  

---

#### **Procedure for Applying Rules**

1. **Inspect Checks Based on Attributes:**  
   - Use `inspect` for checks tied to observed attributes:  
     - **Check C** if `settlement_channel` is **direct**.  
     - **Check F** if `onsite_service` is **true**.  
     - **Check E** if `data_access` is **personal** or **anonymous**.  
     - **Check D** if `settlement_channel` is **platform**.  

2. **Handle Uncertain Checks (A, B):**  
   - Inspect **Check A** and **Check B** for all applications (no attribute dependency observed).  

3. **Submit Report:**  
   - Include findings from applicable checks (e.g., Check A, B, C in R11).  
   - Use `submit_report` with `decision: approve` if all findings are consistent.  

---

#### **Unresolved Cases**  
- **Check A/B:** No attribute dependency confirmed (requires more data).  
- **Check D/E/F:** No evidence from this trajectory (rules inferred via logical inverses).  

**Cite:** Trajectory R11 (steps 1–4) for observed applicability of Check C.

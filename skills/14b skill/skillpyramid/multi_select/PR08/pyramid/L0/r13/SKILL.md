---
name: multi-select-pr08-r13
description: |
  Provisional Skill for Supplier Application Review
---

### Provisional Skill for Supplier Application Review

#### **Applicability Rules Based on Observations**
1. **Check C (Direct settlement documents)**  
   - **Applies when:** `settlement_channel` is **direct**.  
   - **Evidence:** In trajectory R13, `settlement_channel` was **platform**, and the reward for Check C was **0** (inapplicable).  

2. **Check D (Platform payment authorization)**  
   - **Applies when:** `settlement_channel` is **platform**.  
   - **Evidence:** In trajectory R13, `settlement_channel` was **platform**, and the reward for Check D was **1** (applicable).  

3. **Check E (Data processing terms)**  
   - **Applies when:** `data_access` is **not none** (i.e., **anonymous** or **personal**).  
   - **Evidence:** In trajectory R13, `data_access` was **anonymous**, and the reward for Check E was **1** (applicable).  

4. **Check F (Onsite staff credentials)**  
   - **Applies when:** `onsite_service` is **true**.  
   - **Evidence:** In trajectory R13, `onsite_service` was **false**, and the reward for Check F was **0** (inapplicable).  

---

#### **Unresolved Applicability**
- **Check A (Entity identity):**  
  - **Observation:** In trajectory R13, Check A was applicable (reward **1**).  
  - **Uncertainty:** No public attribute (e.g., name, credential) is defined in the policy. Cannot determine if it is always required or depends on unobserved attributes.  

- **Check B (Account ownership):**  
  - **Observation:** In trajectory R13, Check B was applicable (reward **1**).  
  - **Uncertainty:** No public attribute (e.g., entity IDs) is defined in the policy. Cannot determine if it is always required or depends on unobserved attributes.  

---

#### **Procedure for Applying Rules**
1. **Inspect checks based on public attributes:**  
   - Use the rules above (C, D, E, F) to determine which checks are required.  
   - For unresolved checks (A, B), defer to additional evidence or repeat inspections if needed.  

2. **Submit report:**  
   - Include only checks with **applicable findings** (e.g., Check D in R13).  
   - Exclude checks with **inapplicable findings** (e.g., Check F in R13).  
   - Use `request_changes` if any **defective material** is found (e.g., missing terms in Check E).  

3. **Example from R13:**  
   - **Applicable checks:** A, B, D, E (but **B** and **A** are unresolved).  
   - **Inapplicable checks:** C, F.  
   - **Report outcome:** Task failed due to including **inapplicable Check F** (reward **0**).  

---

#### **Untested Possibilities vs. Ruled-Out Cases**
- **Ruled out:**  
  - Check C applies only when `settlement_channel` is **direct** (not platform).  
  - Check F applies only when `onsite_service` is **true** (not false).  

- **Untested:**  
  - Whether Check A or B are always required, or depend on attributes not defined in the policy (e.g., entity IDs, names).  

---

#### **Caveats**
- A single example (R13) cannot confirm **always/never** rules for Check A or B.  
- The policy may require additional checks (e.g., based on `supplier_tier` or other attributes) not observed in this trajectory.  
- Always verify findings against material validity (e.g., Check E’s terms) even if the check is applicable.  

**Trajectory Reference:** R13 (steps 1–7), reward annotations, and public attributes.

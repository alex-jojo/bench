---
name: multi-select-pr08-r14
description: |
  Provisional Skill for Supplier Review Checks
---

### Provisional Skill for Supplier Review Checks

#### **Established Applicability Rules**
1. **Check C (Direct settlement documents)**  
   - **Applies when**: `settlement_channel == "direct"`  
   - **Observation**: In trajectory **R14**, `settlement_channel` was `"platform"` and the first inspection of **C** returned `reward=0`, indicating inapplicability. This aligns with the rule that **C** is required only when the settlement channel is direct.  
   - **Evidence**: Step 1 of R14 (`reward=0` for **C** on application `P1` with `settlement_channel="platform"`).

2. **Check D (Platform payment authorization)**  
   - **Applies when**: `settlement_channel == "platform"`  
   - **Observation**: In R14, `settlement_channel` was `"platform"` and the first inspection of **D** returned `reward=1`, confirming applicability.  
   - **Evidence**: Step 3 of R14 (`reward=1` for **D** on application `P1` with `settlement_channel="platform"`).

---

#### **Unresolved Applicability**
3. **Check B (Account ownership)**  
   - **Observation**: In R14, **B** was applicable (`reward=1`) for an application with `supplier_tier="premium"` and `data_access="none"`.  
   - **Unresolved conditions**:  
     - **Possibility 1**: Always required (no attribute dependency).  
     - **Possibility 2**: Required when `supplier_tier="premium"` (tentative, based on this single example).  
     - **Possibility 3**: Required when `data_access != "none"` (contradicted here, as `data_access="none"`).  
   - **No evidence** rules out any of these. Further data is needed.

4. **Checks A, E, F**  
   - **No observations** in R14. Applicability conditions remain **untested**.

---

#### **Procedure for Applying Rules**
1. **Inspect checks based on attributes**:  
   - For **C**: Only inspect if `settlement_channel == "direct"`.  
   - For **D**: Only inspect if `settlement_channel == "platform"`.  
   - For **B**: Tentatively inspect if `supplier_tier == "premium"` (but validate with additional data).  
   - For **A, E, F**: No rules established; inspect only if future evidence defines dependencies.

2. **Submit report**:  
   - Include findings for **C** and **D** based on `settlement_channel`.  
   - Include **B** if `supplier_tier == "premium"` (tentative).  
   - Exclude other checks unless new evidence defines their conditions.  
   - Decision: `approve` if all applicable checks are consistent; `request_changes` if any defective findings are observed.

---

#### **Limitations and Open Questions**  
- **Check B's dependency** is unresolved; requires more examples to confirm.  
- **Checks A, E, F** lack any observational basis in this trajectory.  
- **No evidence** for attribute dependencies involving `data_access`, `onsite_service`, or `supplier_tier` beyond tentative speculation.  

**Cite**: Trajectory **R14** (steps 1–3) for confirmed rules.

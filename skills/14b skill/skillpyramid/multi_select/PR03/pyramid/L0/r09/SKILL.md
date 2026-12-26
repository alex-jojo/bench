---
name: multi-select-pr03-r09
description: |
  Provisional Skill for Supplier Application Review
---

### Provisional Skill for Supplier Application Review

#### **Observed Applicability Rules**
Based on the single trajectory (R09), the following provisional rules are inferred for check applicability. These are **not definitive** due to limited data but reflect patterns from the observed case.

1. **Check D (Platform payment authorization)**  
   - **Applies when**: `settlement_channel == "platform"`  
   - **Observation**: In R09, `settlement_channel` was "platform" and the check was applicable (reward = 1).  
   - **Untested**: Whether this applies if `settlement_channel` is "direct" or "none" (not present in the data).

2. **Check F (Onsite staff credentials)**  
   - **Applies when**: `onsite_service == true`  
   - **Observation**: In R09, `onsite_service` was false, and the check was inapplicable (reward = 0).  
   - **Untested**: Whether this applies if `onsite_service` is true (no data in this case).

3. **Check A (Entity identity)**  
   - **Observation**: Applied (reward = 1) regardless of attributes.  
   - **Unresolved**: No evidence of conditions (e.g., always required or tied to `supplier_tier`).  

4. **Check B (Account ownership)**  
   - **Observation**: Applied (reward = 1) regardless of attributes.  
   - **Unresolved**: No evidence of conditions (e.g., tied to `supplier_tier` or `data_access`).  

5. **Check C (Direct settlement documents)**  
   - **Unobserved**: Not inspected in this case.  
   - **Hypothesis**: May apply when `settlement_channel == "direct"` (not tested here).  

6. **Check E (Data processing terms)**  
   - **Unobserved**: Not inspected in this case.  
   - **Hypothesis**: May apply when `data_access != "none"` (not tested here).  

---

#### **Procedure for Applying Rules**
1. **Inspect checks based on attributes**:  
   - Use `inspect` for **Check D** if `settlement_channel == "platform"`.  
   - Use `inspect` for **Check F** if `onsite_service == true`.  
   - For other checks (A, B, C, E), no attribute-based conditions are confirmed; inspect if required by organizational policy (e.g., always required).  

2. **Report findings**:  
   - Include only checks that were **successfully inspected** (with `reward = 1` or `reward = 0` for defective material).  
   - Use `submit_report` with findings and evidence IDs.  

3. **Decision logic**:  
   - **Approve** if all applicable checks are "consistent".  
   - **Request changes** if any applicable check is "defective".  

---

#### **Limitations**
- **Single-episode data**: Cannot confirm always/never rules (e.g., Check A/B may have hidden conditions).  
- **Unobserved checks**: C and E require further data to determine conditions.  
- **No evidence of interactions**: Rules are inferred independently (per policy constraints).  

Cite: Trajectory R09, steps 1–5.

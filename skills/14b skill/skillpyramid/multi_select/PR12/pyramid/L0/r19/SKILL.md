---
name: multi-select-pr12-r19
description: |
  Provisional Skill for Supplier Application Review
---

### Provisional Skill for Supplier Application Review

#### **Applicability Rules (Inferred from Trajectory R19)**
1. **Check C (Direct settlement documents)**  
   - **Applies when**: `settlement_channel == "direct"`  
   - **Observation**: In R19, the check was applicable (reward=1) for a `settlement_channel` of `"direct"`.  
   - **Untested Possibility**: Not applicable for `settlement_channel == "platform"`.  
   - **Evidence**: Step 2 (inspect C) with evidence ID `V2`.

2. **Check E (Data processing terms)**  
   - **Does not apply when**: `data_access == "none"`  
   - **Observation**: In R19, the check was inapplicable (reward=0) for `data_access == "none"`.  
   - **Untested Possibility**: May apply for `data_access == "anonymous"` or `"personal"`.  
   - **Evidence**: Step 1 (inspect E) with evidence ID `V1`.

3. **Check A (Entity identity)**  
   - **Observation**: Applicable (reward=1) in this case, but **no attributes** were explicitly tied to its applicability.  
   - **Unresolved Condition**: Cannot determine dependency on attributes (e.g., `supplier_tier`, `settlement_region`) due to insufficient data.  
   - **Evidence**: Step 3 (inspect A) with evidence ID `V3`.

---

#### **Untested Checks (No Observations in R19)**
- **Checks B, D, F**: No inspections or rewards recorded. Their applicability depends on unknown combinations of attributes (e.g., `onsite_service`, `supplier_tier`, or `settlement_region`).  
- **Example**: Check F (Onsite staff credentials) might depend on `onsite_service == true`, but this is unconfirmed.

---

#### **Procedure for Applying Rules**
1. **Inspect checks based on attributes**:  
   - Use `inspect` for **Check C** if `settlement_channel == "direct"`.  
   - Skip **Check E** if `data_access == "none"`.  
   - For **Check A**, inspect regardless of attributes (current evidence suggests applicability, but this may change with more data).  

2. **Submit Report**:  
   - Include findings from applicable checks (e.g., C and A in R19).  
   - Use `submit_report` with `decision: "approve"` if all applicable checks are consistent.  

---

#### **Limitations**
- **Single-example constraints**: No always/never rules are asserted (e.g., Check A’s applicability is unresolved).  
- **Unconfirmed dependencies**: Rules for B, D, F, and Check A require further data.  

**Cite**: Trajectory R19, steps 1–4.

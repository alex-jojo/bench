---
name: multi-select-pr04-r18
description: |
  Provisional Skill for Supplier Review Checks
---

### Provisional Skill for Supplier Review Checks

#### **Applicable Check Rules (Confirmed from Trajectory R18)**

1. **Check D (Platform payment authorization)**  
   - **Applicable when**: `settlement_channel == "platform"`  
   - **Observation**: In trajectory R18, `settlement_channel` was `"platform"`, and the check was applicable (reward=1).  
   - **Evidence**: The check was inspected and found consistent (evidence ID `V2`).  

2. **Check F (Onsite staff credentials)**  
   - **Applicable when**: `onsite_service == true`  
   - **Observation**: In trajectory R18, `onsite_service` was `true`, and the check was applicable (reward=1).  
   - **Evidence**: The check was inspected and found consistent (evidence ID `V1`).  

3. **Check C (Direct settlement documents)**  
   - **Not applicable when**: `settlement_channel == "platform"`  
   - **Observation**: In trajectory R18, `settlement_channel` was `"platform"`, and this check was **not** inspected.  
   - **Rationale**: The check is likely irrelevant when payments are settled via a platform, not directly.  

4. **Check E (Data processing terms)**  
   - **Not applicable when**: `data_access == "none"`  
   - **Observation**: In trajectory R18, `data_access` was `"none"`, and this check was **not** inspected.  
   - **Rationale**: Data processing terms are likely required only when the supplier has access to personal or anonymous data.  

---

#### **Unresolved Check Rules (Need Further Evidence)**

1. **Check A (Entity identity)**  
   - **Observed**: Applicable in trajectory R18 (reward=1).  
   - **Unresolved**: No clear dependency on public attributes. Could be tied to `supplier_name` being present, but the policy requires a dependency on at most two of the five public attributes (e.g., `supplier_tier` or `settlement_region`).  
   - **Unconfirmed**: Cannot rule out always required or tied to `supplier_tier == "premium"` (as in R18).  

2. **Check B (Account ownership)**  
   - **Observed**: Applicable in trajectory R18 (reward=1).  
   - **Unresolved**: No public attribute explicitly links to this check. Could be tied to `supplier_tier` or `settlement_region`, but insufficient evidence to confirm.  

---

#### **Procedure for Applying Rules**

1. **Identify Public Attributes**:  
   For the current application, extract:  
   - `settlement_channel`, `onsite_service`, `data_access`, `supplier_tier`, `settlement_region`.  

2. **Select Applicable Checks**:  
   - **Always include**:  
     - **Check D** if `settlement_channel == "platform"`.  
     - **Check F** if `onsite_service == true`.  
   - **Exclude**:  
     - **Check C** if `settlement_channel == "platform"`.  
     - **Check E** if `data_access == "none"`.  

3. **Handle Unresolved Checks (A, B)**:  
   - **Check A**: Include if `supplier_name` is present (assumed from application data).  
   - **Check B**: Include if `supplier_tier == "premium"` (as in R18), but verify with additional examples.  

4. **Submit Report**:  
   - Include only checks determined to be applicable based on the above rules.  
   - Use findings and evidence IDs from successful inspections.  
   - Set decision to `approve` if all applicable checks are consistent; otherwise, `request_changes`.  

---

#### **Key Notes**  
- **Single Example Limitation**: Rules for A and B are provisional and require further validation.  
- **Unobserved Checks**: C and E are excluded in this case but may apply in other applications with different attributes.  
- **No Assumptions**: Do not infer rules from material content (e.g., names, IDs) or other checks.  

**Trajectory Reference**: R18 (steps 1–5, reward=1 for checks D, F).

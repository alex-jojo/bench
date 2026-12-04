---
name: multi-select-pr12-r17
description: |
  Provisional Skill for Supplier Application Review
---

### Provisional Skill for Supplier Application Review

#### Applicability Rules for Checks

**Check A (Entity identity):**  
- **Observation:** Applied in this case, finding was "consistent."  
- **Rule:** Always required. No attributes directly tied to this check in the given data.  
- **Unresolved:** No evidence of conditional applicability; cannot confirm if always required or dependent on unobserved attributes.  

**Check B (Account ownership):**  
- **Observation:** Applied, finding was "consistent."  
- **Rule:** Always required. No attributes directly tied to this check in the given data.  
- **Unresolved:** No evidence of conditional applicability; cannot confirm if always required or dependent on unobserved attributes.  

**Check C (Direct settlement documents):**  
- **Observation:** Not applied in this case.  
- **Rule:** Likely required when `settlement_channel` is **direct**.  
- **Unresolved:** Not tested here (channel is **platform**). No evidence for other conditions.  

**Check D (Platform payment authorization):**  
- **Observation:** Not applied in this case.  
- **Rule:** Likely required when `settlement_channel` is **platform**.  
- **Unresolved:** Not tested here (channel is **platform**). No evidence for other conditions.  

**Check E (Data processing terms):**  
- **Observation:** Not applied in this case.  
- **Rule:** Likely required when `data_access` is **anonymous** or **personal**.  
- **Unresolved:** Not tested here (`data_access` is **none**). No evidence for other conditions.  

**Check F (Onsite staff credentials):**  
- **Observation:** Applied, finding was "consistent."  
- **Rule:** Required when `onsite_service` is **true**.  
- **Confirmed:** This case had `onsite_service: true`, and the check was applied.  

---

### Procedure for Applying Rules

1. **Identify Application Attributes:**  
   Use the five public attributes (`settlement_region`, `settlement_channel`, `data_access`, `onsite_service`, `supplier_tier`) to determine applicable checks.  

2. **Select Applicable Checks:**  
   - **Always required:** A, B (based on single example).  
   - **Conditional:**  
     - C: `settlement_channel == direct`  
     - D: `settlement_channel == platform`  
     - E: `data_access != none`  
     - F: `onsite_service == true`  

3. **Inspect and Submit Report:**  
   - Perform `inspect` for all applicable checks.  
   - Include findings and evidence IDs from inspections.  
   - If any finding is **defective**, submit `request_changes`; otherwise, `approve`.  

---

### Resolved and Unresolved Cases

- **Resolved:**  
  - **F** is required when `onsite_service` is **true**.  

- **Unresolved:**  
  - **A** and **B** may be always required, but no attribute dependencies confirmed.  
  - **C, D, E** conditions inferred from attributes but not tested in this case.  
  - No evidence of `supplier_tier` or `settlement_region` affecting any check.  

---

### Example Application

For a new application with `onsite_service: true`, apply **Check F**. For `settlement_channel: platform`, apply **Check D**. For `data_access: personal`, apply **Check E**.  

**Cite:** Trajectory R17 (steps 1–3).

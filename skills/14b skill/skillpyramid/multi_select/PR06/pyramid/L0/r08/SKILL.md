---
name: multi-select-pr06-r08
description: |
  Provisional Skill for Supplier Application Review
---

### Provisional Skill for Supplier Application Review

#### **Applicability Rules**  
Based on **trajectory R08**, the following checks are inferred to apply under specific conditions:

1. **Check C (Direct settlement documents)**  
   - **Applies when**: `settlement_channel == "direct"`  
   - **Observation**: In R08, `settlement_channel` was `"direct"`, and the inspection returned a reward of **1** (applicable). This aligns with the rule.  

2. **Check F (Onsite staff credentials)**  
   - **Applies when**: `onsite_service == true`  
   - **Observation**: In R08, `onsite_service` was `false`, and the inspection returned a reward of **0** (inapplicable). This supports the rule.  

3. **Check B (Account ownership)**  
   - **Unresolved condition**: No clear dependency on attributes is established.  
   - **Observation**: In R08, the check was applied and rewarded **1** (applicable), but the attributes (`settlement_region: overseas`, `data_access: none`, etc.) do not clearly determine its applicability. This requires further data to confirm.  

4. **Other Checks (A, D, E)**  
   - **No evidence** of applicability in R08. Their conditions remain **unresolved**.  

---

#### **Procedure for Applying Rules**  
1. **Inspect checks based on attributes**:  
   - Use `inspect` for **Check C** if `settlement_channel` is `"direct"`.  
   - Use `inspect` for **Check F** if `onsite_service` is `true`.  
   - For **Check B**, inspect if further evidence links it to attributes like `settlement_region` or `supplier_tier`.  

2. **Submit report**:  
   - Include only checks with confirmed applicability (e.g., **C** in R08).  
   - If any applicable check has a **defective finding** (e.g., **F** in R08 had `onsite_qualification_invalid`), use `request_changes`.  

3. **Handle unresolved checks**:  
   - Do not assume applicability for **A, B, D, E** without additional evidence.  

---

#### **Unresolved Cases**  
- **Check B** and **Checks A/D/E** lack sufficient data to define their applicability rules.  
- **Check B** may depend on attributes like `settlement_region` or `supplier_tier`, but this is speculative.  

**Cite**: Trajectory R08 (steps 1–3, reward values, and attributes).

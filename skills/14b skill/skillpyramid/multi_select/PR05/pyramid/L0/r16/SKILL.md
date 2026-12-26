---
name: multi-select-pr05-r16
description: |
  Provisional Skill for Supplier Review Checks
---

### Provisional Skill for Supplier Review Checks

#### **Applicability Rules (Confirmed from R16 Trajectory)**

1. **Check C: Direct settlement documents**  
   - **Applies when**: `settlement_channel == "direct"`  
   - **Observation**: In R16, `settlement_channel == "platform"` → reward 0 (inapplicable).  
   - **Evidence**: No inspection for `settlement_channel == "direct"` in this trajectory.  

2. **Check D: Platform payment authorization**  
   - **Applies when**: `settlement_channel == "platform"`  
   - **Observation**: In R16, `settlement_channel == "platform"` → reward 1 (applicable).  
   - **Evidence**: Consistent with the check's focus on platform-specific authorization.  

3. **Check E: Data processing terms**  
   - **Applies when**: `data_access != "none"` (i.e., `data_access == "anonymous"` or `"personal"`)  
   - **Observation**: In R16, `data_access == "none"` → reward 0 (inapplicable).  
   - **Evidence**: No inspection for `data_access == "personal"` or `"anonymous"` in this trajectory.  

4. **Check F: Onsite staff credentials**  
   - **Applies when**: `onsite_service == true`  
   - **Observation**: In R16, `onsite_service == true` → reward 1 (applicable).  
   - **Evidence**: Direct correlation with the `onsite_service` attribute.  

---

#### **Unresolved Applicability (Need More Data)**

5. **Check A: Entity identity**  
   - **Observation**: Reward 1 in R16 (applicable), but no attributes directly link to this check.  
   - **Possibility**: Always required, or tied to `supplier_tier` or `settlement_region`.  
   - **Unconfirmed**: No counterexamples or attribute dependencies observed.  

6. **Check B: Account ownership**  
   - **Observation**: Reward 1 in R16 (applicable), but no attributes directly link to this check.  
   - **Possibility**: Always required, or tied to `supplier_tier` or `settlement_region`.  
   - **Unconfirmed**: No counterexamples or attribute dependencies observed.  

---

#### **Procedure for Applying Rules**

1. **Inspect checks based on attribute conditions**:  
   - Use the above rules to determine which checks are required for the current application.  
   - Example: If `settlement_channel == "platform"`, inspect **D**.  

2. **Submit report**:  
   - Include only checks that are applicable (per rules).  
   - Use findings and evidence IDs from successful inspections.  
   - If any applicable check has a **defective finding**, submit `request_changes`.  

3. **Handle unresolved checks (A, B)**:  
   - Inspect them if required by organizational policy (not determined from this data).  
   - Do not assume their applicability based on attributes alone.  

---

#### **Key Notes**
- **Ruled out**:  
  - Check C is **not** required for `settlement_channel == "platform"` (R16).  
  - Check E is **not** required for `data_access == "none"` (R16).  
- **Untested possibilities**:  
  - Check A/B applicability depends on attributes not observed here (e.g., `supplier_tier`, `settlement_region`).  
  - Check C/E applicability for other attribute values (e.g., `direct` channel, `personal` data access).  

**Cite**: Trajectory R16, steps 1–6.

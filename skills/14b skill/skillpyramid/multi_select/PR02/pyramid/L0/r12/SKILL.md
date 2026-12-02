---
name: multi-select-pr02-r12
description: |
  Provisional Skill for Supplier Review Checks
---

### Provisional Skill for Supplier Review Checks

#### **Applicability Rules (Based on Trajectory R12)**  
**Check D (Platform payment authorization):**  
- **Applies when:** `settlement_channel == "platform"`  
- **Observation:** In R12, `settlement_channel` was `"platform"`, and the first inspection of **D** returned `reward=1`. This suggests the check is **required** when the settlement channel is platform.  
- **Evidence ID:** `V1` (from step 1).  

**Check B (Account ownership):**  
- **Applies when:** `data_access != "none"`  
- **Observation:** In R12, `data_access == "anonymous"`, and the first inspection of **B** returned `reward=1`. This implies the check is **required** when data access is not restricted to "none".  
- **Evidence ID:** `V2` (from step 2).  

**Check A (Entity identity):**  
- **Applies when:** Always required?  
- **Observation:** In R12, the check was inspected and returned `reward=1` despite a mismatch (`"S1" vs "S2"`). This suggests the check is **always required**, regardless of attributes.  
- **Evidence ID:** `V3` (from step 3).  

---

#### **Untested Possibilities**  
- **Checks C, E, F:** Not inspected in this trajectory. Their applicability is **unresolved**.  
- **Check B:** Could depend on other attributes (e.g., `supplier_tier` or `onsite_service`), but no evidence rules this out.  
- **Check A:** Could depend on `supplier_tier` or `settlement_region`, but no data confirms this.  

---

#### **Policy Constraints**  
- Each check depends on **at most two attributes**.  
- **No attribute** (e.g., `onsite_service`, `settlement_region`) was shown to trigger checks in this example.  
- **No "always" or "never" rules** are confirmed due to limited data.  

---

#### **Procedure for Future Applications**  
1. **Inspect Check D** if `settlement_channel == "platform"`.  
2. **Inspect Check B** if `data_access != "none"`.  
3. **Inspect Check A** unconditionally.  
4. **Ignore Checks C, E, F** unless attributes suggest their relevance (e.g., `settlement_region == "domestic"` for C).  
5. **Submit Report** with findings for applicable checks. Use `request_changes` if any finding is defective (e.g., A’s `subject_identity_mismatch`).  

---

#### **Caveats**  
- **R12 is a single example**; these rules are **provisional** and may require refinement with more data.  
- **Check B** and **Check A** may depend on other attributes not tested here.  
- **Check D** is strongly tied to `settlement_channel`, but further validation is needed.  

**Trajectory Reference:** R12 (steps 1–4).

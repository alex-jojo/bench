---
name: multi-select-pr03-r11
description: |
  Provisional Skill for Supplier Review Checks
---

### Provisional Skill for Supplier Review Checks

#### **Applicability Rules (Observed from Trajectory R11)**

1. **Check A: Entity identity**  
   - **Observation**: Applied when `supplier_tier` is **premium** (this application's tier).  
   - **Rule Hypothesis**: May be required for **premium-tier** suppliers.  
   - **Unresolved**: No data on whether this applies to **standard-tier** suppliers.  

2. **Check B: Account ownership**  
   - **Observation**: Applied regardless of public attributes (no attribute-specific trigger observed).  
   - **Rule Hypothesis**: Likely **always required** (no attributes tested here).  
   - **Unresolved**: No evidence of conditional applicability (e.g., based on `settlement_region`).  

3. **Check C: Direct settlement documents**  
   - **Observation**: Applied when `settlement_channel` is **direct** (this application's channel).  
   - **Rule Hypothesis**: Required if `settlement_channel` is **direct**.  
   - **Unresolved**: Not tested for `platform` channel.  

4. **Check D: Platform payment authorization**  
   - **Observation**: Not inspected in this trajectory.  
   - **Unresolved**: No data; may depend on `settlement_channel` being **platform** or other attributes.  

5. **Check E: Data processing terms**  
   - **Observation**: Applied when `data_access` is **personal** (this application's access level).  
   - **Rule Hypothesis**: Required if `data_access` is **personal**.  
   - **Unresolved**: Not tested for `anonymous` or `none` access.  

6. **Check F: Onsite staff credentials**  
   - **Observation**: Applied when `onsite_service` is **true** (this application's service type).  
   - **Rule Hypothesis**: Required if `onsite_service` is **true**.  
   - **Unresolved**: Not tested for `false` onsite_service.  

---

#### **Procedure for Applying Rules**

1. **Identify public attributes** of the application (e.g., `settlement_channel`, `data_access`, `onsite_service`, `supplier_tier`).  
2. **Select checks** based on observed conditions:  
   - **Check C** if `settlement_channel` is **direct**.  
   - **Check E** if `data_access` is **personal**.  
   - **Check F** if `onsite_service` is **true**.  
   - **Check A** if `supplier_tier` is **premium** (tentative).  
   - **Check B** is likely always required (no attribute dependency observed).  
   - **Check D** is untested; skip unless `settlement_channel` is **platform**.  
3. **Inspect selected checks** using `inspect(application_id, check_id)`.  
4. **Submit report** with findings, evidence IDs, and decision:  
   - Use `request_changes` if any check has a **defective finding** (e.g., `onsite_qualification_invalid`).  
   - Use `approve` if all applicable checks are **consistent**.  

---

#### **Key Notes**
- **Single-example limitations**: Rules for checks A, B, and D are **not fully validated** and require more data.  
- **Evidence IDs**: Use the `evidence_id` returned by `inspect` for each check in the report.  
- **Defective material**: A check with a defective finding (e.g., `onsite_qualification_invalid`) still earns a reward of **1** if inspected correctly.  

**Trajectory Reference**: R11 (steps 1–6).

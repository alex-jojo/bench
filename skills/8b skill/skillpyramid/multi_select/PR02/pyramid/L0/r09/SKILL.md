---
name: multi-select-pr02-r09
description: |
  Provisional Skill: Supplier Application Review Rules
---

### Provisional Skill: Supplier Application Review Rules

#### **Applicability Rules Derived from Observations**
1. **Check A (Entity identity)**  
   - **Applicable in this case** (rewarded 1).  
   - **Unresolved**: No clear attribute dependency observed. May require further data to determine if it is always or conditionally required.  

2. **Check B (Account ownership)**  
   - **Required if** `supplier_tier == "premium"`.  
   - **Observation**: Applied in this case (supplier_tier is "premium").  

3. **Check C (Direct settlement documents)**  
   - **Not applicable** (reward 0 in this case).  
   - **Rule**: Required only if `settlement_channel == "direct"`.  

4. **Check D (Platform payment authorization)**  
   - **Required if** `settlement_channel == "platform"`.  
   - **Observation**: Applied in this case (settlement_channel is "platform").  

5. **Check E (Data processing terms)**  
   - **Required if** `data_access == "personal"`.  
   - **Observation**: Applied in this case (data_access is "personal").  

6. **Check F (Onsite staff credentials)**  
   - **Required if** `onsite_service == true`.  
   - **Observation**: Applied in this case (onsite_service is true).  

---

#### **Key Observations**
- **Confirmed Rules**:  
  - Checks B, D, E, and F are directly tied to specific attributes (`supplier_tier`, `settlement_channel`, `data_access`, `onsite_service`).  
  - Check C is excluded when `settlement_channel == "platform"`.  

- **Unresolved Cases**:  
  - Check A’s applicability lacks attribute dependency evidence. It may always apply or depend on unobserved factors.  
  - Check B’s applicability in non-premium tiers is untested.  

---

#### **Procedure for New Applications**
1. **Determine Applicability**:  
   - Apply checks based on the above rules.  
   - For example:  
     - If `settlement_channel == "platform"`, inspect **D**.  
     - If `onsite_service == true`, inspect **F**.  
     - If `data_access == "personal"`, inspect **E**.  

2. **Inspect and Submit**:  
   - Use `inspect(application_id, check_id)` for applicable checks.  
   - Collect findings and evidence IDs.  
   - Submit a report with all applicable checks and a decision (`approve` or `request_changes`).  

3. **Handle Defects**:  
   - If any check finds a defect (e.g., `account_owner_mismatch`), use `request_changes`.  
   - Continue inspecting other applicable checks even after defects.  

---

#### **Example from Trajectory R09**
- **Application Attributes**:  
  - `settlement_region`: overseas  
  - `settlement_channel`: platform  
  - `data_access`: personal  
  - `onsite_service`: true  
  - `supplier_tier`: premium  

- **Applied Checks**:  
  - **B**, **D**, **E**, **F** (based on rules).  
  - **A** (unresolved applicability).  

- **Outcome**:  
  - `request_changes` due to `account_owner_mismatch` (Check B).  

---

#### **Untested Possibilities**
- **Check A**: May require additional attributes not observed in this case.  
- **Check C**: Untested for `settlement_channel == "direct"`.  

#### **Rules Explicitly Ruled Out**
- **Check C** is not applicable for `settlement_channel == "platform"` (observed in this case).  
- **Check A** is not tied to any attribute in this trajectory.  

--- 

This skill is grounded in the observed trajectory (R09) and adheres to the policy of using at most two attributes per check. Unresolved cases are noted to avoid overgeneralization.

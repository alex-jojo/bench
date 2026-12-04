---
name: multi-select-pr09-r08
description: |
  Provisional Skill for Supplier Application Review
---

### Provisional Skill for Supplier Application Review

#### **Applicability Rules (Based on R08 Trajectory)**

1. **Check D (Platform Payment Authorization)**  
   - **Applies when**: `settlement_channel == "platform"`  
   - **Observation**: In R08, `settlement_channel` was "platform", and inspection returned `reward=1`, confirming applicability.  
   - **Evidence**: `observation.facts.authorized_entity_id == applicant_entity_id` and `signature_verified == true`.  

2. **Check F (Onsite Staff Credentials)**  
   - **Applies when**: `onsite_service == true`  
   - **Observation**: In R08, `onsite_service` was `true`, and inspection returned `reward=1`.  
   - **Evidence**: `observation.facts.employer_entity_id == applicant_entity_id` and `qualification_valid == true`.  

3. **Check C (Direct Settlement Documents)**  
   - **Does not apply** when `settlement_channel != "direct"`  
   - **Observation**: In R08, `settlement_channel` was "platform", and inspection returned `reward=0`, indicating inapplicability.  
   - **Unresolved**: Whether it applies when `settlement_channel == "direct"` and `settlement_region == "domestic"` (requires further data).  

4. **Check B (Account Ownership)**  
   - **Unresolved**: No clear attribute dependency. In R08, `data_access == "anonymous"` and inspection returned `reward=1`, but no rule can be confirmed.  
   - **Possibility**: May apply when `data_access == "anonymous"` or always required (needs more examples).  

5. **Check A (Entity Identity)**  
   - **Unresolved**: No attribute dependency identified. In R08, `supplier_name == credential_name`, but this may not correlate with any attribute.  
   - **Possibility**: May apply for all applications (needs more examples).  

6. **Check E (Data Processing Terms)**  
   - **Unobserved**: Not inspected in R08.  
   - **Possibility**: May apply when `data_access == "personal"` or `data_access == "anonymous"` (requires further data).  

---

#### **Procedure for Applying Rules**  
1. **Inspect checks based on attributes**:  
   - If `settlement_channel == "platform"`, inspect **Check D**.  
   - If `onsite_service == true`, inspect **Check F**.  
   - If `settlement_channel == "direct"` and `settlement_region == "domestic"`, inspect **Check C** (unconfirmed).  
   - Inspect **Check B** and **Check A** regardless of attributes (unconfirmed rules).  

2. **Submit report**:  
   - Include findings from all applicable checks (e.g., **Check D**, **Check F** in R08).  
   - Use `decision: "request_changes"` if any finding is defective (e.g., **Check C** in R08).  

---

#### **Unresolved Cases**  
- **Check B** and **Check A** lack clear attribute dependencies.  
- **Check C**’s applicability for `settlement_channel == "direct"` is untested.  
- **Check E**’s conditions are unknown.  

**Citations**:  
- R08: Trajectory `R08`, steps 1–5 (inspect calls), step 6 (submit_report).  
- Reward logic: `reward=1` for applicable checks (e.g., **D**, **B**, **F**, **A**), `reward=0` for inapplicable (e.g., **C**).  

**Note**: This skill is provisional. Additional trajectories are needed to confirm rules for **Check B**, **Check A**, and **Check E**.

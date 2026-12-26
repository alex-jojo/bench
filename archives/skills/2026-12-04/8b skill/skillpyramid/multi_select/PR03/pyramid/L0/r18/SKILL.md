---
name: multi-select-pr03-r18
description: |
  Provisional Skill: Supplier Application Review Rules
---

### Provisional Skill: Supplier Application Review Rules  

#### **Applicability Rules Inferred from Trajectory R18**  
1. **Check A (Entity identity)**  
   - **Applicable** when `applicant_name` matches the credential name.  
   - **Observation**: In R18, `applicant_name` ("S1") matched the credential name ("S1"), earning a reward of 1.  
   - **Unresolved**: No evidence of cases where this check is inapplicable.  

2. **Check B (Account ownership)**  
   - **Applicable** when `account_owner_entity_id` equals `applicant_entity_id`.  
   - **Observation**: In R18, both IDs were "U1", earning a reward of 1.  
   - **Unresolved**: No evidence of cases where this check is inapplicable.  

3. **Check C (Direct settlement documents)**  
   - **Applicable** when `settlement_channel` is "direct".  
   - **Observation**: In R18, `settlement_channel` was "direct", earning a reward of 1.  
   - **Unresolved**: No evidence of cases where this check is inapplicable.  

4. **Check D (Platform payment authorization)**  
   - **Inapplicable** when `settlement_channel` is "direct".  
   - **Observation**: In R18, `settlement_channel` was "direct", earning a reward of 0.  
   - **Untested Possibility**: May apply when `settlement_channel` is "platform".  

5. **Check E (Data processing terms)**  
   - **Applicable** when `data_access` is "anonymous" or "personal".  
   - **Observation**: In R18, `data_access` was "anonymous", earning a reward of 1.  
   - **Unresolved**: No evidence of cases where this check is inapplicable.  

6. **Check F (Onsite staff credentials)**  
   - **Untested**: No observations in R18.  

---

#### **Key Observations**  
- **Ruled Out**:  
  - Check D is inapplicable when `settlement_channel` is "direct" (confirmed in R18).  
  - Check C is required for "direct" settlements (confirmed in R18).  

- **Unresolved Cases**:  
  - Check D’s applicability depends on `settlement_channel` being "platform" (untested).  
  - Check E’s applicability may depend on `data_access` being "personal" (untested).  
  - Check F’s conditions are unknown.  

---

#### **Procedure for Applying Rules**  
1. **Inspect applicable checks** based on the five attributes:  
   - **Check A**: Always applicable if `applicant_name` matches credentials.  
   - **Check B**: Required if `account_owner_entity_id == applicant_entity_id`.  
   - **Check C**: Required if `settlement_channel` is "direct".  
   - **Check D**: Required if `settlement_channel` is "platform".  
   - **Check E**: Required if `data_access` is "anonymous" or "personal".  
   - **Check F**: Unknown; further data required.  

2. **Submit a report** with all applicable checks, findings, and evidence IDs.  
   - Use `submit_report` only after inspecting all applicable checks.  
   - If any finding is defective, use `request_changes`; otherwise, use `approve`.  

3. **Preserve alternatives**:  
   - Check D’s applicability may depend on other attributes (e.g., `settlement_region`).  
   - Check E’s conditions could involve `onsite_service` or `supplier_tier`.  

---

#### **Citations**  
- **Trajectory R18, Step 2**: Check B applied when `account_owner_entity_id == applicant_entity_id`.  
- **Trajectory R18, Step 3**: Check C applied when `settlement_channel` was "direct".  
- **Trajectory R18, Step 5**: Check E applied when `data_access` was "anonymous".  
- **Trajectory R18, Step 1**: Check D was inapplicable for "direct" settlements (reward 0).  

This skill is provisional and requires validation against additional trajectories to confirm rules for untested checks (e.g., F) and edge cases.

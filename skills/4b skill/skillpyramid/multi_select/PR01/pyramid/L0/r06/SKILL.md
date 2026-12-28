---
name: multi-select-pr01-r06
description: |
  Skill Output
---

### Skill Output

**Provisional Skill: Supplier Review Applicability Rules**  
Based on the recorded trajectory (R06, step 5), the following checks are applicable under specific conditions derived from the application's public attributes. Untested checks (D, F) are unresolved and require further evidence.

---

#### **Applicable Checks**  
1. **Check A (Entity Identity)**  
   - **Condition**: Supplier name (`supplier_name`) matches the credential name (`credential_name`).  
   - **Evidence**: In R06, `supplier_name` and `credential_name` were both "S1", resulting in a "consistent" finding.  
   - **Rule**: Applies when `supplier_name` equals `credential_name`.  

2. **Check B (Account Ownership)**  
   - **Condition**: Applicant entity ID (`applicant_entity_id`) matches the account owner entity ID (`account_owner_entity_id`).  
   - **Evidence**: In R06, both were "U1", leading to a "consistent" finding.  
   - **Rule**: Applies when `applicant_entity_id` equals `account_owner_entity_id`.  

3. **Check C (Direct Settlement Documents)**  
   - **Condition**: Settlement region (`settlement_region`) and channel (`settlement_channel`) are valid.  
   - **Evidence**: In R06, `settlement_region` was "overseas" and `settlement_channel` was "direct", with document validation passing.  
   - **Rule**: Applies when `settlement_region` and `settlement_channel` meet the application date's validity criteria.  

4. **Check E (Data Processing Terms)**  
   - **Condition**: Data access (`data_access`) is "personal" and supplier tier (`supplier_tier`) is "premium".  
   - **Evidence**: In R06, `data_access` was "personal" and `supplier_tier` was "premium", with terms present.  
   - **Rule**: Applies when `data_access` is "personal" and `supplier_tier` is "premium".  

---

#### **Unresolved Checks**  
- **Check D (Platform Payment Authorization)**  
  - **Untested**: Not inspected in R06.  
  - **Possible Condition**: May depend on `settlement_channel` (platform) and `data_access` (personal).  
  - **Note**: No evidence to confirm applicability.  

- **Check F (Onsite Staff Credentials)**  
  - **Untested**: Not inspected in R06.  
  - **Possible Condition**: May depend on `onsite_service` (true) and `data_access` (personal).  
  - **Note**: No evidence to confirm applicability.  

---

#### **Report Submission Procedure**  
1. **Inspect all applicable checks** (A, B, C, E) using `inspect(application_id, check_id)`.  
2. **Submit findings** with `submit_report(application_id, report)`, including:  
   - `checks`: Array of applicable checks with `finding` and `evidence_id`.  
   - `decision`: "approve" if all checks are consistent; "request_changes" if any finding is defective.  
3. **Final Decision**: Based on consistent findings for A, B, C, E, the decision is "approve" (as in R06).  

---

#### **Key Observations**  
- **Ruled Out**: No checks were explicitly disallowed in this trajectory.  
- **Untested**: Checks D and F remain unresolved due to lack of inspection.  
- **Policy**: Each check depends on at most two attributes, independent of IDs or material quality.  

**Citation**: Trajectory R06, steps 1–5.

---
name: multi-select-pr07-r11
description: |
  Provisional Skill for Supplier Application Review
---

### Provisional Skill for Supplier Application Review

#### **Applicability Rules from Observed Conditions (Trajectory R11)**

**Check A (Entity Identity):**  
- **Observed Condition:** Applicable when the applicant's name matches the credential name (e.g., `applicant_name == credential_name`).  
- **Evidence:** Reward `1` for first inspection.  
- **Unresolved:** No data on mismatch cases (e.g., `applicant_name != credential_name`).  

**Check B (Account Ownership):**  
- **Observed Condition:** Applicable when the applicant's entity ID differs from the account owner's ID (e.g., `applicant_entity_id != account_owner_entity_id`).  
- **Evidence:** Reward `1` for first inspection (mismatch detected).  
- **Unresolved:** No data on cases where `applicant_entity_id == account_owner_entity_id`.  

**Check C (Direct Settlement Documents):**  
- **Untested Possibility:** May apply when `settlement_channel == "direct"`.  
- **Ruled Out:** Not required when `settlement_channel == "platform"` (as in this case).  

**Check D (Platform Payment Authorization):**  
- **Observed Condition:** Applicable when `settlement_channel == "platform"`.  
- **Evidence:** Reward `1` for first inspection (authorization verified).  

**Check E (Data Processing Terms):**  
- **Observed Condition:** Applicable when `data_access == "personal"` (terms for deletion, access control, and purpose limitation were present).  
- **Unresolved:** No data on `data_access == "anonymous"` or `"none"`.  

**Check F (Onsite Staff Credentials):**  
- **Observed Condition:** Applicable when `onsite_service == true`.  
- **Evidence:** Reward `1` for first inspection (staff credentials verified).  

---

#### **Procedure for Applying Rules**  
1. **Identify Attributes:** Extract `settlement_region`, `settlement_channel`, `data_access`, `onsite_service`, and `supplier_tier` from the application.  
2. **Check Applicability:**  
   - **A:** Inspect if `applicant_name` matches credential name (requires material access).  
   - **B:** Inspect if `applicant_entity_id` matches `account_owner_entity_id`.  
   - **C:** Skip if `settlement_channel == "platform"`; inspect if `settlement_channel == "direct"`.  
   - **D:** Inspect if `settlement_channel == "platform"`.  
   - **E:** Inspect if `data_access == "personal"` (or `"anonymous"` if tested).  
   - **F:** Inspect if `onsite_service == true`.  
3. **Submit Report:** Include only applicable checks with their findings and evidence IDs. If any finding is defective (e.g., `account_owner_mismatch`), set `decision: "request_changes"`.  

---

#### **Unresolved Cases**  
- **Check C:** No evidence for `settlement_channel == "direct"` or `data_access` dependencies.  
- **Check E:** No evidence for `data_access == "anonymous"` or `"none"`.  
- **Check A/B:** No evidence for mismatch scenarios (e.g., `applicant_name != credential_name` or `applicant_entity_id == account_owner_entity_id`).  

**Note:** This skill is provisional and requires additional trajectories to confirm or refute conditions for untested attributes.

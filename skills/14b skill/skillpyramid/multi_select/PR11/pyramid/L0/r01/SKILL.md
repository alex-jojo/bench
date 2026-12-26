---
name: multi-select-pr11-r01
description: |
  Provisional Skill for Supplier Review Checks
---

### Provisional Skill for Supplier Review Checks

#### **Applicability Rules (Inferred from Trajectory R01)**
1. **Check B (Account ownership):**  
   - **Applies when** `applicant_entity_id == account_owner_entity_id`.  
   - **Observation:** In R01, the reward was `1` for check B, confirming its applicability when entity IDs match.  
   - **Evidence:** Step 3 of R01 (`observation.facts` shows `applicant_entity_id == account_owner_entity_id`).  

2. **Check D (Platform payment authorization):**  
   - **Does not apply** when `settlement_channel == "direct"`.  
   - **Observation:** In R01, reward was `0` for check D (settlement_channel was `"direct"`), indicating inapplicability.  
   - **Unresolved:** No evidence of applicability for `settlement_channel == "platform"`.  

3. **Check E (Data processing terms):**  
   - **Does not apply** when `data_access == "none"`.  
   - **Observation:** In R01, reward was `0` for check E (data_access was `"none"`), suggesting inapplicability.  
   - **Unresolved:** No evidence for `data_access == "anonymous"` or `"personal"`.  

4. **Check F (Onsite staff credentials):**  
   - **Does not apply** when `onsite_service == false`.  
   - **Observation:** In R01, `onsite_service == false` and check F was untested. No reward or evidence.  

5. **Check A (Entity identity) and C (Direct settlement documents):**  
   - **Unresolved:** No inspections or rewards in R01. No evidence to infer conditions.  

---

#### **Procedure for Applying Rules**
1. **Check B:** Always inspect if `applicant_entity_id` is available. Apply if it matches the account owner’s ID.  
2. **Check D:** Skip if `settlement_channel == "direct"` (as in R01). Inspect only if `settlement_channel == "platform"`.  
3. **Check E:** Skip if `data_access == "none"` (as in R01). Inspect if `data_access == "anonymous"` or `"personal"`.  
4. **Check F:** Skip if `onsite_service == false`. Inspect only if `onsite_service == true`.  
5. **Check A and C:** No evidence in R01; require further data to determine conditions.  

---

#### **Reporting**
- **Include only applicable checks** (e.g., check B in R01).  
- **Decision:** `approve` if all applicable checks are `consistent`; `request_changes` if any finding is `defective`.  
- **Evidence IDs:** Use `evidence_id` from successful inspections (e.g., `V3` for check B in R01).  

---

#### **Unresolved Cases**
- **Check A:** No trajectory data to infer conditions.  
- **Check C:** No trajectory data to infer conditions.  
- **Check D and E:** Only inapplicability confirmed; need more examples to confirm applicability.  

**Cited Trajectory:** R01 (steps 1–4).

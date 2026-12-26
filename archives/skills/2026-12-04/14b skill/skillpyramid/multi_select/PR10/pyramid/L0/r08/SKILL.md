---
name: multi-select-pr10-r08
description: |
  Provisional Skill for Supplier Review Checks
---

### Provisional Skill for Supplier Review Checks

#### **Applicability Rules (Established from Observations)**
1. **Check C (Direct settlement documents)**  
   - **Applies when:** `settlement_channel == "direct"`  
   - **Observation:** In trajectory R08, `settlement_channel` was `"direct"`, and the check was applicable (reward 1).  
   - **Evidence:** `{"certificate_number":"C1","issuer_verified":true,"valid_on_application_date":true}` (evidence ID `V3`).  

2. **Check D (Platform payment authorization)**  
   - **Applies when:** `settlement_channel == "platform"`  
   - **Observation:** In trajectory R08, `settlement_channel` was `"direct"`, and the check was **not** applicable (reward 0).  
   - **Evidence:** `{"applicant_entity_id":"U1","authorized_entity_id":"U1","signature_verified":true}` (evidence ID `V6`).  

3. **Check E (Data processing terms)**  
   - **Applies when:** `data_access != "none"`  
   - **Observation:** In trajectory R08, `data_access` was `"none"`, and the check was **not** applicable (reward 0).  
   - **Evidence:** `{"terms_present":["purpose_limitation","access_control","deletion"]}` (evidence ID `V5`).  

4. **Check F (Onsite staff credentials)**  
   - **Applies when:** `onsite_service == true`  
   - **Observation:** In trajectory R08, `onsite_service` was `false`, and the check was **not** applicable (reward 0).  
   - **Evidence:** `{"applicant_entity_id":"U1","employer_entity_id":"U1","qualification_valid":true}` (evidence ID `V1`).  

---

#### **Unresolved Cases (Need More Data)**
- **Check A (Entity identity):**  
  - **Observation:** Applicable (reward 1) in trajectory R08, but no attributes (e.g., `supplier_tier`, `settlement_region`) were explicitly tied to this outcome.  
  - **Untested Possibility:** May always apply or depend on other attributes (e.g., `supplier_tier == "premium"`).  

- **Check B (Account ownership):**  
  - **Observation:** Applicable (reward 1) in trajectory R08, but no attributes (e.g., `settlement_region`, `supplier_tier`) were explicitly tied to this outcome.  
  - **Untested Possibility:** May always apply or depend on other attributes (e.g., `settlement_region == "domestic"`).  

---

#### **Procedure for Applying Rules**
1. **Identify Public Attributes:**  
   Use `settlement_region`, `settlement_channel`, `data_access`, `onsite_service`, and `supplier_tier` from the application.  

2. **Select Applicable Checks:**  
   - **Check C** if `settlement_channel == "direct"`.  
   - **Check D** if `settlement_channel == "platform"`.  
   - **Check E** if `data_access` is `"anonymous"` or `"personal"`.  
   - **Check F** if `onsite_service == true`.  
   - **Check A** and **Check B** require further data to determine conditions (see unresolved cases).  

3. **Inspect and Submit Report:**  
   - Use `inspect()` for each applicable check.  
   - Include findings and evidence IDs in `submit_report()`.  
   - **Decision:**  
     - `approve` if all applicable checks are consistent.  
     - `request_changes` if any defective material is found (e.g., mismatched entity IDs, missing terms).  

---

#### **Example Application (Trajectory R08)**
- **Applicable Checks:**  
  - **Check B** (reward 1): Account owner ID matched applicant’s (`"U1"`).  
  - **Check C** (reward 1): Direct settlement documents validated.  
- **Report Decision:** `approve` (no defective findings).  

---

#### **Notes**
- **Unresolved Conditions:**  
  - Check A and B’s applicability rules are **not determined** by this trajectory.  
  - A single example cannot establish always/never rules for these checks.  
- **Preserve Alternative Explanations:**  
  - Check A/B may depend on attributes like `supplier_tier` or `settlement_region`, but this requires further data.  

--- 

**Trajectory Reference:**  
- **Check C:** Step 3 (reward 1), evidence ID `V3`.  
- **Check D:** Step 6 (reward 0), evidence ID `V6`.  
- **Check E:** Step 5 (reward 0), evidence ID `V5`.  
- **Check F:** Step 1 (reward 0), evidence ID `V1`.

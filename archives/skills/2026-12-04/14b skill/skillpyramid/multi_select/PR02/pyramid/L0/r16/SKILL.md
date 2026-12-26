---
name: multi-select-pr02-r16
description: |
  Provisional Skill for Supplier Application Review
---

### Provisional Skill for Supplier Application Review

#### **Applicability Rules**
Based on the observed trajectory (R16), the following checks are determined to be required under specific conditions:

1. **Check C (Direct settlement documents)**  
   - **Applies when:** `settlement_channel == "direct"`  
   - **Observation:** In R16, `settlement_channel` was `"direct"`, and the check was required (reward = 1).  
   - **Evidence:** `{"certificate_number": "C1", "issuer_verified": true, "valid_on_application_date": true}`  

2. **Check E (Data processing terms)**  
   - **Applies when:** `data_access == "personal"`  
   - **Observation:** In R16, `data_access` was `"personal"`, and the check was required (reward = 1).  
   - **Evidence:** `{"terms_present": ["purpose_limitation", "access_control", "deletion"]}`  

3. **Check D (Platform payment authorization)**  
   - **Applies when:** `settlement_channel == "platform"`  
   - **Observation:** Not tested in R16 (settlement_channel was `"direct"`).  
   - **Unresolved:** No evidence to confirm applicability for `"platform"`; further data required.  

4. **Check F (Onsite staff credentials)**  
   - **Applies when:** `onsite_service == true`  
   - **Observation:** In R16, `onsite_service` was `false`, and the check was not required.  
   - **Unresolved:** No evidence to confirm applicability for `true`; further data required.  

5. **Check A (Entity identity)**  
   - **Observation:** Required in R16 (reward = 1).  
   - **Unresolved:** No public attribute explicitly linked to this check. The check compared `supplier_name` with `credential_name`, but this does not map to the five defined attributes.  

6. **Check B (Account ownership)**  
   - **Observation:** Required in R16 (reward = 1).  
   - **Unresolved:** No public attribute explicitly linked to this check. The check compared `applicant_entity_id` with `account_owner_entity_id`, but these are not part of the defined attributes.  

---

#### **Procedure for Applying Rules**
1. **Inspect checks based on attributes:**  
   - If `settlement_channel == "direct"`, inspect **Check C**.  
   - If `data_access == "personal"`, inspect **Check E**.  
   - If `settlement_channel == "platform"`, inspect **Check D**.  
   - If `onsite_service == true`, inspect **Check F**.  

2. **Always inspect checks A and B** (no attribute-based rule yet):  
   - These checks were required in R16, but their conditions are unresolved. Further data is needed to determine if they depend on attributes or are always required.  

3. **Submit report:**  
   - Include all applicable checks (e.g., A, B, C, E in R16).  
   - If any finding is defective (e.g., inconsistent terms in E), set `decision = "request_changes"`.  
   - Otherwise, `decision = "approve"`.  

---

#### **Unresolved Cases**
- **Checks A and B:** No public attribute links to their applicability.  
- **Checks D and F:** Only one condition tested (e.g., `settlement_channel == "direct"` for D).  
- **No evidence** of checks being inapplicable (e.g., zero-reward inspections or rejected calls).  

---

#### **Citations**
- **R16, step 1:** Check E required (`data_access == "personal"`).  
- **R16, step 2:** Check B required (no attribute link).  
- **R16, step 3:** Check C required (`settlement_channel == "direct"`).  
- **R16, step 4:** Check A required (no attribute link).  

This skill is provisional and requires further data to resolve unresolved conditions (e.g., checks A, B, D, F).

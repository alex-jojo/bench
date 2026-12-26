---
name: multi-select-pr06-r13
description: |
  Provisional Skill for Supplier Application Review
---

### Provisional Skill for Supplier Application Review

#### **Applicability Rules from Observed Trajectory R13**
1. **Check C (Direct settlement documents)**  
   - **Applies when**: `settlement_channel == "direct"`  
   - **Observation**: In R13, `settlement_channel` was "direct" and the check was rewarded with `1` (applicable).  
   - **Evidence**: `observation.facts` included valid document details (`certificate_number`, `issuer_verified`, `valid_on_application_date`).  

2. **Check E (Data processing terms)**  
   - **Applies when**: `data_access == "personal"`  
   - **Observation**: In R13, `data_access` was "personal" and the check was rewarded with `1` (applicable).  
   - **Evidence**: `observation.facts` confirmed presence of "purpose_limitation", "access_control", and "deletion" terms.  

3. **Check F (Onsite staff credentials)**  
   - **Applies when**: `onsite_service == true`  
   - **Observation**: In R13, `onsite_service` was `true` and the check was rewarded with `1` (applicable).  
   - **Evidence**: `observation.facts` included `applicant_entity_id` and `employer_entity_id`, though `qualification_valid` was `false` (defective material, but still required inspection).  

4. **Check D (Platform payment authorization)**  
   - **Does not apply when**: `settlement_channel == "direct"`  
   - **Observation**: In R13, `settlement_channel` was "direct" and the check was rewarded with `0` (inapplicable).  
   - **Evidence**: `observation.facts` included `authorized_entity_id` and `signature_verified`, but the check was not required for this application.  

---

#### **Unresolved Applicability (Need More Data)**  
- **Check A (Entity identity)**:  
  - **Observed**: Applicable in R13 (`supplier_name` matched `credential_name`).  
  - **Unresolved**: No attribute explicitly triggers this check. Could be always required, or depend on attributes like `supplier_name` or `credential_name`.  

- **Check B (Account ownership)**:  
  - **Observed**: Applicable in R13 (`applicant_entity_id` matched `account_owner_entity_id`).  
  - **Unresolved**: No attribute explicitly triggers this check. Could be always required, or depend on attributes like `applicant_entity_id` or `account_owner_entity_id`.  

---

#### **Procedure for Applying Rules**
1. **Identify public attributes** of the application (e.g., `settlement_channel`, `data_access`, `onsite_service`).  
2. **Apply confirmed rules**:  
   - If `settlement_channel == "direct"`, inspect **Check C**.  
   - If `data_access == "personal"`, inspect **Check E**.  
   - If `onsite_service == true`, inspect **Check F**.  
   - If `settlement_channel == "platform"`, inspect **Check D**.  
3. **For unresolved checks (A, B)**:  
   - Inspect **Check A** and **Check B** regardless of attributes (tentative assumption based on R13).  
4. **Submit report** with all applicable checks and findings. Use `request_changes` if any finding is defective (e.g., `F` in R13).  

---

#### **Key Notes**
- **No single example establishes universal rules**. For A and B, further data is needed to confirm if they are always required or depend on other attributes.  
- **Defective material** (e.g., `F` in R13) still requires inspection and earns a reward (`1`) if the check applies.  
- **Uninspected checks** (e.g., if `settlement_channel == "platform"` in a new application) must be addressed explicitly.  

**Trajectory Reference**: R13 (step 1–7, reward values, and `observation.facts`).

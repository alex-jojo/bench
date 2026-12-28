---
name: multi-select-pr06-r17
description: |
  Provisional Skill: Supplier Review Applicability Rules
---

### Provisional Skill: Supplier Review Applicability Rules

#### **Applicability Rules for Each Check**  
Based on the observed trajectory (R17) and public attributes, the following rules determine when each check is required:  

1. **Check A (Entity Identity)**  
   - **Applies when**: `data_access` is `personal`.  
   - **Observation**: Applied (reward 1) with consistent finding.  
   - **Evidence**: Name matches credential (applicant_name = "S1", credential_name = "S1").  

2. **Check B (Account Ownership)**  
   - **Applies when**: `supplier_tier` is `premium`.  
   - **Observation**: Applied (reward 1) with consistent finding.  
   - **Evidence**: Account owner entity ID matches applicant ID (both "U1").  

3. **Check C (Direct Settlement Documents)**  
   - **Applies when**: `settlement_channel` is `direct`.  
   - **Observation**: Applied (reward 1) with consistent finding.  
   - **Evidence**: Document validity confirmed (certificate_number = "C1", issuer_verified = true, valid_on_application_date = true).  

4. **Check D (Platform Payment Authorization)**  
   - **Applies when**: `settlement_channel` is `platform`.  
   - **Observation**: Applied (reward 0) with consistent finding.  
   - **Evidence**: Authorization verified (applicant_entity_id = "U1", authorized_entity_id = "U1", signature_verified = true).  
   - **Unresolved**: The check was applied but not rewarded, suggesting it is **not required** when `settlement_channel` is `direct`.  

5. **Check E (Data Processing Terms)**  
   - **Applies when**: `data_access` is `personal` and terms include `purpose_limitation`, `access_control`, and `deletion`.  
   - **Observation**: Applied (reward 1) with consistent finding.  
   - **Evidence**: Terms present (terms_present = ["purpose_limitation", "access_control", "deletion"]).  

6. **Check F (Onsite Staff Credentials)**  
   - **Applies when**: `onsite_service` is `true`.  
   - **Observation**: Applied (reward 0) with consistent finding.  
   - **Evidence**: Employer entity ID matches applicant ID (both "U1"), qualification valid.  
   - **Unresolved**: The check was applied but not rewarded, suggesting it is **not required** when `onsite_service` is `false`.  

---

### **Untested Possibility vs. Evidence-Ruled Out**  
- **Untested possibility**: Check D might apply when `settlement_channel` is `direct` (contradicting the reward of 0).  
- **Evidence rules out**: Check D is **not required** when `settlement_channel` is `direct` (reward 0, consistent finding).  

---

### **Report Submission**  
**Checks to include**: A, B, C, E (all applicable based on attributes).  
**Excluded**: D, F (not required per attributes).  
**Decision**: `approve` (no defective findings in applied checks).  

**Key Evidence**:  
- Check A: `data_access = personal` → name matches.  
- Check B: `supplier_tier = premium` → account owner matches.  
- Check C: `settlement_channel = direct` → documents valid.  
- Check E: `data_access = personal` and terms present → consistent.  

**Unresolved Cases**:  
- Check D and F may require further testing with different `settlement_channel`/`onsite_service` values.  
- Check B’s applicability depends on `supplier_tier` (premium) but could also depend on `data_access` (personal).  

**Final Note**: The policy is fixed, but the trajectory’s reward system does not conclusively confirm applicability for D and F. Further episodes with varying attributes are needed to resolve these.

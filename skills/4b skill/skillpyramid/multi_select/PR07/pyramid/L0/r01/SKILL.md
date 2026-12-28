---
name: multi-select-pr07-r01
description: |
  Provisional Skill: Supplier Application Review Rules
---

### Provisional Skill: Supplier Application Review Rules

#### **Applicability Rules for Each Check**  
1. **Check A (Entity Identity)**  
   - **Applies when**: `data_access` is "personal" and `supplier_tier` is "premium".  
   - **Observation**: In the recorded case, the check was applied and found consistent (applicant name matched credential).  
   - **Unresolved**: No evidence rules out this rule in other scenarios.  

2. **Check B (Account Ownership)**  
   - **Applies when**: `supplier_tier` is "premium" (aligned with the recorded case).  
   - **Observation**: The check was applied and found consistent (entity IDs matched).  
   - **Unresolved**: No evidence rules out this rule in other scenarios.  

3. **Check C (Direct Settlement Documents)**  
   - **Applies when**: `settlement_channel` is "direct" and `settlement_region` is "overseas".  
   - **Observation**: The check was applied and found consistent (document valid, issuer verified).  
   - **Unresolved**: No evidence rules out this rule in other scenarios.  

4. **Check E (Data Processing Terms)**  
   - **Applies when**: `data_access` is "personal" and `supplier_tier` is "premium".  
   - **Observation**: The check was applied and found consistent (purpose limitation, access control, deletion terms present).  
   - **Unresolved**: No evidence rules out this rule in other scenarios.  

5. **Check D (Platform Payment Authorization)**  
   - **Applies when**: `settlement_channel` is "platform" and `data_access` is "personal".  
   - **Untested**: Not inspected in the recorded case (settlement_channel is "direct").  

6. **Check F (Onsite Staff Credentials)**  
   - **Applies when**: `onsite_service` is "true" and `data_access` is "personal".  
   - **Rules Out**: Not applied in the recorded case (onsite_service is "false").  

---

#### **Key Observations**  
- **Tested Possibility**: Check C is required when `settlement_channel` is "direct" and `settlement_region` is "overseas" (recorded case).  
- **Untested Possibility**: Check D may apply when `settlement_channel` is "platform" and `data_access` is "personal" (no evidence in this case).  
- **Alternative Explanation**: Check F is not required here due to `onsite_service` being "false", but this could depend on other attributes not observed.  

---

#### **Report Submission**  
For the recorded application (P1):  
- **Applicable Checks**: A, B, C, E (all found consistent).  
- **Decision**: `approve` (no defects detected).  
- **Evidence IDs**: A (V3), B (V2), C (V4), E (V1).  

**Note**: Checks D and F are not applied here, as their applicability depends on unobserved attributes (platform channel or onsite service). Further data would be needed to confirm their rules.

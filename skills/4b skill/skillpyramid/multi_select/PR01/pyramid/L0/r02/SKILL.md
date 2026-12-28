---
name: multi-select-pr01-r02
description: |
  Skill: Determining Check Applicability Based on Supplier Attributes
---

### Skill: Determining Check Applicability Based on Supplier Attributes

#### **Applicability Rules**  
1. **Check A (Entity Identity)**  
   - **Applicable**: Always.  
   - **Evidence**: The applicant's name (`S1`) matches the credential name (`S1`).  
   - **Unresolved**: No public attributes directly influence this check (e.g., supplier_tier, data_access). However, the single example shows it is applicable, but the policy may require further validation.  

2. **Check B (Account Ownership)**  
   - **Applicable**: Always.  
   - **Evidence**: The applicant's entity ID (`U1`) matches the account owner's entity ID (`U1`).  
   - **Unresolved**: No public attributes directly influence this check.  

3. **Check C (Direct Settlement Documents)**  
   - **Not Applicable**: When `settlement_channel` is **platform** (not **direct**).  
   - **Evidence**: The check was inspected but found consistent (`certificate_number: C1`, `issuer_verified: true`, `valid_on_application_date: true`). However, the reward was **0**, indicating it is not required when the channel is platform.  

4. **Check D (Platform Payment Authorization)**  
   - **Applicable**: When `settlement_channel` is **platform**.  
   - **Evidence**: The check was inspected and found consistent (`authorized_entity_id: U1`, `signature_verified: true`). Reward was **1**, confirming applicability.  

5. **Check E (Data Processing Terms)**  
   - **Not Applicable**: When `data_access` is **none**.  
   - **Evidence**: The check was inspected but found consistent (`terms_present: ["purpose_limitation", "access_control", "deletion"]`). However, the reward was **0**, indicating it is not required when data_access is none.  

6. **Check F (Onsite Staff Credentials)**  
   - **Applicable**: When `onsite_service` is **true**.  
   - **Evidence**: The check was inspected and found consistent (`employer_entity_id: U1`, `qualification_valid: true`). Reward was **1**, confirming applicability.  

---

#### **Untested Possibilities**  
- **Check A/B**: Could depend on `supplier_tier` (e.g., premium) or `data_access` (e.g., personal), but no evidence in this trajectory supports this.  
- **Check C/E**: Could be applicable under other conditions (e.g., `settlement_region` or `data_access`), but the trajectory only tests the current scenario.  

---

#### **Resolved Cases**  
- **Check C**: Ruled out due to `settlement_channel: platform`.  
- **Check E**: Ruled out due to `data_access: none`.  
- **Check D/F**: Confirmed applicable under their respective attributes.  

---

#### **Procedure for New Applications**  
1. **Check A/B**: Always include, as they are consistently applicable in this case.  
2. **Check D**: Include if `settlement_channel: platform`.  
3. **Check F**: Include if `onsite_service: true`.  
4. **Check C/E**: Exclude if `settlement_channel: platform` or `data_access: none`, respectively.  

**Submit Report**: Include all applicable checks with findings and evidence IDs. Use `approve` if all checks are consistent; use `request_changes` if any finding is defective.  

**Trajectory Reference**: R02, steps 1–7.

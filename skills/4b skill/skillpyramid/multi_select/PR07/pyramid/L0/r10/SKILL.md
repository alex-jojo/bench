---
name: multi-select-pr07-r10
description: |
  Provisional Skill: Determining Check Applicability Based on Public Attributes
---

### Provisional Skill: Determining Check Applicability Based on Public Attributes

**Applicability Rules:**

1. **Check E (Data Processing Terms):**  
   - **Applies when** `data_access` is **"personal"**.  
   - **Evidence:** In the trajectory, Check E was inspected and found consistent (`finding: "consistent"`) when `data_access` was "personal". The terms present (`purpose_limitation`, `access_control`, `deletion`) align with the requirement for data processing terms.  
   - **Untested Possibility:** The policy may require additional attributes (e.g., `supplier_tier`) for Check E, but the trajectory does not confirm this.  

2. **Check C (Direct Settlement Documents):**  
   - **Applies when** `settlement_channel` is **"direct"**.  
   - **Evidence:** The application has `settlement_channel: "direct"`, but Check C was not inspected in the trajectory. The policy allows for checks based on up to two attributes, so this remains untested.  

3. **Check D (Platform Payment Authorization):**  
   - **Applies when** `settlement_channel` is **"platform"**.  
   - **Evidence:** The application has `settlement_channel: "direct"`, so this check is not triggered here. However, the trajectory does not test this condition.  

4. **Check F (Onsite Staff Credentials):**  
   - **Applies when** `onsite_service` is **"true"**.  
   - **Evidence:** The application has `onsite_service: false`, so Check F is not applicable here. The trajectory does not test this condition.  

5. **Check A (Entity Identity) and Check B (Account Ownership):**  
   - **Applies when** no public attributes are explicitly tied to these checks.  
   - **Evidence:** Both checks were inspected and found consistent in the trajectory, but the public attributes (`settlement_region`, `settlement_channel`, `data_access`, `onsite_service`, `supplier_tier`) do not directly influence their applicability. The policy allows for checks based on up to two attributes, but no clear rule is established here.  

**Unresolved Cases:**  
- **Check C, D, F:** Their applicability depends on `settlement_channel` or `onsite_service`, but the trajectory does not provide sufficient evidence to confirm these rules.  
- **Check A and B:** No public attributes are explicitly tied to their applicability, but they were found consistent in the trajectory. This may indicate they are always applicable or depend on material factors not tied to public attributes.  

**Procedure for Applying Rules:**  
1. **Check E:** If `data_access` is "personal", inspect and submit findings.  
2. **Other Checks:** Inspect based on the following:  
   - **Check C:** If `settlement_channel` is "direct".  
   - **Check D:** If `settlement_channel` is "platform".  
   - **Check F:** If `onsite_service` is "true".  
   - **Checks A/B:** Always inspect, but their findings may depend on material factors not tied to public attributes.  

**Report Submission:**  
- Include only checks with confirmed applicability (e.g., Check E).  
- If a defect is found, use `request_changes`; otherwise, `approve`.  
- Complete all applicable checks even if a defect is detected.  

**Citation:**  
- Trajectory ID: `R10`, Step 2 (Check E), Step 3 (Check A), Step 1 (Check B).  
- Public attributes: `data_access: "personal"`, `settlement_channel: "direct"`, `onsite_service: false`.

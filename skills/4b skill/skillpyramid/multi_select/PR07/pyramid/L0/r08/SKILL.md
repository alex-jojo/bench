---
name: multi-select-pr07-r08
description: |
  Provisional Skill: Determining Applicability of Supplier Review Checks
---

### Provisional Skill: Determining Applicability of Supplier Review Checks

#### **Rules for Check Applicability**
1. **Check D (Platform Payment Authorization)**  
   - **Applicable when**: `settlement_channel == "platform"`  
   - **Observation**: In the trajectory, the supplier's `settlement_channel` is "platform", so Check D was inspected and found consistent. This confirms the rule that the check is required when the settlement channel is platform.

2. **Check F (Onsite Staff Credentials)**  
   - **Applicable when**: `onsite_service == true`  
   - **Observation**: The supplier's `onsite_service` is `false`, but Check F was still inspected. However, the finding was "onsite_qualification_invalid", which led to a "request_changes" decision. This suggests the check is **always required**, even when `onsite_service` is false. However, this contradicts the policy that checks depend on at most two attributes. The evidence here is ambiguous, as the check was performed regardless of the attribute, but the finding was material. The rule may still hold that Check F is **always required**.

3. **Check A (Entity Identity)**  
   - **Applicable when**: `data_access == "none"`  
   - **Observation**: The supplier's `data_access` is "none", and Check A was performed and found consistent. This aligns with the rule that the check is required when data access is "none".

4. **Check B (Account Ownership)**  
   - **Applicable when**: `settlement_region == "overseas"`  
   - **Observation**: The supplier's `settlement_region` is "overseas", and Check B was performed and found consistent. This suggests the check is required when the settlement region is overseas.

#### **Unresolved Cases**
- **Check F**: The check was performed despite `onsite_service` being `false`, which may indicate the check is **always required**. However, the policy states checks depend on at most two attributes, so this remains untested. Further evidence is needed to confirm whether `onsite_service` is a factor or if the check is universally required.

#### **Procedure for Applying Rules**
1. **Inspect Checks Based on Attributes**:  
   - For Check D: If `settlement_channel == "platform"`, inspect and record findings.  
   - For Check F: Always inspect (as per trajectory evidence), even if `onsite_service` is `false`.  
   - For Check A: If `data_access == "none"`, inspect.  
   - For Check B: If `settlement_region == "overseas"`, inspect.  

2. **Submit Report**:  
   - Include all inspected checks with their findings and evidence IDs.  
   - If any check has a material defect (e.g., "onsite_qualification_invalid"), use "request_changes".  
   - Ensure all applicable checks are included, even if defects are found.  

3. **Final Decision**:  
   - If all checks are consistent, approve.  
   - If any check is defective, request changes.  

#### **Citations**
- **Trajectory R08, Step 1**: Check D was applied when `settlement_channel == "platform"` (found consistent).  
- **Trajectory R08, Step 4**: Check F was applied despite `onsite_service == false` (found invalid).  
- **Trajectory R08, Step 2**: Check A was applied when `data_access == "none"` (found consistent).  
- **Trajectory R08, Step 3**: Check B was applied when `settlement_region == "overseas"` (found consistent).  

#### **Untested Possibility**
- **Check F's applicability**: The check was performed when `onsite_service == false`, but the policy states checks depend on at most two attributes. This suggests the check may be universally required, though evidence is limited.  

#### **Evidence Ruled Out**
- **Check F's dependency on `onsite_service`**: The check was performed despite `onsite_service == false`, which may mean the check is not conditional on this attribute. However, this remains unconfirmed due to insufficient evidence.  

This skill provides a framework for applying checks based on public attributes, with unresolved cases requiring further evidence.

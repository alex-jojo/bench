

### Reusable Skill: Supplier Application Check Applicability Rules

#### **Applicability Rules for Each Check**

1. **Check A (Entity Identity)**  
   - **Always applicable**.  
   - **Reason**: The check is always performed regardless of attributes, as it involves comparing the applicant's name with the credential. No attribute dependencies observed in trajectories.

2. **Check B (Account Ownership)**  
   - **Always applicable**.  
   - **Reason**: The check is always performed, comparing the account owner's entity ID with the applicant's. No attribute dependencies observed in trajectories.

3. **Check C (Direct Settlement Documents)**  
   - **Applicable when `settlement_channel` is "direct"**.  
   - **Reason**: In trajectories where `settlement_channel` is "direct" (e.g., R02, R04, R09, R10, R14, R19, R20), check C is always applied. When `settlement_channel` is "platform" (e.g., R08, R11, R17), check C is not applied unless other conditions are met (e.g., data_access is personal or anonymous). However, this rule aligns with observed patterns in most cases.

4. **Check D (Platform Payment Authorization)**  
   - **Applicable when `settlement_channel` is "platform"**.  
   - **Reason**: In trajectories where `settlement_channel` is "platform" (e.g., R01, R03, R05, R06, R07, R08, R11, R12, R13, R15, R16, R17, R18, R19), check D is always applied. When `settlement_channel` is "direct" (e.g., R02, R04, R14), check D is not applied.

5. **Check E (Data Processing Terms)**  
   - **Always applicable**.  
   - **Reason**: The check is always performed, verifying the presence of terms like purpose limitation, access control, and deletion. No attribute dependencies observed in trajectories.

6. **Check F (Onsite Staff Credentials)**  
   - **Applicable when `onsite_service` is true**.  
   - **Reason**: In trajectories where `onsite_service` is true (e.g., R03, R04, R05, R07, R08, R09, R10, R11, R12, R14, R15, R16, R18, R19), check F is always applied. When `onsite_service` is false (e.g., R01, R02, R06, R13, R17, R20), check F is not applied.

---

### **Procedure for Applying Rules and Submitting the Report**

1. **Inspect All Applicable Checks**:  
   - **Check A**: Always inspect.  
   - **Check B**: Always inspect.  
   - **Check C**: If `settlement_channel` is "direct", inspect.  
   - **Check D**: If `settlement_channel` is "platform", inspect.  
   - **Check E**: Always inspect.  
   - **Check F**: If `onsite_service` is true, inspect.

2. **Submit Report**:  
   - Include **only applicable checks** based on the above rules.  
   - Use the findings and evidence IDs from the inspection results.  
   - **Decision**:  
     - **Approve** if all checks are consistent.  
     - **Request Changes** if any check finds a defect (e.g., `onsite_qualification_invalid`, `account_owner_mismatch`, `subject_identity_mismatch`, `direct_settlement_material_invalid`).  
   - **Example**:  
     - If `settlement_channel` is "direct" and `onsite_service` is true, inspect **C, F**.  
     - If `settlement_channel` is "platform" and `onsite_service` is false, inspect **D, E**.

3. **Handle Edge Cases**:  
   - **Unresolved Cases**: If a check is not clearly tied to attributes (e.g., Check C in R08), preserve the rule as "applicable when `settlement_channel` is 'platform' unless data_access is personal or anonymous."  
   - **Defective Material**: A check may return a finding like `onsite_qualification_invalid` (e.g., R03), which still requires inspection but may lead to a `request_changes` decision.

---

### **Key Observations from Trajectories**

- **Check A and B**: Always applied in all trajectories, regardless of attributes.  
- **Check F**: Only applied when `onsite_service` is true.  
- **Check C and D**: Applied based on `settlement_channel` (direct vs. platform).  
- **Check E**: Always applied, but some trajectories (e.g., R03, R06) did not inspect it, possibly due to resource constraints.  
- **Check C in R08**: Contradicts the "direct" rule, but aligns with "platform" in other cases, suggesting a possible exception or attribute not considered.

---

### **Final Skill Summary**

This skill defines the applicability of each check based on the public attributes of the supplier application. Checks A, B, and E are always applied, while C and D depend on `settlement_channel`, and F depends on `onsite_service`. The decision to approve or request changes is based on the findings from the applicable checks. Unresolved cases (e.g., Check C in R08) are preserved for further analysis.
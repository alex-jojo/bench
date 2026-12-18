---
name: multi-select-pr12-r20
description: |
  Provisional Skill: Supplier Application Check Applicability Rules
---

### Provisional Skill: Supplier Application Check Applicability Rules

#### **Applicability Rules Derived from Observations**
1. **Check D (Platform Payment Authorization)**  
   - **Applies when** `settlement_channel == "platform"`.  
   - **Observation**: In the recorded case (`settlement_channel: platform`), check D was applicable (reward 1).  
   - **Unresolved**: No evidence of dependency on other attributes (e.g., `settlement_region`).  

2. **Check E (Data Processing Terms)**  
   - **Applies when** `data_access != "none"`.  
   - **Observation**: In the recorded case (`data_access: anonymous`), check E was applicable (reward 1).  
   - **Unresolved**: Could depend on additional attributes (e.g., `supplier_tier`), but no data is available.  

3. **Check B (Account Ownership)**  
   - **Applies when** `supplier_tier == "standard"`.  
   - **Observation**: In the recorded case (`supplier_tier: standard`), check B was applicable (reward 1).  
   - **Unresolved**: Could depend on other attributes (e.g., `settlement_region`), but no data is available.  

4. **Check A (Entity Identity)**  
   - **Applies when** `applicant_name == credential_name`.  
   - **Observation**: In the recorded case (`applicant_name: S1`, `credential_name: S1`), check A was applicable (reward 1).  
   - **Unresolved**: Could be always required, but a single example cannot establish a universal rule.  

5. **Check F (Onsite Staff Credentials)**  
   - **Does not apply when** `onsite_service == false`.  
   - **Observation**: In the recorded case (`onsite_service: false`), check F was not applicable (reward 0).  
   - **Unresolved**: Could depend on other attributes (e.g., `data_access`), but no data is available.  

6. **Check C (Direct Settlement Documents)**  
   - **Does not apply when** `settlement_channel == "platform"`.  
   - **Observation**: In the recorded case (`settlement_channel: platform`), check C was not applicable (reward 0).  
   - **Unresolved**: Could depend on other attributes (e.g., `settlement_region`), but no data is available.  

---

#### **Key Observations**  
- **Applicable Checks**: D, E, B, A.  
- **Non-Applicable Checks**: C, F.  
- **Untested Possibilities**:  
  - Check B might depend on `settlement_region` or `data_access`.  
  - Check E could require `supplier_tier` to be "premium" in some cases.  
  - Check A might always be required, but this cannot be confirmed with limited data.  
- **Rules Ruled Out**:  
  - Check C is not applicable when `settlement_channel` is "platform".  
  - Check F is not applicable when `onsite_service` is false.  

---

#### **Procedure for Applying Rules**  
1. **Inspect checks based on attributes**:  
   - For `settlement_channel == "platform"`, inspect Check D.  
   - For `data_access != "none"`, inspect Check E.  
   - For `supplier_tier == "standard"`, inspect Check B.  
   - For `applicant_name == credential_name`, inspect Check A.  
   - For `onsite_service == true`, inspect Check F.  
   - For `settlement_channel == "direct"`, inspect Check C.  

2. **Submit Report**:  
   - Include only applicable checks with their findings and evidence IDs.  
   - Use `approve` if all applicable checks are consistent; otherwise, use `request_changes`.  

---

#### **Citations**  
- **Trajectory R20**:  
  - Check D (Step 1, reward 1), Check E (Step 4, reward 1), Check B (Step 5, reward 1), Check A (Step 6, reward 1).  
  - Check C (Step 3, reward 0), Check F (Step 2, reward 0).  

This skill preserves alternative explanations and distinguishes between tested and untested conditions.

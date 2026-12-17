

### Reusable Skill for Supplier Application Review

#### **Applicability Rules**
1. **Check A (Entity Identity)**  
   - **Always required**.  
   - **Rule**: Applicable for all applications, regardless of attributes.  
   - **Evidence**: All inspected instances (R01–R20) show reward 1 for Check A, indicating universal applicability.  

2. **Check B (Account Ownership)**  
   - **Always required**.  
   - **Rule**: Applicable for all applications, regardless of attributes.  
   - **Evidence**: All inspected instances (R01–R20) show reward 1 for Check B, indicating universal applicability.  

3. **Check C (Direct Settlement Documents)**  
   - **Conditional**: Applicable **only if** `settlement_channel` is **direct** and `data_access` is **not none**.  
   - **Unresolved**: Conflicting evidence in R08 and R09 (both `settlement_channel` = direct, `data_access` = anonymous, but reward varies).  
   - **Evidence**:  
     - **Applicable**: R09 (reward 1), R10 (reward 1).  
     - **Not Applicable**: R02 (reward 0), R04 (reward 0), R08 (reward 0).  

4. **Check D (Platform Payment Authorization)**  
   - **Conditional**: Applicable **only if** `settlement_channel` is **platform**.  
   - **Rule**: Directly tied to `settlement_channel`.  
   - **Evidence**:  
     - **Applicable**: R03 (reward 1), R06 (reward 1), R17 (reward 1).  
     - **Not Applicable**: R02 (reward 0), R04 (reward 0), R07 (reward 0).  

5. **Check E (Data Processing Terms)**  
   - **Conditional**: Applicable **if** `data_access` is **not none** **or** `supplier_tier` is **premium**.  
   - **Unresolved**: Conflicting evidence in R07 (reward 0, `data_access` = none, `tier` = standard) and R15 (reward 0, `data_access` = anonymous, `tier` = standard).  
   - **Evidence**:  
     - **Applicable**: R01 (reward 1), R04 (reward 1), R05 (reward 1), R08 (reward 1), R10 (reward 1), R12 (reward 1), R18 (reward 1), R20 (reward 1).  
     - **Not Applicable**: R07 (reward 0), R13 (reward 0), R15 (reward 0), R19 (reward 0).  

6. **Check F (Onsite Staff Credentials)**  
   - **Conditional**: Applicable **only if** `onsite_service` is **true**.  
   - **Rule**: Directly tied to `onsite_service`.  
   - **Evidence**:  
     - **Applicable**: R03 (reward 1), R04 (reward 1), R08 (reward 1), R09 (reward 1), R10 (reward 1), R12 (reward 1), R14 (reward 1), R15 (reward 1), R18 (reward 1), R19 (reward 1), R20 (reward 1).  
     - **Not Applicable**: R16 (reward 0, `onsite_service` = false).  

---

#### **Procedure for Applying Rules**
1. **Inspect Checks A and B** for all applications (always required).  
2. **Inspect Check D** if `settlement_channel` is **platform**.  
3. **Inspect Check F** if `onsite_service` is **true**.  
4. **Inspect Check C** if `settlement_channel` is **direct** and `data_access` is **not none** (unresolved, but follow this rule unless conflicting evidence arises).  
5. **Inspect Check E** if `data_access` is **not none** or `supplier_tier` is **premium** (unresolved, but follow this rule unless conflicting evidence arises).  

#### **Unresolved Cases**
- **Check C**: Conflicting results when `settlement_channel` = direct and `data_access` = anonymous.  
- **Check E**: Conflicting results when `data_access` = none or anonymous and `supplier_tier` = standard.  

#### **Example Report Submission**
For an application with `settlement_channel` = platform, `onsite_service` = true, and `data_access` = personal:  
- **Applicable Checks**: A, B, D, F.  
- **Decision**: `approve` if all findings are consistent; `request_changes` if any defects are found.  

This skill ensures compliance with the fixed policy while acknowledging unresolved conditions for Checks C and E.
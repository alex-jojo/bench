---
name: multi-select-pr02-r13
description: |
  Provisional Skill: Supplier Review Applicability Rules
---

### Provisional Skill: Supplier Review Applicability Rules

#### **Applicability Rules for Each Check**
1. **Check A (Entity Identity)**  
   - **Always required**.  
   - **Evidence**: Consistent in trajectory `R13` (reward 1).  
   - **Untested possibility**: No evidence rules out its applicability.  

2. **Check B (Account Ownership)**  
   - **Always required**.  
   - **Evidence**: Consistent in trajectory `R13` (reward 1).  
   - **Untested possibility**: No evidence rules out its applicability.  

3. **Check C (Direct Settlement Documents)**  
   - **Requires**: `settlement_channel = "direct"`.  
   - **Evidence**: Not inspected in `R13` (settlement_channel = "platform").  
   - **Ruled out**: Not applicable in this case.  

4. **Check D (Platform Payment Authorization)**  
   - **Requires**: `settlement_channel = "platform"`.  
   - **Evidence**: Consistent in `R13` (reward 1).  
   - **Untested possibility**: No evidence rules out its applicability.  

5. **Check E (Data Processing Terms)**  
   - **Requires**: `data_access = "personal"`.  
   - **Evidence**: Consistent in `R13` (reward 1).  
   - **Untested possibility**: No evidence rules out its applicability.  

6. **Check F (Onsite Staff Credentials)**  
   - **Requires**: `onsite_service = true`.  
   - **Evidence**: Not inspected in `R13` (onsite_service = false).  
   - **Ruled out**: Not applicable in this case.  

---

#### **Key Inferences**
- **Always required checks**: A and B are universally applicable, as they do not depend on attributes (e.g., entity identity and account ownership are baseline requirements).  
- **Attribute-dependent checks**:  
  - **D** and **E** apply when `settlement_channel` is "platform" and `data_access` is "personal", respectively.  
  - **C** and **F** apply only when `settlement_channel` is "direct" or `onsite_service` is "true", which are not triggered in this case.  
- **Untested possibilities**: Checks C and F are not evaluated in this trajectory, so their applicability remains unresolved.  

---

#### **Procedure for Applying Rules**
1. **Inspect all checks** based on the five public attributes:  
   - **A**: Always required.  
   - **B**: Always required.  
   - **C**: If `settlement_channel = "direct"`.  
   - **D**: If `settlement_channel = "platform"`.  
   - **E**: If `data_access = "personal"`.  
   - **F**: If `onsite_service = "true"`.  
2. **Submit a report** with findings and evidence IDs for all applicable checks.  
3. **Decision**: Use `approve` if all applicable checks are consistent; use `request_changes` if any finding is defective.  

---

#### **Unresolved Cases**
- **Check C**: Not tested in this trajectory, so its applicability depends on `settlement_channel = "direct"`.  
- **Check F**: Not tested in this trajectory, so its applicability depends on `onsite_service = "true"`.  

**Note**: The policy is fixed, and each check’s applicability is determined solely by the five public attributes, not by IDs, material quality, or other checks.

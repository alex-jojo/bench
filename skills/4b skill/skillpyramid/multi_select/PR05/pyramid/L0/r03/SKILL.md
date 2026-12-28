---
name: multi-select-pr05-r03
description: |
  Skill: Supplier Application Review Applicability Rules
---

### Skill: Supplier Application Review Applicability Rules

#### **Applicability Rules for Each Check**
1. **Check A (Entity Identity)**  
   - **Always required**.  
   - **Evidence**: The check was successfully inspected (reward 1) with consistent findings, regardless of attributes.  
   - **Rule**: Always applies, independent of attributes.

2. **Check B (Account Ownership)**  
   - **Always required**.  
   - **Evidence**: The check was successfully inspected (reward 1) with consistent findings, regardless of attributes.  
   - **Rule**: Always applies, independent of attributes.

3. **Check C (Direct Settlement Documents)**  
   - **Required when `settlement_channel` is "direct"**.  
   - **Evidence**: The check was inspected (reward 1), but the material was invalid.  
   - **Rule**: Applies only when `settlement_channel` is "direct".

4. **Check D (Platform Payment Authorization)**  
   - **Required when `settlement_channel` is "platform"**.  
   - **Evidence**: The check was inspected (reward 0), indicating it is not required when `settlement_channel` is "direct".  
   - **Rule**: Applies only when `settlement_channel` is "platform".

5. **Check E (Data Processing Terms)**  
   - **Required when `data_access` is "personal"**.  
   - **Evidence**: The check was successfully inspected (reward 1) with consistent findings.  
   - **Rule**: Applies only when `data_access` is "personal".

6. **Check F (Onsite Staff Credentials)**  
   - **Required when `onsite_service` is "true"**.  
   - **Evidence**: The check was inspected (reward 0), indicating it is not required when `onsite_service` is "false".  
   - **Rule**: Applies only when `onsite_service` is "true".

---

#### **Unresolved Cases and Alternative Explanations**
- **Check D**: The trajectory shows the check is not required when `settlement_channel` is "direct". However, no evidence directly rules out the possibility that it might apply in other contexts (e.g., if `settlement_channel` is "platform").  
- **Check F**: The check is not required when `onsite_service` is "false", but this could be due to the specific material (invalid credential) rather than a general rule. Further evidence would be needed to confirm the rule.

---

#### **Procedure for Applying Rules**
1. **Identify Attributes**: Extract `settlement_channel`, `data_access`, and `onsite_service` from the application.  
2. **Check Applicability**:  
   - **A/B**: Always apply.  
   - **C**: Apply if `settlement_channel` is "direct".  
   - **D**: Apply if `settlement_channel` is "platform".  
   - **E**: Apply if `data_access` is "personal".  
   - **F**: Apply if `onsite_service` is "true".  
3. **Inspect Material**: For applicable checks, use `inspect` with the corresponding `material_handle`.  
4. **Submit Report**: Include all applicable checks with findings and evidence IDs. If any check returns a defective material (e.g., `C` with invalid validity), use `request_changes`.  

---

#### **Key Evidence from Trajectory**
- **Check C**: Invalid material found (valid_on_application_date: false) but still required due to `settlement_channel` being "direct".  
- **Check D**: Not required when `settlement_channel` is "direct" (reward 0).  
- **Check F**: Not required when `onsite_service` is "false" (reward 0).  

This skill is grounded in the trajectory's observations and aligns with the fixed review policy. Unresolved cases (e.g., Check D's applicability in other contexts) require further evidence.

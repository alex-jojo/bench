---
name: multi-select-pr07-r02
description: |
  Skill: Determining Applicable Checks Based on Supplier Attributes
---

### Skill: Determining Applicable Checks Based on Supplier Attributes  

#### **Applicable Checks**  
- **Check A (Entity Identity)**: Always required.  
  - **Evidence**: The check was inspected (reward 1) and found consistent, regardless of attributes.  
  - **Rule**: Always applies, independent of attributes.  

- **Check B (Account Ownership)**: Always required.  
  - **Evidence**: Inspected (reward 1) and found consistent, regardless of attributes.  
  - **Rule**: Always applies, independent of attributes.  

- **Check C (Direct Settlement Documents)**: Required when **settlement_channel is "direct"**.  
  - **Evidence**: Inspected (reward 1) and found consistent. The check aligns with the "direct" settlement_channel in the application.  
  - **Rule**: Applies if `settlement_channel == "direct"`.  

#### **Untested Possibilities**  
- **Check D (Platform Payment Authorization)**: **Not required** in this case.  
  - **Evidence**: Inspected (reward 0) and found consistent, but the reward indicates the check does not apply. The application has `settlement_channel == "direct"`, which may exclude this check.  
  - **Rule**: Not applicable when `settlement_channel == "direct"`.  

- **Check E (Data Processing Terms)**: **Not required** in this case.  
  - **Evidence**: Inspected (reward 0) and found consistent, but the reward suggests the check does not apply. The `data_access == "none"` may exclude this check.  
  - **Rule**: Not applicable when `data_access == "none"`.  

- **Check F (Onsite Staff Credentials)**: **Not required** in this case.  
  - **Evidence**: Inspected (reward 0) and found consistent, but the reward indicates the check does not apply. The `onsite_service == false` may exclude this check.  
  - **Rule**: Not applicable when `onsite_service == false`.  

#### **Preserved Alternative Explanations**  
- **Check D**: Could be required if `settlement_channel == "platform"`, but the current application uses "direct", so it is excluded.  
- **Check E**: Could be required if `data_access == "personal"`, but the current application uses "none", so it is excluded.  
- **Check F**: Could be required if `onsite_service == true`, but the current application uses "false", so it is excluded.  

#### **Procedure**  
1. **Inspect all checks** (A–F) in any order.  
2. **Apply checks based on attributes**:  
   - **Check A/B**: Always apply.  
   - **Check C**: Apply if `settlement_channel == "direct"`.  
   - **Check D/E/F**: Apply only if attributes match specific conditions (e.g., `settlement_channel == "platform"`, `data_access == "personal"`, `onsite_service == true`).  
3. **Submit a report** with findings and evidence IDs for all applicable checks.  
4. **Decision**: Use `approve` if all applicable checks are consistent; `request_changes` if any check is defective.  

#### **Citation**  
- **Trajectory R02, Step 1–6**: Checks A, B, C applied with rewards 1, 1, 1. Checks D, E, F applied with rewards 0, 0, 0.  
- **Trajectory R02, Step 7**: Report submitted with `approve` decision.  

This skill is grounded in the observed applicability of checks A, B, and C, and the exclusion of others based on the provided attributes. Unresolved cases (e.g., Check D in other contexts) are preserved as potential future rules.

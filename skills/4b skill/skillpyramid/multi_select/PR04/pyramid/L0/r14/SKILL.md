---
name: multi-select-pr04-r14
description: |
  Provisional Skill: Supplier Review Applicability Rules
---

### Provisional Skill: Supplier Review Applicability Rules

#### **Applicability Rules for Each Check**  
Based on the recorded trajectory and public attributes, the following rules determine which checks apply to a supplier application:

1. **Check A (Entity Identity)**  
   - **Always required**.  
   - **Reason**: The check compares the applicant's name with the credential name, which is independent of the public attributes. The trajectory shows it was applied and found consistent.  
   - **Unresolved**: No evidence rules out this check in general; it is always required regardless of attributes.  

2. **Check B (Account Ownership)**  
   - **Always required**.  
   - **Reason**: The check compares the applicant's entity ID with the account owner's entity ID. The trajectory shows it was applied and found a mismatch (applicant: `U1`, account owner: `U2`).  
   - **Unresolved**: The check depends on entity IDs, which are not public attributes. The policy states checks depend on at most two public attributes, but this case is ambiguous.  

3. **Check C (Direct Settlement Documents)**  
   - **Only if `settlement_channel` is "direct"**.  
   - **Evidence**: The trajectory’s application has `settlement_channel` as "platform", so this check was not applied.  
   - **Untested**: No evidence confirms or denies applicability when `settlement_channel` is "direct".  

4. **Check D (Platform Payment Authorization)**  
   - **Applies if `settlement_channel` is "platform"**.  
   - **Evidence**: The trajectory’s application has `settlement_channel` as "platform", and this check was applied and found consistent.  
   - **Unresolved**: No evidence rules out this check in other cases.  

5. **Check E (Data Processing Terms)**  
   - **Applies if `data_access` is "personal"**.  
   - **Evidence**: The trajectory’s application has `data_access` as "personal", and this check was applied and found consistent.  
   - **Unresolved**: No evidence rules out this check in other cases.  

6. **Check F (Onsite Staff Credentials)**  
   - **Applies if `onsite_service` is "true"**.  
   - **Evidence**: The trajectory’s application has `onsite_service` as "true", and this check was applied and found consistent.  
   - **Unresolved**: No evidence rules out this check in other cases.  

---

#### **Distinguish Tested vs. Untested Possibilities**  
- **Tested**:  
  - **Check C** is ruled out in this case because the `settlement_channel` is "platform", so the check does not apply.  
  - **Check B** is always required, as evidenced by its application and finding in the trajectory.  

- **Untested**:  
  - **Check C** is untested in this trajectory. The applicability depends on `settlement_channel` being "direct", but no evidence is provided for this condition.  
  - **Check B** may depend on non-public attributes (entity IDs), which the policy does not explicitly define.  

---

#### **Procedure for Applying Rules**  
1. **Inspect all checks** based on the five public attributes:  
   - **Check A**: Always required.  
   - **Check B**: Always required.  
   - **Check C**: Only if `settlement_channel` is "direct".  
   - **Check D**: If `settlement_channel` is "platform".  
   - **Check E**: If `data_access` is "personal".  
   - **Check F**: If `onsite_service` is "true".  

2. **Submit a report** with findings for all applicable checks, including evidence IDs and decisions.  
   - **Decision**: Use `approve` if all checks are consistent; use `request_changes` if any check is defective (e.g., Check B in the trajectory).  

3. **Preserve alternative explanations**:  
   - For untested checks (e.g., Check C), assume the policy may depend on non-public attributes or other factors.  
   - For checks with ambiguous applicability (e.g., Check B), rely on the trajectory’s findings but note unresolved conditions.  

---

#### **Key Observations from Trajectory R14**  
- **Check B** was applied and found defective (account owner mismatch), confirming it is always required.  
- **Check C** was not inspected, so its applicability remains unresolved.  
- **Check D, E, F** were applied and found consistent, aligning with their attribute-based rules.  

This skill ensures compliance with the fixed review policy, prioritizing checks based on public attributes while preserving ambiguity for untested cases.

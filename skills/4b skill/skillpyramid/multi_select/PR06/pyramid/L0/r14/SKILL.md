---
name: multi-select-pr06-r14
description: |
  Provisional Skill: Applicability Rules for Supplier Review Checks
---

### Provisional Skill: Applicability Rules for Supplier Review Checks  
Based on the recorded trajectory (R14, step 4), the following rules are inferred for check applicability, grounded in the public attributes and inspection outcomes:  

---

#### **Check C: Direct settlement documents**  
- **Applicability Rule**:  
  - **Applies** if `settlement_channel` is **direct**.  
  - **Does not apply** if `settlement_channel` is **platform**.  
- **Evidence**:  
  - In the recorded episode, `settlement_channel` was **direct**, and check C was successfully inspected (reward 1).  
  - The check validated **consistent** results (certificate number, issuer verification, validity).  
- **Unresolved Possibility**:  
  - If `settlement_channel` is **platform**, check C is **not required**. However, this scenario is untested in the provided data.  

---

#### **Check A: Entity identity**  
- **Applicability Rule**:  
  - **Always applies** (no explicit attribute dependency).  
  - The check compares the applicant's name with the credential, which is not tied to the five public attributes.  
- **Evidence**:  
  - The check was applied and found **consistent** (applicant name "S1" matched the credential).  
  - No attribute (e.g., `supplier_tier`, `data_access`, etc.) directly influences this check.  
- **Unresolved Possibility**:  
  - The check may be required regardless of attributes, but this is not confirmed by the trajectory.  

---

#### **Check B: Account ownership**  
- **Applicability Rule**:  
  - **Always applies** (no explicit attribute dependency).  
  - The check compares entity IDs, which are not tied to the five public attributes.  
- **Evidence**:  
  - The check was applied and found **consistent** (entity IDs "U1" matched).  
  - No attribute (e.g., `settlement_region`, `onsite_service`, etc.) directly influences this check.  
- **Unresolved Possibility**:  
  - The check may be required regardless of attributes, but this is not confirmed by the trajectory.  

---

#### **Untested Checks (D, E, F)**  
- **Check D: Platform payment authorization**  
  - **Not tested** in the trajectory.  
  - **Possibility**: If `settlement_channel` is **platform**, check D would apply. However, this is unconfirmed.  
- **Check E: Data processing terms**  
  - **Not tested** in the trajectory.  
  - **Possibility**: If `data_access` is **personal**, check E would apply. However, this is unconfirmed.  
- **Check F: Onsite staff credentials**  
  - **Not tested** in the trajectory.  
  - **Possibility**: If `onsite_service` is **true**, check F would apply. However, this is unconfirmed.  

---

### Summary of Rules  
- **Check C** is **required** when `settlement_channel` is **direct**.  
- **Checks A and B** are **always required**, but their applicability is not tied to the five public attributes.  
- **Checks D, E, F** are **untested** and their applicability depends on unobserved attributes.  

### Report Submission Procedure  
For a new application:  
1. **Inspect Check C** if `settlement_channel` is **direct**.  
2. **Inspect Checks A and B** regardless of attributes (as they are always required).  
3. **Inspect D, E, F** only if their attributes (e.g., `settlement_channel`, `data_access`, `onsite_service`) match the conditions in the policy.  
4. Submit a report with findings and evidence IDs, using `approve` if all checks are consistent.  

**Note**: This skill is provisional and may require further validation with additional trajectories.

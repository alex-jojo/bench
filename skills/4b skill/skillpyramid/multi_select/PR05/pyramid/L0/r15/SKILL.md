---
name: multi-select-pr05-r15
description: |
  Provisional Skill: Supplier Review Applicability Rules
---

### Provisional Skill: Supplier Review Applicability Rules

#### **Applicable Checks and Conditions**  
Based on the trajectory **R15** (application `P1`), the following checks are determined to apply under specific conditions:  

1. **Check C (Direct settlement documents)**  
   - **Condition**: `settlement_channel = "direct"`  
   - **Observation**: Applied when `settlement_channel` is `direct` (observed in `P1`).  
   - **Evidence**: The check was successfully inspected (reward = 1) and found consistent.  

2. **Check F (Onsite staff credentials)**  
   - **Condition**: `onsite_service = true`  
   - **Observation**: Applied when `onsite_service` is `true` (observed in `P1`).  
   - **Evidence**: The check was successfully inspected (reward = 1) and found consistent.  

3. **Check A (Entity identity)**  
   - **Condition**: `data_access = "anonymous"`  
   - **Observation**: Applied when `data_access` is `anonymous` (observed in `P1`).  
   - **Evidence**: The check was successfully inspected (reward = 1) and found consistent.  

4. **Check B (Account ownership)**  
   - **Condition**: Always required (no explicit attribute dependency in this trajectory).  
   - **Observation**: Applied regardless of attributes (observed in `P1`).  
   - **Evidence**: The check was successfully inspected (reward = 1) and found consistent.  

---

#### **Untested Possibility**  
- **Check E (Data processing terms)**  
  - **Unresolved Condition**: Not inspected in this trajectory.  
  - **Evidence**: The check was not performed (no reward or finding).  
  - **Rule Exclusion**: The check may apply when `data_access = "personal"` (as per the definition of `data_access`), but this is untested here.  

---

#### **Rules Excluded by Evidence**  
- **Check D (Platform payment authorization)**  
  - **Excluded Condition**: `settlement_channel = "platform"` is not met (observed `settlement_channel = "direct"`).  
  - **Evidence**: The check was not inspected (no reward or finding).  

---

#### **Final Report Submission**  
For application `P1`, submit the following checks with findings:  
- **Check A**: Consistent (evidence ID: `V3`).  
- **Check B**: Consistent (evidence ID: `V2`).  
- **Check C**: Consistent (evidence ID: `V1`).  
- **Check F**: Consistent (evidence ID: `V4`).  

**Decision**: `approve` (all checks applied and consistent).  

---

#### **Notes**  
- **Check E** and **Check D** are untested in this trajectory and require further evidence to determine applicability.  
- **Check B** is always required, but this is inferred from the single example (no explicit attribute dependency).  
- **Check A** is applied when `data_access = "anonymous"`, as observed in this case.  

This skill is grounded in the provided trajectory and adheres to the policy of using at most two attributes per check.

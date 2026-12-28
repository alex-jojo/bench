---
name: multi-select-pr10-r07
description: |
  Provisional Skill: Supplier Review Check Applicability Rules
---

### Provisional Skill: Supplier Review Check Applicability Rules

#### **Applicable Checks and Conditions**  
Based on the trajectory, the following checks are determined to apply under specific conditions derived from the public attributes of the application:

1. **Check A (Entity Identity)**  
   - **Condition**: `supplier_tier == "premium"`  
   - **Observation**: Applied in the trajectory when the supplier tier is "premium".  
   - **Evidence**: The check was successfully inspected (reward = 1) with consistent findings.  

2. **Check C (Direct Settlement Documents)**  
   - **Condition**: `settlement_channel == "direct"`  
   - **Observation**: Applied in the trajectory when the settlement channel is "direct".  
   - **Evidence**: The check was successfully inspected (reward = 1) with consistent findings.  

3. **Check E (Data Processing Terms)**  
   - **Condition**: `data_access == "personal"`  
   - **Observation**: Applied in the trajectory when data access is "personal".  
   - **Evidence**: The check was successfully inspected (reward = 1) with consistent findings.  

4. **Check F (Onsite Staff Credentials)**  
   - **Condition**: `onsite_service == true`  
   - **Observation**: Applied in the trajectory when onsite service is "true".  
   - **Evidence**: The check was successfully inspected (reward = 1) with consistent findings.  

---

#### **Unconfirmed or Untested Possibilities**  
- **Check B (Account Ownership)** and **Check D (Platform Payment Authorization)**:  
  - **Evidence**: Not inspected in this trajectory.  
  - **Unresolved**: No conditions or attributes are known to trigger these checks in this case.  
  - **Policy Note**: These checks may apply under other conditions (e.g., `settlement_region` or `supplier_tier`), but the trajectory does not provide evidence.  

---

#### **Rules and Exclusions**  
- **Always Required**:  
  - **Check A** is tied to `supplier_tier == "premium"`.  
  - **Check C** is tied to `settlement_channel == "direct"`.  
  - **Check E** is tied to `data_access == "personal"`.  
  - **Check F** is tied to `onsite_service == true`.  

- **Excluded**:  
  - **Check B** and **Check D** are not triggered by the attributes in this trajectory.  
  - **Check A** is not required when `supplier_tier == "standard"` (untested).  

---

#### **Procedure for Applying Rules**  
1. **Inspect all checks** based on the five public attributes:  
   - For each check, verify if its condition (e.g., `settlement_channel == "direct"`) is met.  
   - If the condition is met, inspect the check (e.g., `inspect("C")`).  
   - If the check is defective, continue inspecting other applicable checks.  

2. **Submit the report**:  
   - Include only **applicable checks** with their findings and evidence IDs.  
   - Use `approve` if all findings are consistent; use `request_changes` if any defect is found.  

---

#### **Example for New Application**  
For a new application with:  
- `settlement_region = "domestic"`  
- `settlement_channel = "direct"`  
- `data_access = "personal"`  
- `onsite_service = true`  
- `supplier_tier = "premium"`  

**Applicable Checks**: A, C, E, F.  
**Decision**: `approve` (if all findings are consistent).  

---

#### **Unresolved Cases**  
- **Check B** and **Check D** remain untested.  
- **Check A** may apply to other tiers (e.g., "standard") if evidence exists.  
- **Check E** could apply to `data_access == "anonymous"` if tested.  

This skill is derived from the provided trajectory and assumes the policy is fixed. Further evidence is needed to confirm or refine rules for untested checks.

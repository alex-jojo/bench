---
name: multi-select-pr07-r13
description: |
  Provisional Skill: Supplier Application Review Policy
---

### Provisional Skill: Supplier Application Review Policy

#### **Applicability Rules (Confirmed from Observations)**
1. **Check C (Direct settlement documents)**  
   - **Applies when:** `settlement_channel == "direct"`  
   - **Observation:** In trajectory R13 (step 2), check C was applied and rewarded (1) for an application with `settlement_channel: "direct"`.  
   - **Evidence:** The check verified document validity for direct settlements.

2. **Check F (Onsite staff credentials)**  
   - **Does not apply when:** `onsite_service == false`  
   - **Observation:** In trajectory R13 (no inspection), check F was not performed for an application with `onsite_service: false`.  
   - **Evidence:** The absence of onsite service likely excludes the need for staff credential verification.

3. **Check B (Account ownership)**  
   - **Unresolved condition:** No clear attribute dependency.  
   - **Observation:** Check B was applied (reward 1) in trajectory R13, but the attributes (`settlement_region: "domestic"`, `settlement_channel: "direct"`) do not directly correlate with its requirement.  
   - **Possibility:** May depend on account ownership rules unrelated to the five public attributes (e.g., internal system flags).

#### **Untested Possibilities**
- **Check A (Entity identity):**  
  - **Unresolved:** No attribute dependency inferred. Applied in R13 but no attribute (e.g., `supplier_name`) was explicitly tied to its requirement.  
  - **Possibility:** Always required, or dependent on `supplier_tier` (e.g., premium tiers).

- **Check D (Platform payment authorization):**  
  - **Unresolved:** Not tested in R13 (application used `settlement_channel: "direct"`).  
  - **Possibility:** Required when `settlement_channel == "platform"`.

- **Check E (Data processing terms):**  
  - **Unresolved:** Not tested in R13 (application had `data_access: "anonymous"`).  
  - **Possibility:** Required when `data_access == "personal"` or `data_access == "anonymous"`.

#### **Procedure for Future Applications**
1. **Inspect checks based on attributes:**  
   - **Check C** if `settlement_channel == "direct"`.  
   - **Check F** if `onsite_service == true`.  
   - **Check B, A, D, E** require further evidence to determine attribute dependencies.  

2. **Report only applicable checks:**  
   - Use findings and evidence IDs from successful inspections.  
   - If any applicable check has a **defective finding** (e.g., `account_owner_mismatch` in R13), submit `request_changes`.  

3. **Preserve alternatives:**  
   - Do not assume rules for untested checks (e.g., D, E, A).  
   - Use remaining calls to inspect ambiguous checks if budget allows.  

#### **Key Constraints**
- **No single example establishes a rule** (e.g., Check A’s applicability remains unresolved).  
- **Defective material** (e.g., `account_owner_mismatch`) may still earn a reward (1) if the check applies.  
- **Final decision** is `approve` only if all applicable checks have non-defective findings.  

**Citations:**  
- Trajectory R13 (step 2 for Check C, step 3 for Check B).  
- Policy constraints from initial instructions (max two attributes per check).

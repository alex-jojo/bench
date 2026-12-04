---
name: multi-select-pr08-r07
description: |
  Provisional Skill for Supplier Review Policy
---

### Provisional Skill for Supplier Review Policy

#### **Applicability Rules for Checks**
Based on observations in trajectory **R07** (application `P1` with attributes: `settlement_region=domestic`, `settlement_channel=platform`, `data_access=personal`, `onsite_service=false`, `supplier_tier=premium`), the following provisional rules are inferred:

1. **Check D (Platform payment authorization)**  
   - **Applies when**: `settlement_channel = "platform"`  
   - **Observation**: Inspected successfully with finding `"consistent"` (evidence `V1`). The check was triggered by the `platform` settlement channel.  
   - **Supported by**: Trajectory R07, step 1.  

2. **Check E (Data processing terms)**  
   - **Applies when**: `data_access = "personal"` or `"anonymous"`  
   - **Observation**: Inspected successfully with finding `"consistent"` (evidence `V3`). The `personal` data access level likely triggered this check.  
   - **Supported by**: Trajectory R07, step 3.  

3. **Check B (Account ownership)**  
   - **Applies always** (no attribute condition identified).  
   - **Observation**: Inspected with finding `"account_owner_mismatch"` (evidence `V4`). The check was performed regardless of attributes.  
   - **Note**: No attribute condition is evident; further data is needed to confirm if this is always required.  
   - **Supported by**: Trajectory R07, step 4.  

4. **Check A (Entity identity)**  
   - **Applies always** (no attribute condition identified).  
   - **Observation**: Inspected successfully with finding `"consistent"` (evidence `V2`). The check was performed regardless of attributes.  
   - **Note**: No attribute condition is evident; further data is needed to confirm if this is always required.  
   - **Supported by**: Trajectory R07, step 2.  

5. **Check C (Direct settlement documents)**  
   - **Unresolved**: Not inspected in this trajectory. No evidence of applicability conditions.  
   - **Note**: Requires further inspection to determine if tied to `settlement_region = "domestic"` or other attributes.  

6. **Check F (Onsite staff credentials)**  
   - **Unresolved**: Not inspected in this trajectory. No evidence of applicability conditions.  
   - **Note**: May depend on `onsite_service = true`, but this was `false` in the current application.  

---

#### **Procedure for Applying Rules**
1. **Inspect checks based on attributes**:  
   - For `settlement_channel = "platform"`, inspect **Check D**.  
   - For `data_access = "personal"` or `"anonymous"`, inspect **Check E**.  
   - Always inspect **Check B** and **Check A** (based on current evidence).  

2. **Report findings**:  
   - Include only applicable checks (e.g., **D**, **E**, **B**, **A** in this case).  
   - Use findings and evidence IDs from inspections (e.g., `V1`, `V2`, etc.).  
   - If any finding is defective (e.g., **B**'s `account_owner_mismatch`), submit `request_changes`.  

3. **Handle unresolved checks**:  
   - **C** and **F** may be skipped unless attributes suggest applicability (e.g., `onsite_service = true` for **F**).  

---

#### **Unresolved Cases**
- **Check C** and **F** require further inspection to determine conditions (e.g., `settlement_region = "domestic"` for **C**, `onsite_service = true` for **F**).  
- **Check A** and **B** may be always required, but this cannot be confirmed with a single trajectory.  

**Cite**: Trajectory R07 (steps 1–5).

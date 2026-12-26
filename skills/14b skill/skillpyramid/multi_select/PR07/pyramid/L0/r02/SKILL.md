---
name: multi-select-pr07-r02
description: |
  Provisional Skill for Supplier Application Review
---

### Provisional Skill for Supplier Application Review

#### **Applicability Rules (Based on Observed Trajectory R02)**

1. **Check C: Direct Settlement Documents**  
   - **Applies when**: `settlement_channel == "direct"`  
   - **Evidence**: In R02, the check was rewarded `1` (applies) for `settlement_channel: "direct"`.  
   - **Untested**: Whether this applies to `settlement_channel: "platform"` (requires further data).

2. **Check D: Platform Payment Authorization**  
   - **Applies when**: `settlement_channel == "platform"`  
   - **Evidence**: In R02, the check was rewarded `0` (does not apply) for `settlement_channel: "direct"`.  
   - **Untested**: Whether this applies to `settlement_channel: "platform"` (requires further data).

3. **Check E: Data Processing Terms**  
   - **Applies when**: `data_access != "none"` (i.e., `"anonymous"` or `"personal"`)  
   - **Evidence**: In R02, the check was rewarded `0` (does not apply) for `data_access: "none"`.  
   - **Untested**: Whether this applies to `data_access: "anonymous"` or `"personal"` (requires further data).

4. **Check F: Onsite Staff Credentials**  
   - **Applies when**: `onsite_service == true`  
   - **Evidence**: In R02, the check was rewarded `0` (does not apply) for `onsite_service: false`.  
   - **Untested**: Whether this applies to `onsite_service: true` (requires further data).

5. **Check A: Entity Identity**  
   - **Unresolved**: No clear dependency on attributes. Rewarded `1` in R02, but no attributes (e.g., `supplier_name`, `credential_name`) are explicitly tied to the five public attributes.  
   - **Note**: Cannot infer a rule from this single example.

6. **Check B: Account Ownership**  
   - **Unresolved**: Rewarded `1` in R02, but no attributes (e.g., `applicant_entity_id`, `account_owner_entity_id`) are explicitly tied to the five public attributes.  
   - **Note**: Cannot infer a rule from this single example.

---

#### **Procedure for Applying Rules**
1. **Inspect checks based on attributes**:
   - Use **Check C** if `settlement_channel == "direct"`.
   - Use **Check D** if `settlement_channel == "platform"`.
   - Use **Check E** if `data_access != "none"`.
   - Use **Check F** if `onsite_service == true`.
   - **Check A** and **Check B** are always inspected (due to reward `1` in R02), but their conditions remain unresolved.

2. **Submit report**:
   - Include only checks that were **successfully inspected** (with `finding: "consistent"` or `defective`).
   - If any check has a **defective finding**, set `decision: "request_changes"`.  
   - Otherwise, set `decision: "approve"`.

---

#### **Unresolved Cases**
- **Check A** and **Check B**: No attribute dependencies can be inferred from this trajectory. Requires additional examples to determine applicability rules.  
- **Check D**, **E**, and **F**: Rules are inferred from this trajectory but require validation against other applications (e.g., `settlement_channel: "platform"`, `data_access: "personal"`, `onsite_service: true`).  

#### **Citations**
- Trajectory R02, steps 1–6: Observations for checks A–F and their rewards.  
- Policy constraints: Each check depends on at most two attributes (per environment instructions).  

--- 

**Note**: This skill is provisional and must be validated against additional trajectories.

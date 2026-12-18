---
name: multi-select-pr12-r06
description: |
  Provisional Skill: Supplier Application Check Applicability Rules
---

### Provisional Skill: Supplier Application Check Applicability Rules

#### **Applicability Rules Inferred from Observations**
1. **Check B (Account ownership)**  
   - **Applicable when**: `applicant_entity_id == account_owner_entity_id`  
   - **Evidence**: Trajectory R06 (Step 2, reward 1). The applicant's entity ID (`U1`) matched the account owner's entity ID (`U1`), triggering applicability.  
   - **Untested possibility**: Could depend on `supplier_tier` (e.g., premium tiers require stricter checks), but no data exists to confirm.  

2. **Check A (Entity identity)**  
   - **Always applicable** (reward 1 on first inspection, Step 3).  
   - **Observation**: Found a "subject_identity_mismatch" (applicant name `S1` vs. credential `S2`), but the reward confirms applicability regardless of finding validity.  
   - **Untested possibility**: Might depend on `data_access` (e.g., "none" could exempt it), but no evidence rules this out.  

3. **Check C (Direct settlement documents)**  
   - **Applicable only if**: `settlement_channel == "direct"`  
   - **Evidence**: Trajectory R06 (Step 1, reward 0). The application used `settlement_channel == "platform"`, making it inapplicable.  
   - **Ruled out**: No reward for inspecting C on this application, confirming inapplicability under these conditions.  

4. **Checks D, E, F**  
   - **Unresolved**: No inspections or rewards recorded in the trajectory.  
   - **Possible dependencies**:  
     - **D (Platform payment authorization)**: Likely depends on `settlement_channel == "platform"` and `data_access`.  
     - **E (Data processing terms)**: Likely depends on `data_access` (e.g., "personal" requires explicit terms).  
     - **F (Onsite staff credentials)**: Likely depends on `onsite_service == true`.  

#### **Procedure for Applying Rules**  
1. **Check Applicability**:  
   - For each check, evaluate against the policy’s two-attribute constraints.  
   - Example: Check B requires `applicant_entity_id == account_owner_entity_id`.  
2. **Inspect Applicable Checks**:  
   - Use `inspect(application_id, check_id)` for checks with confirmed applicability.  
   - Example: Inspect Check B first if `applicant_entity_id == account_owner_entity_id`.  
3. **Submit Report**:  
   - Include all applicable checks with findings and evidence IDs.  
   - Use `decision: "request_changes"` if any findings are defective (e.g., Check A’s mismatch).  

#### **Unresolved Cases**  
- **Check D, E, F**: No historical data to determine dependencies.  
- **Check A’s dependency**: Could depend on `data_access`, but the evidence does not clarify this.  

#### **Citations**  
- **Check B**: Trajectory R06, Step 2 (reward 1).  
- **Check C**: Trajectory R06, Step 1 (reward 0).  
- **Check A**: Trajectory R06, Step 3 (reward 1).  

This skill preserves alternative explanations (e.g., untested dependencies) while distinguishing ruled-out conditions (e.g., Check C’s inapplicability under platform settlement).

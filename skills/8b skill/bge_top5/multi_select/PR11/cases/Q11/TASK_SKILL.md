<trajectory_skill id="R02">


### Provisional Skill for Supplier Application Review

#### **Applicability Rules for Checks**
1. **Check A (Entity identity)**  
   - **Applicable when**: Always required (no attribute dependency identified in this trajectory).  
   - **Evidence**: Applied in trajectory R02 (reward 1).  
   - **Unresolved**: A single example cannot confirm an "always" rule. Further testing is needed to verify if this check is universally required or depends on unseen attributes.

2. **Check B (Account ownership)**  
   - **Applicable when**: Always required (no attribute dependency identified in this trajectory).  
   - **Evidence**: Applied in trajectory R02 (reward 1).  
   - **Unresolved**: Similar to Check A, this rule is inferred from a single example. Further validation is required.

3. **Check C (Direct settlement documents)**  
   - **Applicable when**: `settlement_channel == "direct"`.  
   - **Evidence**: Applied in trajectory R02 (reward 1).  
   - **Ruled Out**: Not applicable if `settlement_channel != "direct"` (e.g., "platform").

4. **Check D (Platform payment authorization)**  
   - **Applicable when**: `settlement_channel == "platform"`.  
   - **Evidence**: Not applied in trajectory R02 (reward 0 for untested check).  
   - **Unresolved**: Requires testing on applications with `settlement_channel == "platform"` to confirm.

5. **Check E (Data processing terms)**  
   - **Applicable when**: `data_access != "none"` (i.e., "anonymous" or "personal").  
   - **Evidence**: Applied in trajectory R02 (reward 1).  
   - **Ruled Out**: Not applicable if `data_access == "none"`.

6. **Check F (Onsite staff credentials)**  
   - **Applicable when**: `onsite_service == true`.  
   - **Evidence**: Applied in trajectory R02 (reward 1).  
   - **Ruled Out**: Not applicable if `onsite_service == false`.

---

#### **Observations and Unresolved Cases**
- **Check A and B**: No attribute dependency was observed in this trajectory. They may be always required, but this cannot be confirmed without additional data.  
- **Check D**: Not tested in this case (settlement_channel was "direct"), so its applicability rule remains unverified.  
- **Check C, E, F**: Rules are confirmed based on the observed attributes.  

#### **Procedure for New Applications**
1. **Inspect applicable checks** based on the attributes:  
   - Check A and B: Always inspect.  
   - Check C: If `settlement_channel == "direct"`.  
   - Check D: If `settlement_channel == "platform"`.  
   - Check E: If `data_access != "none"`.  
   - Check F: If `onsite_service == true`.  
2. **Submit findings** with evidence IDs from successful inspections.  
3. **Decision**:  
   - `approve` if all applicable checks pass.  
   - `request_changes` if any defective finding is detected.  

#### **Citations**
- **Trajectory R02**:  
  - Check A: Step 1 (reward 1).  
  - Check B: Step 3 (reward 1).  
  - Check C: Step 5 (reward 1).  
  - Check E: Step 4 (reward 1).  
  - Check F: Step 2 (reward 1).  
  - Check D: Not inspected.  

#### **Unresolved Conditions**
- Rules for Check A and B may depend on attributes not tested in this trajectory.  
- Check D’s applicability rule requires further validation.  

--- 

This skill is provisional and must be updated with additional data to refine rules for Checks A, B, and D.
</trajectory_skill>

<trajectory_skill id="R04">


### Provisional Skill: Supplier Application Review Rules

#### **Applicability Rules Derived from Observations**
1. **Check B (Account Ownership)**  
   - **Applicable when**: `supplier_tier == "standard"`  
     - Observed in trajectory R04 (supplier_tier: standard, reward: 1).  
     - **Unresolved**: No data for premium tier; could depend on other attributes (e.g., settlement_region).  
   - **Evidence**: Inspected material handle `M2` (entity IDs matched).  

2. **Check A (Entity Identity)**  
   - **Always applicable** (no observed exclusions).  
     - Observed in trajectory R04 (reward: 1, finding: mismatch).  
     - **Unresolved**: Could depend on settlement_region or data_access, but no evidence rules this out.  

3. **Check E (Data Processing Terms)**  
   - **Applicable when**: `data_access == "anonymous"`  
     - Observed in trajectory R04 (data_access: anonymous, reward: 1).  
     - **Unresolved**: Could also apply to "personal" data_access, but no data to confirm.  

#### **Excluded Possibilities**
- **Check C (Direct Settlement Documents)**:  
  - **Not applicable** in this case (settlement_channel: platform, settlement_region: overseas).  
  - **Unresolved**: Could depend on settlement_region or channel, but no data to confirm.  
- **Check D (Platform Payment Authorization)**:  
  - **Untested**; no observations in trajectory R04.  
- **Check F (Onsite Staff Credentials)**:  
  - **Untested**; no observations in trajectory R04.  

#### **Key Constraints**
- **Material Defects Do Not Affect Applicability**:  
  - Check A failed (identity mismatch) but was still applicable (reward: 1).  
- **Single Example Cannot Establish Rules**:  
  - Check B’s rule (`supplier_tier == "standard"`) is provisional; other tiers may differ.  
- **Policy Independence**:  
  - Checks depend on at most two attributes, not IDs or material quality.  

#### **Procedure for New Applications**
1. **Inspect Checks Based on Attributes**:  
   - For `supplier_tier == "standard"`, inspect Check B.  
   - For `data_access == "anonymous"`, inspect Check E.  
   - Always inspect Check A.  
2. **Submit Report**:  
   - Include all applicable checks with findings and evidence IDs.  
   - Use `request_changes` if any check has a defective finding (e.g., Check A’s mismatch).  

#### **Unresolved Cases**
- Rules for Checks C, D, F remain untested.  
- Check B’s dependency on `supplier_tier` may not generalize to premium tiers.  

**Cited Trajectory**: R04 (steps 1–4), observations for Check A, B, and E.
</trajectory_skill>

<trajectory_skill id="R10">


### Provisional Skill for Supplier Application Review

#### **Applicability Rules Derived from Observations**
1. **Check B (Account Ownership)**  
   - **Applicable when**: The applicant's entity ID matches the account owner's entity ID (observed in trajectory R10, step 1).  
   - **Evidence**: `applicant_entity_id == account_owner_entity_id` (facts from step 1).  
   - **Unresolved**: No other attribute combinations tested. May depend on supplier tier or other attributes not observed here.

2. **Check D (Platform Payment Authorization)**  
   - **Applicable when**: `settlement_channel == "platform"` (observed in trajectory R10, step 2).  
   - **Evidence**: `authorized_entity_id == applicant_entity_id` and `signature_verified == true` (facts from step 2).  
   - **Unresolved**: No data for `settlement_channel == "direct"`.

3. **Check E (Data Processing Terms)**  
   - **Applicable when**: `data_access == "anonymous"` (observed in trajectory R10, step 3).  
   - **Evidence**: All required terms (`purpose_limitation`, `access_control`, `deletion`) present (facts from step 3).  
   - **Unresolved**: No data for `data_access == "personal"` or `data_access == "none"`.

4. **Check A (Entity Identity)**  
   - **Applicable always** (observed in trajectory R10, step 4).  
   - **Evidence**: `applicant_name != credential_name` (finding: "subject_identity_mismatch").  
   - **Unresolved**: No evidence to rule out dependency on attributes like `supplier_tier` or `onsite_service`.

#### **Observed Findings and Evidence IDs**
- **Check B**: Finding "consistent", Evidence ID `V1` (step 1).  
- **Check D**: Finding "consistent", Evidence ID `V2` (step 2).  
- **Check E**: Finding "consistent", Evidence ID `V3` (step 3).  
- **Check A**: Finding "subject_identity_mismatch", Evidence ID `V4` (step 4).  

#### **Decision Logic**
- **Approve** if all applicable checks pass.  
- **Request Changes** if any applicable check fails (e.g., Check A in this case).  

#### **Unresolved Cases**
- **Check B**: No evidence to confirm or deny dependency on `supplier_tier` or other attributes.  
- **Check A**: No attribute-based rule established; may require inspection regardless of attributes.  
- **Check C (Direct Settlement Documents)** and **Check F (Onsite Staff Credentials)**: Not inspected in this trajectory; applicability rules remain unknown.  

#### **Procedure for Future Applications**
1. Inspect **B**, **D**, **E** based on `settlement_channel` and `data_access`.  
2. Inspect **A** regardless of attributes (as observed).  
3. Inspect **C** and **F** if their applicability rules are later determined.  
4. Submit report with findings and decision based on results.  

#### **Citations**
- Trajectory R10, steps 1–5.  
- Policy: Checks depend on at most two attributes (e.g., `settlement_channel` for D, `data_access` for E).  

This skill is provisional and applies only to the observed conditions in the provided trajectory.
</trajectory_skill>

<trajectory_skill id="R15">


### Provisional Skill: Supplier Application Review Rules

#### **Applicability Rules for Checks**
1. **Check A (Entity Identity)**  
   - **Applicable when**: `supplier_tier == "premium"` (observed in trajectory R15).  
   - **Finding**: "subject_identity_mismatch" (material defect).  
   - **Untested**: Could depend on other attributes (e.g., `settlement_region`), but no evidence rules this out.  

2. **Check B (Account Ownership)**  
   - **Applicable when**: `data_access == "personal"` (observed in trajectory R15).  
   - **Finding**: "consistent" (material valid).  
   - **Untested**: Could depend on `settlement_channel` or `settlement_region`, but no evidence rules this out.  

3. **Check F (Onsite Staff Credentials)**  
   - **Applicable when**: `onsite_service == true` (observed in trajectory R15).  
   - **Finding**: "consistent" (material valid).  
   - **Untested**: Could depend on `data_access` or `supplier_tier`, but no evidence rules this out.  

4. **Check E (Data Processing Terms)**  
   - **Applicable when**: `data_access == "personal"` (observed in trajectory R15).  
   - **Finding**: "consistent" (material valid).  
   - **Untested**: Could depend on `supplier_tier` or `settlement_region`, but no evidence rules this out.  

#### **Excluded Possibilities**
- **Check C (Direct Settlement Documents)**:  
  - **Not inspected** in trajectory R15. Applicability depends on `settlement_channel == "direct"` (observed as `direct` in R15), but no evidence confirms or denies its rule.  
- **Check D (Platform Payment Authorization)**:  
  - **Not inspected** in trajectory R15. Applicability depends on `settlement_channel == "platform"` (observed as `direct` in R15), but no evidence confirms or denies its rule.  

#### **Procedure for New Applications**
1. **Inspect Checks Based on Attributes**:  
   - Apply **Check A** if `supplier_tier == "premium"`.  
   - Apply **Check B** if `data_access == "personal"`.  
   - Apply **Check F** if `onsite_service == true`.  
   - Apply **Check E** if `data_access == "personal"`.  
2. **Submit Report**:  
   - Include all applicable checks with findings and evidence IDs from inspections.  
   - Use `request_changes` if any finding is defective (e.g., Check A's "subject_identity_mismatch").  
   - Complete remaining checks even after defects.  

#### **Unresolved Cases**
- **Check C and D**: Applicability rules remain untested. Further examples are needed to determine dependencies (e.g., `settlement_channel` or `settlement_region`).  
- **Generalization**: Rules inferred from R15 may not apply to all applications (e.g., `supplier_tier == "standard"` or `data_access == "anonymous"`).  

#### **Citations**
- **Trajectory R15**:  
  - Step 1: Check A applied (`supplier_tier == "premium"`).  
  - Step 2: Check B applied (`data_access == "personal"`).  
  - Step 3: Check F applied (`onsite_service == true`).  
  - Step 4: Check E applied (`data_access == "personal"`).  

This skill is provisional and requires validation with additional trajectories to confirm or refine rules.
</trajectory_skill>

<trajectory_skill id="R18">


### Provisional Skill for Supplier Application Review

#### **Applicability Rules Derived from Trajectory R18**
1. **Check A (Entity Identity)**  
   - **Applicable if** `data_access` is `none`.  
   - **Observation**: In trajectory R18, `data_access` was `none`, and check A was inspected with reward 1.  
   - **Unresolved**: No evidence rules out other conditions (e.g., `settlement_region` or `supplier_tier` affecting applicability).  

2. **Check B (Account Ownership)**  
   - **Applicable if** `supplier_tier` is `standard`.  
   - **Observation**: In trajectory R18, `supplier_tier` was `standard`, and check B was inspected with reward 1.  
   - **Unresolved**: No evidence rules out other conditions (e.g., `onsite_service` or `settlement_channel`).  

3. **Check F (Onsite Staff Credentials)**  
   - **Applicable if** `onsite_service` is `true`.  
   - **Observation**: In trajectory R18, `onsite_service` was `true`, and check F was inspected with reward 1.  
   - **Unresolved**: No evidence rules out other conditions (e.g., `settlement_region` or `data_access`).  

#### **Excluded Possibilities**
- **Check C (Direct Settlement Documents)**: Not inspected in R18. Applicability may depend on `settlement_channel` (e.g., `direct`), but this is untested.  
- **Check D (Platform Payment Authorization)**: Not inspected in R18. Applicability may depend on `settlement_channel` (e.g., `platform`), but this is untested.  
- **Check E (Data Processing Terms)**: Not inspected in R18. Applicability may depend on `data_access` (e.g., `personal`), but this is untested.  

#### **Procedure for Applying Rules**
1. **Inspect Applicable Checks**:  
   - Use `inspect` for checks A, B, F if their conditions match the application's attributes (as derived above).  
   - For example:  
     - If `data_access` is `none`, inspect check A.  
     - If `supplier_tier` is `standard`, inspect check B.  
     - If `onsite_service` is `true`, inspect check F.  

2. **Submit Report**:  
   - Include all applicable checks with their findings and evidence IDs.  
   - Use `submit_report` with `decision: approve` if all applicable checks pass; otherwise, use `request_changes`.  

#### **Citations**
- **Trajectory R18**:  
  - Check A: Step 3, reward 1.  
  - Check B: Step 1, reward 1.  
  - Check F: Step 2, reward 1.  

#### **Unresolved Cases**
- The rules for checks C, D, E remain untested. Their applicability may depend on other attribute combinations not observed in this trajectory.  
- A single example cannot establish an "always" or "never" rule. Further data is required to confirm or refute alternative conditions.
</trajectory_skill>
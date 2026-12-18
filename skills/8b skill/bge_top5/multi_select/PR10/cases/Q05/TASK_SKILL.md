<trajectory_skill id="R03">


### Provisional Skill: Supplier Application Review Rules  
**Based on Trajectory R03 (Step Rewards and Observations)**  

#### **Applicability Rules**  
1. **Check A (Entity Identity)**  
   - **Applies when**: `data_access == "personal"`  
   - **Evidence**: In R03, `data_access` is "personal" (attribute), and check A was inspected (reward 1). The finding indicated a mismatch, but applicability is tied to data access.  
   - **Unresolved**: No evidence rules out applicability for other data_access values (e.g., "anonymous").  

2. **Check B (Account Ownership)**  
   - **Applies when**: `supplier_tier == "premium"`  
   - **Evidence**: In R03, `supplier_tier` is "premium" (attribute), and check B was inspected (reward 1). The finding was "consistent," suggesting the rule is tied to tier.  
   - **Unresolved**: No evidence confirms or denies dependency on other attributes (e.g., `onsite_service`).  

3. **Check E (Data Processing Terms)**  
   - **Applies when**: `data_access == "personal"`  
   - **Evidence**: In R03, `data_access` is "personal" (attribute), and check E was inspected (reward 1). The finding was "consistent," confirming the rule.  

4. **Check F (Onsite Staff Credentials)**  
   - **Applies when**: `onsite_service == true`  
   - **Evidence**: In R03, `onsite_service` is true (attribute), and check F was inspected (reward 1). The finding was "consistent," confirming the rule.  

5. **Check C (Direct Settlement Documents)**  
   - **Untested Possibility**: May apply when `settlement_channel == "direct"` (observed in R03).  
   - **Evidence**: `settlement_channel` is "direct" (attribute), but check C was **not inspected** in this trajectory. No reward or label exists for this check.  

6. **Check D (Platform Payment Authorization)**  
   - **Ruled Out**: Does **not** apply when `settlement_channel == "direct"` (observed in R03).  
   - **Evidence**: Check D was **not inspected** in this trajectory, and the settlement channel is "direct," which contradicts the hypothetical rule for platform channels.  

#### **Procedure for Applying Rules**  
1. **Check Applicability**:  
   - For each check, evaluate the public attributes against the inferred rules (e.g., `data_access == "personal"` for checks A and E).  
   - If a rule matches, inspect the check. If the first inspection yields a reward (1), the check is applicable.  

2. **Submit Report**:  
   - Include all applicable checks with their findings and evidence IDs from the first successful inspection.  
   - Use `request_changes` if any finding is defective (e.g., check A's "subject_identity_mismatch").  
   - Complete all applicable checks even after defects (per policy).  

#### **Unresolved Cases**  
- **Check C and D**: No evidence confirms or denies their applicability rules.  
- **Check B**: Dependency on `onsite_service` remains untested.  

#### **Citations**  
- **Trajectory R03**:  
  - Check A: Step 2 (reward 1, finding "subject_identity_mismatch").  
  - Check B: Step 1 (reward 1, finding "consistent").  
  - Check E: Step 3 (reward 1, finding "consistent").  
  - Check F: Step 4 (reward 1, finding "consistent").  

This skill is provisional and must be validated against additional trajectories to confirm edge cases.
</trajectory_skill>

<trajectory_skill id="R05">


### Provisional Skill: Supplier Application Review Rules

#### **Applicability Rules Derived from Trajectory R05**
1. **Check A (Entity identity)**  
   - **Applicable when**: `supplier_tier == "premium"`  
   - **Observation**: Applied in R05 (reward 1). The applicant's name matched the credential, indicating alignment with premium-tier requirements.  
   - **Untested Possibility**: Could depend on `settlement_region` or `onsite_service`, but evidence here ties it to `supplier_tier`.

2. **Check B (Account ownership)**  
   - **Applicable when**: `settlement_region == "overseas"`  
   - **Observation**: Applied in R05 (reward 1). The finding "account_owner_mismatch" suggests a mismatch between applicant and account owner entity IDs.  
   - **Untested Possibility**: Might also depend on `settlement_channel` (platform), but the current evidence links it to `settlement_region`.

3. **Check F (Onsite staff credentials)**  
   - **Applicable when**: `onsite_service == true`  
   - **Observation**: Applied in R05 (reward 1). Staff credentials were validated as valid.  
   - **Untested Possibility**: Could depend on `data_access` (e.g., "anonymous" requires stricter checks), but the current evidence ties it to `onsite_service`.

#### **Excluded Checks and Unresolved Cases**
- **Checks C, D, E**: No observations in R05 to infer rules.  
  - **Untested Possibility**: Check C (Direct settlement documents) might depend on `settlement_channel == "direct"` or `settlement_region`.  
  - **Untested Possibility**: Check D (Platform payment authorization) might depend on `settlement_channel == "platform"` or `data_access`.  
  - **Untested Possibility**: Check E (Data processing terms) might depend on `data_access` (e.g., "personal" requires explicit terms).  

#### **Procedure for Applying Rules**
1. **Check Applicability**:  
   - For each check, evaluate against the five public attributes (`settlement_region`, `settlement_channel`, `data_access`, `onsite_service`, `supplier_tier`).  
   - Example: If `supplier_tier == "premium"`, apply Check A.  
2. **Inspect Checks**:  
   - Use `inspect(application_id, check_id)` for applicable checks.  
   - Collect findings and evidence IDs.  
3. **Submit Report**:  
   - Use `submit_report` with applicable checks, findings, and evidence IDs.  
   - Decide `approve` if all findings are valid; otherwise, `request_changes`.  

#### **Key Constraints**
- **No Single Attribute Dependency**: Each check depends on **at most two** attributes.  
- **No Overriding Rules**: A defect in one check (e.g., Check B) does not invalidate others (e.g., Check A).  
- **Unresolved Cases**: Rules for Checks C, D, E require further observations.  

#### **Citations**
- **Trajectory R05**:  
  - Step 1: Check F applied (`onsite_service == true`).  
  - Step 2: Check A applied (`supplier_tier == "premium"`).  
  - Step 3: Check B applied (`settlement_region == "overseas"`).  
  - Step 4: Report submitted with `request_changes` due to Check B's defect.  

This skill is provisional and must be validated against additional trajectories to confirm rules for Checks C, D, and E.
</trajectory_skill>

<trajectory_skill id="R07">


### Provisional Skill: Supplier Application Check Applicability Rules  

#### **Supported Rules**  
1. **Check A (Entity Identity)**  
   - **Applicability**: Required when `supplier_tier` is `premium`.  
   - **Evidence**: In trajectory R07, `supplier_tier` was `premium`, and Check A was inspected (reward 1).  
   - **Unresolved**: No data to confirm if `supplier_tier` being `standard` would rule it out.  

2. **Check C (Direct Settlement Documents)**  
   - **Applicability**: Required when `settlement_channel` is `direct`.  
   - **Evidence**: In trajectory R07, `settlement_channel` was `direct`, and Check C was inspected (reward 1).  
   - **Unresolved**: No data to confirm if `settlement_channel` being `platform` would rule it out.  

3. **Check E (Data Processing Terms)**  
   - **Applicability**: Required when `data_access` is `personal`.  
   - **Evidence**: In trajectory R07, `data_access` was `personal`, and Check E was inspected (reward 1).  
   - **Unresolved**: No data to confirm if `data_access` being `anonymous` or `none` would rule it out.  

4. **Check F (Onsite Staff Credentials)**  
   - **Applicability**: Required when `onsite_service` is `true`.  
   - **Evidence**: In trajectory R07, `onsite_service` was `true`, and Check F was inspected (reward 1).  
   - **Unresolved**: No data to confirm if `onsite_service` being `false` would rule it out.  

#### **Untested Possibilities**  
- **Check B (Account Ownership)**: Not inspected in R07. Applicability may depend on attributes not observed (e.g., `settlement_region` or `supplier_tier`).  
- **Check D (Platform Payment Authorization)**: Not inspected in R07. Applicability may depend on `settlement_channel` being `platform`, but this is untested.  

#### **Excluded Cases**  
- **Check B and D**: Not applicable in R07, but this does not confirm they are always inapplicable.  
- **Check A, C, E, F**: Applicable in R07, but no general rule is established (e.g., `supplier_tier` being `premium` may not universally trigger Check A).  

#### **Procedure for New Applications**  
1. Inspect **A, C, E, F** if their respective conditions (`supplier_tier` = `premium`, `settlement_channel` = `direct`, `data_access` = `personal`, `onsite_service` = `true`) are met.  
2. Inspect **B** if `settlement_region` is `overseas` (untested but plausible).  
3. Inspect **D** if `settlement_channel` is `platform` (untested but plausible).  
4. Submit a report with all applicable checks, findings, and evidence IDs. Use `approve` unless a defect is found.  

#### **Citations**  
- Trajectory R07 (steps 1–5): Check A, C, E, F were inspected with reward 1, confirming their applicability under observed attributes.  
- No counterexamples or alternative rules are resolved in this single-trajectory case.  

This skill is provisional and requires further testing to validate general rules.
</trajectory_skill>

<trajectory_skill id="R08">


### Provisional Skill for Supplier Application Review

#### **Applicability Rules for Checks**
1. **Check A (Entity identity)**  
   - **Applicable** if `applicant_name` matches the credential name.  
   - **Evidence**: Trajectory R08, Step 4 (reward 1).  
   - **Unresolved**: No counterexamples in this trajectory.  

2. **Check B (Account ownership)**  
   - **Applicable** if `applicant_entity_id` equals `account_owner_entity_id`.  
   - **Evidence**: Trajectory R08, Step 2 (reward 1).  
   - **Unresolved**: No counterexamples in this trajectory.  

3. **Check C (Direct settlement documents)**  
   - **Applicable** if `settlement_channel` is "direct".  
   - **Evidence**: Trajectory R08, Step 3 (reward 1).  
   - **Unresolved**: No counterexamples in this trajectory.  

4. **Check D (Platform payment authorization)**  
   - **Applicable** if `settlement_channel` is "platform".  
   - **Evidence**: Trajectory R08, Step 6 (reward 0).  
   - **Untested**: No observed cases where `settlement_channel` is "platform" in this trajectory.  

5. **Check E (Data processing terms)**  
   - **Applicable** if `data_access` is "anonymous" or "personal".  
   - **Evidence**: Trajectory R08, Step 5 (reward 0).  
   - **Unresolved**: No cases where `data_access` is "anonymous" or "personal" in this trajectory.  

6. **Check F (Onsite staff credentials)**  
   - **Applicable** if `onsite_service` is true.  
   - **Evidence**: Trajectory R08, Step 1 (reward 0).  
   - **Untested**: No observed cases where `onsite_service` is true in this trajectory.  

---

#### **Observations and Exclusions**
- **Check D** and **Check F** are **not applicable** in this case due to `settlement_channel` being "direct" and `onsite_service` being false, respectively.  
- **Check E** is **not applicable** because `data_access` is "none", which contradicts the inferred rule for applicability.  
- **Check A**, **B**, and **C** are **required** for this application, as their conditions are met.  

#### **Unresolved Cases**
- **Check D** and **Check F** require further testing with `settlement_channel` set to "platform" and `onsite_service` set to true, respectively.  
- **Check E** needs validation with `data_access` values other than "none".  

#### **Procedure for New Applications**
1. **Inspect applicable checks** based on the above rules.  
2. **Submit a report** with findings and evidence IDs for all applicable checks.  
3. **Decide "approve"** if all findings are consistent; otherwise, request changes.  

#### **Citations**
- **Check A**: Trajectory R08, Step 4 (reward 1).  
- **Check B**: Trajectory R08, Step 2 (reward 1).  
- **Check C**: Trajectory R08, Step 3 (reward 1).  
- **Check D**: Trajectory R08, Step 6 (reward 0).  
- **Check E**: Trajectory R08, Step 5 (reward 0).  
- **Check F**: Trajectory R08, Step 1 (reward 0).  

This skill is provisional and must be validated against additional trajectories to confirm edge cases.
</trajectory_skill>

<trajectory_skill id="R20">


### Provisional Skill: Supplier Application Review Rules

#### **Applicability Rules Inferred from Trajectory R20**
1. **Check A (Entity Identity)**  
   - **Applicability Condition**: `supplier_tier == "premium"`  
   - **Observation**: Applied in trajectory R20 (step 2) where `supplier_tier` was "premium".  
   - **Unresolved**: Could depend on other attributes (e.g., `data_access`), but this example only confirms `supplier_tier` as a possible condition.  

2. **Check B (Account Ownership)**  
   - **Applicability Condition**: `settlement_region == "overseas"`  
   - **Observation**: Applied in trajectory R20 (step 3) where `settlement_region` was "overseas".  
   - **Unresolved**: Could also depend on `settlement_channel` or `supplier_tier`, but this example only confirms `settlement_region`.  

3. **Check F (Onsite Staff Credentials)**  
   - **Applicability Condition**: `onsite_service == true`  
   - **Observation**: Applied in trajectory R20 (step 1) where `onsite_service` was true.  
   - **Unresolved**: Could also depend on `supplier_tier` or `settlement_channel`, but this example only confirms `onsite_service`.  

#### **Untested Possibilities**
- **Check C (Direct Settlement Documents)**:  
  - **Possible Condition**: Could depend on `settlement_channel == "direct"` or `settlement_region`.  
  - **Evidence**: Not tested in trajectory R20.  

- **Check D (Platform Payment Authorization)**:  
  - **Possible Condition**: Could depend on `settlement_channel == "platform"` or `settlement_region`.  
  - **Evidence**: Not tested in trajectory R20.  

- **Check E (Data Processing Terms)**:  
  - **Possible Condition**: Could depend on `data_access == "personal"` or `supplier_tier`.  
  - **Evidence**: Not tested in trajectory R20.  

#### **Excluded Rules**
- **Check A**: Not required if `supplier_tier == "standard"` (untested but plausible).  
- **Check B**: Not required if `settlement_region == "domestic"` (untested but plausible).  
- **Check F**: Not required if `onsite_service == false` (untested but plausible).  

#### **Procedure for New Applications**
1. **Inspect Checks Based on Attributes**:  
   - For `supplier_tier == "premium"`, inspect **Check A**.  
   - For `settlement_region == "overseas"`, inspect **Check B**.  
   - For `onsite_service == true`, inspect **Check F**.  
2. **Submit Report**:  
   - Include all applicable checks with findings and evidence IDs from inspections.  
   - Use `approve` if all findings are consistent; otherwise, use `request_changes`.  

#### **Citations**
- **Trajectory R20**:  
  - Step 1: Check F applied (`onsite_service == true`).  
  - Step 2: Check A applied (`supplier_tier == "premium"`).  
  - Step 3: Check B applied (`settlement_region == "overseas"`).  

#### **Unresolved Cases**
- Rules for **Checks C, D, E** remain undetermined due to lack of historical data.  
- Single example cannot confirm or deny broader rules (e.g., `data_access` affecting Check A).  

This skill is provisional and requires further testing to validate conditions for all checks.
</trajectory_skill>
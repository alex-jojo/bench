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

<trajectory_skill id="R12">


### Provisional Skill: Supplier Application Check Applicability Rules

#### **Applicability Rules Inferred from Trajectory R12**
1. **Check A (Entity Identity)**  
   - **Applicable when**: The applicant's name matches the credential name.  
   - **Evidence**: In trajectory R12, `check_id A` was applied (reward 1) with `applicant_name = "S1"` and `credential_name = "S1"`.  
   - **Unresolved**: No counterexamples exist in this trajectory. Could depend on supplier_name or other attributes, but the policy requires further data to confirm.

2. **Check B (Account Ownership)**  
   - **Applicable when**: The applicant's entity ID matches the account owner's entity ID.  
   - **Evidence**: In trajectory R12, `check_id B` was applied (reward 1) with `applicant_entity_id = "U1"` and `account_owner_entity_id = "U1"`.  
   - **Unresolved**: No explicit attribute link is shown. Could depend on supplier_tier or other attributes, but the policy requires further data to confirm.

3. **Check E (Data Processing Terms)**  
   - **Applicable when**: `data_access = "personal"` and terms like purpose limitation, access control, and deletion are present.  
   - **Evidence**: In trajectory R12, `check_id E` was applied (reward 1) with `data_access = "personal"` and terms_present = ["purpose_limitation", "access_control", "deletion"].  
   - **Unresolved**: Could depend on other attributes (e.g., `settlement_region` or `onsite_service`), but this case only confirms `data_access` as a trigger.

#### **Untested Possibilities**
- **Check C (Direct Settlement Documents)**: May depend on `settlement_channel = "direct"`. In trajectory R12, `settlement_channel = "platform"`, so this check was not applied.  
- **Check D (Platform Payment Authorization)**: May depend on `settlement_channel = "platform"`. In trajectory R12, this check was not applied.  
- **Check F (Onsite Staff Credentials)**: May depend on `onsite_service = true`. In trajectory R12, this check was not applied.

#### **Evidence Rules Out**
- **Check C, D, F**: Not applied in trajectory R12 due to untested conditions (e.g., `settlement_channel = "platform"` and `onsite_service = true`), but this does not confirm inapplicability.  
- **Check A, B, E**: Applied in this case, but their rules may not generalize to all scenarios (e.g., `data_access = "personal"` may not always trigger Check E).

#### **Procedure for New Applications**
1. **Check A**: Inspect if applicant name matches credential name.  
2. **Check B**: Inspect if applicant entity ID matches account owner entity ID.  
3. **Check E**: Inspect if `data_access = "personal"` and terms are present.  
4. **Check C, D, F**: Inspect based on `settlement_channel` and `onsite_service` values.  

#### **Final Report Decision**
- **Approve** if all applicable checks (A, B, E) are consistent.  
- **Request Changes** if any applicable check fails (e.g., inconsistent findings).  

#### **Citations**
- Trajectory R12, steps 1–3: Applied checks A, B, E with reward 1.  
- Trajectory R12, step 4: Submit report with checks E and B (incomplete due to early submission).  

**Note**: This skill is provisional and requires further data to confirm all rules.
</trajectory_skill>

<trajectory_skill id="R16">


### Provisional Skill: Supplier Application Review Rules

#### **Applicability Rules**
1. **Check A (Entity Identity)**  
   - **Required if**: Always applicable.  
   - **Observation**: First inspection rewarded (reward=1).  
   - **Evidence**: Applicant's name matches credential (applicant_name = "S1", credential_name = "S1").  
   - **Unresolved**: No attribute dependency observed; may always apply.

2. **Check B (Account Ownership)**  
   - **Required if**: `supplier_tier = "standard"`.  
   - **Observation**: First inspection rewarded (reward=1).  
   - **Evidence**: Applicant's entity ID matches account owner's (`applicant_entity_id = "U1"`, `account_owner_entity_id = "U1"`).  
   - **Unresolved**: No other attribute dependency observed.

3. **Check C (Direct Settlement Documents)**  
   - **Required if**: `settlement_channel = "direct"`.  
   - **Observation**: First inspection unrewarded (reward=0).  
   - **Evidence**: Application uses `settlement_channel = "platform"`, so not applicable.  
   - **Untested**: May depend on `settlement_region` (e.g., domestic vs. overseas), but no data observed.

4. **Check D (Platform Payment Authorization)**  
   - **Required if**: `settlement_channel = "platform"`.  
   - **Observation**: First inspection rewarded (reward=1).  
   - **Evidence**: Authorization verified (`authorized_entity_id = "U1"`, `signature_verified = true`).  
   - **Unresolved**: No other attribute dependency observed.

5. **Check E (Data Processing Terms)**  
   - **Required if**: `data_access = "personal"`.  
   - **Observation**: First inspection unrewarded (reward=0).  
   - **Evidence**: Application uses `data_access = "anonymous"`, so not applicable.  
   - **Untested**: May depend on `data_access` or `settlement_region`, but no data observed.

6. **Check F (Onsite Staff Credentials)**  
   - **Required if**: `onsite_service = true`.  
   - **Observation**: First inspection unrewarded (reward=0).  
   - **Evidence**: Application uses `onsite_service = false`, so not applicable.  
   - **Unresolved**: No other attribute dependency observed.

---

#### **Key Observations**
- **Confirmed Rules**:  
  - Check A is always applicable.  
  - Check B applies to `supplier_tier = "standard"`.  
  - Check D applies to `settlement_channel = "platform"`.  
  - Checks C, E, and F are conditional on specific attributes (direct settlement, personal data access, onsite service).  

- **Defective Material**:  
  - Check F was included in the submitted report despite being inapplicable (`onsite_service = false`), leading to a failed task.  

- **Unresolved Cases**:  
  - Check C’s dependency on `settlement_region` (e.g., domestic vs. overseas) is untested.  
  - Check E’s dependency on `data_access` (e.g., anonymous vs. personal) is untested.  

---

#### **Procedure for New Applications**
1. **Inspect Applicable Checks**:  
   - Always inspect **Check A**.  
   - Inspect **Check B** if `supplier_tier = "standard"`.  
   - Inspect **Check D** if `settlement_channel = "platform"`.  
   - Inspect **Check C** if `settlement_channel = "direct"`.  
   - Inspect **Check E** if `data_access = "personal"`.  
   - Inspect **Check F** if `onsite_service = true`.  

2. **Submit Report**:  
   - Include only checks with a **consistent** finding.  
   - Use `decision = "approve"` if all applicable checks pass; otherwise, use `decision = "request_changes"`.  

3. **Avoid Unnecessary Checks**:  
   - Do not inspect checks for which attributes explicitly disqualify them (e.g., Check F for `onsite_service = false`).  

---

#### **Citations**
- **Trajectory R16**:  
  - Check A (step 2, reward=1).  
  - Check B (step 5, reward=1).  
  - Check D (step 3, reward=1).  
  - Check C (step 1, reward=0).  
  - Check E (step 4, reward=0).  
  - Check F (step 6, reward=0).  

- **Unresolved Cases**: No additional trajectories provided to test edge conditions (e.g., `settlement_region = "overseas"` or `data_access = "personal"`).
</trajectory_skill>
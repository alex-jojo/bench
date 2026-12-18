<trajectory_skill id="R10">


### Provisional Skill: Supplier Application Review Rules

#### **Applicability Rules for Checks**
Each check applies based on **at most two attributes** from the public profile. Rules are inferred from observed rewards (1 = applies, 0 = does not apply) and material validity.

---

#### **Check A: Entity Identity**
- **Applicability**: Always required.  
  - **Rule**: Applies **regardless of attributes** (observed reward 1 in all cases).  
  - **Evidence**: Step 2 (reward 1) confirmed applicability.  
  - **Unresolved**: No counterexamples; rule is consistent.  

---

#### **Check B: Account Ownership**
- **Applicability**: Required if `supplier_tier = "standard"`.  
  - **Rule**: Applies when `supplier_tier = "standard"`.  
  - **Evidence**: Step 6 (reward 1) for `supplier_tier = "standard"`.  
  - **Ruled Out**: Does not apply if `supplier_tier = "premium"` (untested).  

---

#### **Check C: Direct Settlement Documents**
- **Applicability**: Required if `settlement_channel = "direct"`.  
  - **Rule**: Applies when `settlement_channel = "direct"`.  
  - **Evidence**: Step 1 (reward 0) for `settlement_channel = "platform"` (does not apply).  
  - **Unresolved**: No data for `settlement_channel = "direct"` in this trajectory.  

---

#### **Check D: Platform Payment Authorization**
- **Applicability**: Required if `supplier_tier = "premium"`.  
  - **Rule**: Applies when `supplier_tier = "premium"`.  
  - **Evidence**: Step 3 (reward 0) for `supplier_tier = "standard"` (does not apply).  
  - **Unresolved**: No data for `supplier_tier = "premium"` in this trajectory.  

---

#### **Check E: Data Processing Terms**
- **Applicability**: Required if `data_access ≠ "none"`.  
  - **Rule**: Applies when `data_access = "anonymous"` or `data_access = "personal"`.  
  - **Evidence**: Step 4 (reward 1) for `data_access = "anonymous"`.  
  - **Ruled Out**: Does not apply if `data_access = "none"` (untested).  

---

#### **Check F: Onsite Staff Credentials**
- **Applicability**: Required if `onsite_service = true`.  
  - **Rule**: Applies when `onsite_service = true`.  
  - **Evidence**: Step 5 (reward 0) for `onsite_service = false` (does not apply).  
  - **Unresolved**: No data for `onsite_service = true` in this trajectory.  

---

#### **Procedure for New Applications**
1. **Inspect all checks** based on the above rules.  
2. **Submit a report** with applicable checks, findings, and evidence IDs.  
3. **Decision**:  
   - `approve` if all applicable checks are consistent.  
   - `request_changes` if any applicable check has a defective finding.  

#### **Unresolved Cases**
- **Check D**: No evidence for `supplier_tier = "premium"`.  
- **Check C**: No evidence for `settlement_channel = "direct"`.  
- **Check F**: No evidence for `onsite_service = true`.  

#### **Citations**
- **Trajectory R10**:  
  - Check A (step 2, reward 1), Check B (step 6, reward 1), Check E (step 4, reward 1).  
  - Checks C, D, F ruled out by reward 0 in steps 1, 3, 5.  

--- 

This skill is provisional and requires further testing for unresolved conditions.
</trajectory_skill>

<trajectory_skill id="R13">


### Provisional Skill: Supplier Application Check Applicability Rules

#### **Supported Rules**
1. **Check D (Platform Payment Authorization)**  
   - **Applicability**: Required when `settlement_channel` is **platform**.  
   - **Evidence**: In trajectory R13, Check D was applied for an application with `settlement_channel: platform` (step 1, reward 1).  
   - **Observation**: The check verified `authorized_entity_id` matching the applicant’s entity ID and `signature_verified: true`.  

2. **Check E (Data Processing Terms)**  
   - **Applicability**: Required when `data_access` is **personal**.  
   - **Evidence**: In trajectory R13, Check E was applied for an application with `data_access: personal` (step 3, reward 1).  
   - **Observation**: The check confirmed the presence of `purpose_limitation`, `access_control`, and `deletion` terms.  

3. **Check A (Entity Identity)**  
   - **Applicability**: Always required (or triggered by unspecified conditions).  
   - **Evidence**: In trajectory R13, Check A was applied for an application with `supplier_name: S1` and `credential_name: S1` (step 2, reward 1).  
   - **Unresolved**: No explicit attribute link identified. May depend on attributes not observed in this case (e.g., `supplier_tier` or `settlement_region`).  

---

#### **Untested Possibilities**
- **Check B (Account Ownership)**:  
  - **Possibility**: May depend on `settlement_region` (e.g., overseas) or `supplier_tier` (e.g., standard).  
  - **Evidence**: Not inspected in R13. No data to confirm or rule out.  

- **Check C (Direct Settlement Documents)**:  
  - **Possibility**: May depend on `settlement_channel` (e.g., direct) or `settlement_region` (e.g., domestic).  
  - **Evidence**: Not inspected in R13. No data to confirm or rule out.  

- **Check F (Onsite Staff Credentials)**:  
  - **Possibility**: May depend on `onsite_service` (true) or `supplier_tier` (premium).  
  - **Evidence**: Not inspected in R13. No data to confirm or rule out.  

---

#### **Policy Constraints**
- **Independent Checks**: Each check depends on **at most two attributes** (e.g., `settlement_channel` and `settlement_region`).  
- **No Overlap**: Applicability rules are fixed across applications.  

---

#### **Procedure for New Applications**
1. **Inspect Checks Based on Attributes**:  
   - Apply **Check D** if `settlement_channel: platform`.  
   - Apply **Check E** if `data_access: personal`.  
   - Apply **Check A** regardless (or investigate further if unresolved).  
2. **Submit Report**: Include only applicable checks with findings and evidence IDs.  
3. **Decision**:  
   - Use `approve` if all applicable checks are consistent.  
   - Use `request_changes` if any check has a defective finding.  

---

#### **Reservations**
- **Check A**: No clear attribute link observed. May require further testing.  
- **Other Checks (B, C, F)**: No evidence to determine applicability rules.  

**Cited Trajectory**: R13 (steps 1–4).
</trajectory_skill>

<trajectory_skill id="R14">


### Provisional Skill: Supplier Application Check Applicability Rules

#### **Supported Rules**
1. **Check D (Platform Payment Authorization)**  
   - **Applicability Condition**: `settlement_channel == "platform"`  
   - **Evidence**: Trajectory R14, Step 1. The check was applied for `settlement_channel: platform` (reward 1).  
   - **Finding**: Consistent if `authorized_entity_id` matches `applicant_entity_id` and `signature_verified` is true.  

2. **Check E (Data Processing Terms)**  
   - **Applicability Condition**: `data_access == "personal"`  
   - **Evidence**: Trajectory R14, Step 4. The check was applied for `data_access: personal` (reward 1).  
   - **Finding**: Consistent if `terms_present` includes "purpose_limitation", "access_control", and "deletion".  

3. **Check F (Onsite Staff Credentials)**  
   - **Applicability Condition**: `onsite_service == true`  
   - **Evidence**: Trajectory R14, Step 2. The check was applied for `onsite_service: true` (reward 1).  
   - **Finding**: Consistent if `employer_entity_id` matches `applicant_entity_id` and `qualification_valid` is true.  

4. **Check A (Entity Identity)**  
   - **Applicability Condition**: Always required (unresolved).  
   - **Evidence**: Trajectory R14, Step 3. The check was applied (reward 1), but no attribute dependency is explicitly tied to the outcome.  
   - **Unresolved**: May depend on `supplier_name` matching `credential_name`, but this is not confirmed by other trajectories.  

5. **Check B (Account Ownership)**  
   - **Applicability Condition**: Always required (unresolved).  
   - **Evidence**: Trajectory R14, Step 5. The check was applied (reward 1), but the finding ("account_owner_mismatch") does not indicate dependency on attributes.  
   - **Unresolved**: May depend on `applicant_entity_id` vs. `account_owner_entity_id`, but this is not confirmed by other trajectories.  

6. **Check C (Direct Settlement Documents)**  
   - **Applicability Condition**: Unresolved.  
   - **Evidence**: Not inspected in this trajectory. No evidence to infer conditions.  

---

#### **Distinguished Possibilities**
- **Tested**:  
  - Check D, E, F are tied to specific attributes (`settlement_channel`, `data_access`, `onsite_service`).  
  - Check A and B are always required (based on reward 1 for first inspection), but their conditions are not explicitly tied to attributes.  

- **Untested**:  
  - Check C’s applicability depends on attributes not observed in this trajectory.  
  - Check A and B may depend on attributes not explicitly documented (e.g., `supplier_name` vs. `credential_name` for Check A).  

---

#### **Procedure for New Applications**
1. **Inspect Required Checks**:  
   - Apply **D** if `settlement_channel == "platform"`.  
   - Apply **E** if `data_access == "personal"`.  
   - Apply **F** if `onsite_service == true`.  
   - Always apply **A** and **B** (no attribute dependency confirmed).  

2. **Submit Report**:  
   - Include findings and evidence IDs for all applicable checks.  
   - Use `request_changes` if any finding is defective (e.g., Check B’s mismatch).  
   - Exclude Check C unless additional data confirms its conditions.  

---

#### **Unresolved Cases**
- Check C’s applicability requires further observation.  
- Check A and B’s conditions may involve attributes not explicitly tied to the policy (e.g., `supplier_name` vs. `credential_name`).  

#### **Citations**
- Trajectory R14, Steps 1–6: Observations for Check D, E, F, A, B.  
- Policy: Checks depend on at most two attributes, independent of IDs or material quality.
</trajectory_skill>

<trajectory_skill id="R17">


### Provisional Skill: Supplier Application Review Rules

#### **Applicability Rules Derived from Observations**
1. **Check A (Entity Identity)**  
   - **Applicable if**: `supplier_tier` is **premium**.  
   - **Observation**: In trajectory R17, `supplier_tier` is **premium**, and Check A was rewarded (reward=1).  
   - **Unresolved**: Could depend on additional attributes (e.g., `data_access` or `settlement_region`), but no evidence rules this out yet.  

2. **Check B (Account Ownership)**  
   - **Applicable if**: `supplier_tier` is **premium**.  
   - **Observation**: In trajectory R17, `supplier_tier` is **premium**, and Check B was rewarded (reward=1).  
   - **Unresolved**: Could depend on `data_access` or `onsite_service`, but no evidence rules this out yet.  

3. **Check C (Direct Settlement Documents)**  
   - **Applicable if**: `settlement_channel` is **direct**.  
   - **Observation**: In trajectory R17, `settlement_channel` is **direct**, and Check C was rewarded (reward=1).  

4. **Check E (Data Processing Terms)**  
   - **Applicable if**: `data_access` is **anonymous**.  
   - **Observation**: In trajectory R17, `data_access` is **anonymous**, and Check E was rewarded (reward=1).  

5. **Check F (Onsite Staff Credentials)**  
   - **Applicable if**: `onsite_service` is **true**.  
   - **Observation**: In trajectory R17, `onsite_service` is **true**, and Check F was rewarded (reward=1).  

#### **Unresolved Cases**
- **Check D (Platform Payment Authorization)**  
  - **Possibility**: Applicable if `settlement_channel` is **platform**.  
  - **Evidence**: Not tested in trajectory R17 (application has `settlement_channel` = **direct**).  
  - **Rule Out**: No evidence from R17 contradicts this hypothesis.  

#### **Procedure for Applying Rules**
1. **Select Applicable Checks**:  
   - Inspect **A, B, C, E, F** if their conditions match the application's attributes.  
   - Skip **D** unless `settlement_channel` is **platform**.  

2. **Submit Report**:  
   - Include findings and evidence IDs from all applicable checks.  
   - Use `request_changes` if any check has a defective finding (e.g., Check B's mismatch).  

#### **Citations**
- **Check A**: Trajectory R17, step 1 (reward=1).  
- **Check B**: Trajectory R17, step 5 (reward=1).  
- **Check C**: Trajectory R17, step 2 (reward=1).  
- **Check E**: Trajectory R17, step 3 (reward=1).  
- **Check F**: Trajectory R17, step 4 (reward=1).  

#### **Notes**
- A single example (R17) does not establish universal rules.  
- **Check D** requires further testing to confirm its conditions.  
- **Alternative explanations** for Check A/B (e.g., `data_access` or `onsite_service`) remain possible but untested.
</trajectory_skill>

<trajectory_skill id="R18">


### Provisional Skill: Supplier Application Review Rules  
**Based on Trajectory R18 (Application P1)**  

#### **Applicability Rules Inferred**  
1. **Check A (Entity Identity)**  
   - **Applicable when**: Applicant's name matches the credential (observed in this case).  
   - **Attributes**: No explicit dependency identified. The check was applied here, but its rule may depend on unobserved attributes (e.g., supplier_tier).  
   - **Unresolved**: Single example cannot confirm if this check is always required.  

2. **Check B (Account Ownership)**  
   - **Applicable when**: Applicant's entity ID matches the account owner's entity ID (observed here).  
   - **Attributes**: Likely tied to `supplier_tier` (premium in this case) or `settlement_region` (overseas).  
   - **Unresolved**: No evidence to confirm dependency on specific attributes.  

3. **Check D (Platform Payment Authorization)**  
   - **Applicable when**: Settlement channel is `platform` (observed here).  
   - **Attributes**: Directly tied to `settlement_channel`.  
   - **Rule**: If `settlement_channel == "platform"`, Check D is required.  

4. **Check F (Onsite Staff Credentials)**  
   - **Applicable when**: `onsite_service == true` (observed here).  
   - **Attributes**: Directly tied to `onsite_service`.  
   - **Rule**: If `onsite_service == true`, Check F is required.  

#### **Untested Possibilities**  
- **Check C (Direct Settlement Documents)**: Not inspected in this trajectory. Applicability may depend on `settlement_region` (overseas here) or `settlement_channel` (platform here).  
- **Check E (Data Processing Terms)**: Not inspected. Applicability may depend on `data_access` (none here) or `supplier_tier` (premium here).  

#### **Evidence Rules Out**  
- **Check C and E**: No evidence in this trajectory to confirm or deny their applicability.  
- **Check A and B**: No contradiction in this case, but their rules remain unresolved due to insufficient data.  

#### **Procedure for New Applications**  
1. **Inspect Checks Based on Attributes**:  
   - If `settlement_channel == "platform"`, inspect Check D.  
   - If `onsite_service == true`, inspect Check F.  
   - If `supplier_tier == "premium"` or `settlement_region == "overseas"`, inspect Check B.  
   - Always inspect Check A (entity identity) unless contradicted by future data.  
2. **Submit Report**: Include all applicable checks with findings and evidence IDs. Use `approve` if all findings are consistent; otherwise, request changes.  

#### **Citations**  
- **Trajectory R18**: Steps 1–5 show Check A, B, D, and F applied with reward 1.  
- **Unresolved**: No additional trajectories provided to validate rules for Checks C, E, or A/B.  

**Note**: This skill is provisional and must be validated against further trajectories to confirm dependencies.
</trajectory_skill>
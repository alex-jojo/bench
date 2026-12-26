<trajectory_skill id="R01">


### Provisional Skill: Supplier Application Review Rules

#### **Applicability Rules for Checks**
1. **Check A (Entity Identity)**  
   - **Applicability**: Always required.  
   - **Observation**: Applied in the trajectory (reward 1), with a consistent finding. No attributes directly linked to its applicability, suggesting it is universally required.  
   - **Unresolved**: No counterexamples in the data, but the policy allows for "always" rules.  

2. **Check B (Account Ownership)**  
   - **Applicability**: Required if `supplier_tier` is **premium**.  
   - **Observation**: Applied in the trajectory (reward 1) for a premium-tier application.  
   - **Untested Possibility**: May also apply to other tiers, but evidence is limited.  

3. **Check C (Direct Settlement Documents)**  
   - **Applicability**: Required if `settlement_channel` is **direct**.  
   - **Observation**: Applied in the trajectory (reward 1) for a direct-channel application.  
   - **Untested Possibility**: May also apply to platform channels, but evidence is absent.  

4. **Check E (Data Processing Terms)**  
   - **Applicability**: Required if `data_access` is **personal**.  
   - **Observation**: Applied in the trajectory (reward 1) for personal data access.  
   - **Untested Possibility**: May also apply to anonymous data, but evidence is absent.  

5. **Check D (Platform Payment Authorization)** and **Check F (Onsite Staff Credentials)**  
   - **Applicability**: Unresolved.  
   - **Observation**: Not inspected in the trajectory.  
   - **Untested Possibility**: May depend on `settlement_channel` (platform) or `onsite_service` (true/false), but no data to confirm.  

---

#### **Procedure for Applying Rules**
1. **Identify Attributes**: Extract `settlement_region`, `settlement_channel`, `data_access`, `onsite_service`, and `supplier_tier` from the application.  
2. **Select Applicable Checks**:  
   - **Always Required**: Check A.  
   - **Conditional on Attributes**:  
     - Check B if `supplier_tier == "premium"`.  
     - Check C if `settlement_channel == "direct"`.  
     - Check E if `data_access == "personal"`.  
3. **Inspect Checks**: Use `inspect()` for each applicable check. Collect findings and evidence IDs.  
4. **Submit Report**:  
   - If all findings are consistent, decide **approve**.  
   - If any finding is defective, decide **request_changes**.  
   - Include only applicable checks and their evidence IDs.  

---

#### **Key Considerations**
- **Unresolved Cases**:  
  - Checks D and F require further data to determine their rules.  
  - Check A’s universal applicability is inferred from a single example but may not hold in all cases.  
- **Material Validity**: Defective findings (e.g., inconsistent evidence) do not affect applicability but may trigger a **request_changes** decision.  
- **Budget Constraints**: Ensure 12 tool calls are used efficiently, prioritizing checks with confirmed rules.  

#### **Citations**
- **Trajectory R01**:  
  - Step 1: Check E applied (`data_access == "personal"`).  
  - Step 2: Check B applied (`supplier_tier == "premium"`).  
  - Step 3: Check A applied (no attribute dependency).  
  - Step 4: Check C applied (`settlement_channel == "direct"`).  

This skill is provisional and should be validated with additional trajectories to resolve unresolved conditions.
</trajectory_skill>

<trajectory_skill id="R02">


### Provisional Skill: Supplier Application Check Applicability Rules  

#### **Check Applicability Rules**  
1. **Check C (Direct settlement documents)**  
   - **Applicability**: Required if `settlement_channel == "direct"`.  
   - **Evidence**: In trajectory R02, `settlement_channel` was "direct", and the check was rewarded (reward=1).  
   - **Untested Possibility**: Could depend on other attributes (e.g., `settlement_region`), but current data supports this rule.  

2. **Check D (Platform payment authorization)**  
   - **Applicability**: Required if `settlement_channel == "platform"`.  
   - **Evidence**: In trajectory R02, `settlement_channel` was "direct", and the check was not rewarded (reward=0).  
   - **Ruled Out**: When `settlement_channel` is "direct", this check is not applicable.  

3. **Check E (Data processing terms)**  
   - **Applicability**: Required if `data_access != "none"`.  
   - **Evidence**: In trajectory R02, `data_access` was "none", and the check was not rewarded (reward=0).  
   - **Untested Possibility**: Could depend on `supplier_tier` or other attributes, but current data supports this rule.  

4. **Check F (Onsite staff credentials)**  
   - **Applicability**: Required if `onsite_service == true`.  
   - **Evidence**: In trajectory R02, `onsite_service` was `false`, and the check was not rewarded (reward=0).  
   - **Ruled Out**: When `onsite_service` is `false`, this check is not applicable.  

5. **Check A (Entity identity)**  
   - **Applicability**: Always required.  
   - **Evidence**: In trajectory R02, the check was rewarded (reward=1) regardless of attributes.  
   - **Untested Possibility**: Could depend on `supplier_tier` or other attributes, but current data suggests it is always applicable.  

6. **Check B (Account ownership)**  
   - **Applicability**: Always required.  
   - **Evidence**: In trajectory R02, the check was rewarded (reward=1) regardless of attributes.  
   - **Untested Possibility**: Could depend on `data_access` or other attributes, but current data suggests it is always applicable.  

---

#### **Observations and Unresolved Cases**  
- **Ruled Out**:  
  - Check D and E are not applicable when `settlement_channel` is "direct" and `data_access` is "none", respectively.  
  - Check F is not applicable when `onsite_service` is `false`.  

- **Untested Possibilities**:  
  - Check A and B may depend on attributes not observed in this case (e.g., `supplier_tier`).  
  - Check E could depend on `supplier_tier` or other attributes not tested here.  

- **Key Constraints**:  
  - Each check depends on **at most two attributes**, as per the policy.  
  - A single example cannot confirm "always" or "never" rules (e.g., Check A/B may have exceptions).  

---

#### **Procedure for New Applications**  
1. **Determine Applicability**:  
   - Use the above rules to select applicable checks based on the application's attributes.  
   - Example: If `settlement_channel == "platform"`, inspect Check D.  

2. **Inspect Checks**:  
   - Perform inspections in any order, using `inspect(application_id, check_id)`.  
   - Collect findings and evidence IDs for all applicable checks.  

3. **Submit Report**:  
   - Use `submit_report` with findings, evidence IDs, and a decision (`approve` or `request_changes`).  
   - Include **only applicable checks** (e.g., exclude Check D if `settlement_channel` is "direct").  

4. **Decision Logic**:  
   - If any applicable check has a defective finding, use `request_changes`.  
   - Otherwise, use `approve`.  

---

#### **Citations**  
- **Trajectory R02**:  
  - Check C (step 2, reward=1), Check D (step 3, reward=0), Check E (step 6, reward=0), Check F (step 1, reward=0).  
  - Attributes: `settlement_channel="direct"`, `data_access="none"`, `onsite_service=false`.  

This skill is provisional and requires further validation with additional trajectories to confirm edge cases (e.g., `supplier_tier` interactions).
</trajectory_skill>

<trajectory_skill id="R03">


### Provisional Skill: Supplier Application Review Rules

#### **Applicability Rules for Checks**
1. **Check A (Entity Identity)**  
   - **Applicable if**: `supplier_tier == "premium"`  
   - **Observation**: In the trajectory (R03), check A was applied (reward 1) when `supplier_tier` was "premium".  
   - **Unresolved**: No counterexamples in this data.  

2. **Check B (Account Ownership)**  
   - **Applicable if**: `supplier_tier == "premium"`  
   - **Observation**: Check B was applied (reward 1) with the same `supplier_tier` as Check A.  
   - **Unresolved**: No counterexamples in this data.  

3. **Check C (Direct Settlement Documents)**  
   - **Applicable if**: `settlement_channel == "direct"`  
   - **Observation**: Check C was applied (reward 1) when `settlement_channel` was "direct". The material was invalid (`valid_on_application_date == false`), but applicability was confirmed.  
   - **Unresolved**: No counterexamples in this data.  

4. **Check D (Platform Payment Authorization)**  
   - **Applicable if**: `settlement_channel == "platform"`  
   - **Observation**: Check D was inspected (reward 0) when `settlement_channel` was "direct", indicating inapplicability.  
   - **Unresolved**: No counterexamples in this data.  

5. **Check E (Data Processing Terms)**  
   - **Applicable always**  
   - **Observation**: Check E was applied (reward 1) regardless of `data_access` (which was "personal").  
   - **Unresolved**: No counterexamples in this data.  

6. **Check F (Onsite Staff Credentials)**  
   - **Applicable if**: `onsite_service == true`  
   - **Observation**: Check F was inspected (reward 0) when `onsite_service == false`, confirming inapplicability.  
   - **Unresolved**: No counterexamples in this data.  

---

#### **Procedure for Applying Rules**
1. **Determine Attributes**: Extract `supplier_tier`, `settlement_channel`, `onsite_service`, and `data_access` from the application.  
2. **Select Applicable Checks**:  
   - Apply Check A and B if `supplier_tier == "premium"`.  
   - Apply Check C if `settlement_channel == "direct"`.  
   - Apply Check D if `settlement_channel == "platform"`.  
   - Apply Check E always.  
   - Apply Check F if `onsite_service == true`.  
3. **Inspect Material**: Use `inspect` for each applicable check, recording findings and evidence IDs.  
4. **Submit Report**:  
   - Include all applicable checks with findings and evidence IDs.  
   - Use `request_changes` if any finding is defective (e.g., Check C’s invalid material).  
   - Final decision: `approve` if no defects, `request_changes` otherwise.  

---

#### **Key Observations**
- **Confirmed Rules**:  
  - Checks C, D, and F depend on `settlement_channel` and `onsite_service`.  
  - Checks A and B depend on `supplier_tier`.  
  - Check E is always applicable.  
- **Unresolved Cases**:  
  - No data to confirm if checks A/B depend on other attributes (e.g., `data_access` or `settlement_region`).  
  - No examples of checks applying when `supplier_tier == "standard"`.  
- **Material Validity**: A defective material (e.g., Check C) does not affect applicability but may trigger `request_changes`.  

#### **Citations**
- Trajectory R03: Steps 1–7.  
- Observations: Rewards and findings for checks A, B, C, D, E, and F.  

This skill is provisional and requires further validation with additional trajectories.
</trajectory_skill>

<trajectory_skill id="R04">


### Provisional Skill: Supplier Application Review Rules

#### **Applicability Rules for Checks**
1. **Check A (Entity Identity)**  
   - **Applies if**: `supplier_tier == "premium"`  
   - **Evidence**: Trajectory R04, Step 3. The premium tier triggered check A, which verified name consistency (applicant_name = credential_name).  
   - **Untested Possibility**: Could depend on `data_access` (e.g., required for personal data access).  
   - **Rule Status**: Confirmed for premium tier; unresolved for other tiers.

2. **Check B (Account Ownership)**  
   - **Applies if**: `settlement_region == "domestic"`  
   - **Evidence**: Trajectory R04, Step 1. Domestic settlement_region triggered check B, which confirmed entity ID consistency (applicant_entity_id = account_owner_entity_id).  
   - **Untested Possibility**: Could depend on `settlement_channel` (e.g., platform-specific requirements).  
   - **Rule Status**: Confirmed for domestic region; unresolved for overseas.

3. **Check D (Platform Payment Authorization)**  
   - **Applies if**: `settlement_channel == "platform"`  
   - **Evidence**: Trajectory R04, Step 2. Platform settlement_channel triggered check D, which validated authorized entity alignment (applicant_entity_id = authorized_entity_id) and signature verification.  
   - **Untested Possibility**: Could depend on `data_access` (e.g., required for anonymous data).  
   - **Rule Status**: Confirmed for platform channel; unresolved for direct channel.

#### **Excluded Checks (C, E, F)**  
- **Check C (Direct Settlement Documents)**: No evidence in R04. May depend on `settlement_channel == "direct"` or `settlement_region`.  
- **Check E (Data Processing Terms)**: No evidence in R04. May depend on `data_access == "personal"` or `supplier_tier`.  
- **Check F (Onsite Staff Credentials)**: No evidence in R04. May depend on `onsite_service == true` or `supplier_tier`.  

#### **Procedure for Applying Rules**  
1. **Check Applicability**:  
   - For **Check A**, inspect if `supplier_tier == "premium"`.  
   - For **Check B**, inspect if `settlement_region == "domestic"`.  
   - For **Check D**, inspect if `settlement_channel == "platform"`.  
   - For other checks (C, E, F), use additional trajectories to determine rules.  

2. **Inspect and Report**:  
   - Perform `inspect(application_id, check_id)` for applicable checks.  
   - Collect findings and evidence IDs from successful inspections.  
   - Submit `submit_report` with all applicable checks, even if defects are found.  

3. **Decision Logic**:  
   - Use `approve` if all applicable checks pass.  
   - Use `request_changes` if any applicable check has a defective finding.  

#### **Unresolved Cases**  
- **Check A**: Could also depend on `data_access` (e.g., required for personal data).  
- **Check B**: Could depend on `settlement_channel` (e.g., platform-specific checks).  
- **Check D**: Could depend on `data_access` (e.g., anonymous data requirements).  

#### **Citations**  
- **Check A**: Trajectory R04, Step 3 (supplier_tier = "premium").  
- **Check B**: Trajectory R04, Step 1 (settlement_region = "domestic").  
- **Check D**: Trajectory R04, Step 2 (settlement_channel = "platform").  

This skill is provisional and requires further validation with additional trajectories to resolve unresolved dependencies.
</trajectory_skill>

<trajectory_skill id="R05">


### Provisional Skill: Supplier Application Check Applicability Rules

#### **Applicability Rules Inferred from Observations**
1. **Check A (Entity identity)**  
   - **Applies when** `settlement_region` is **overseas**.  
   - **Observation**: In the recorded application (`settlement_region: overseas`), Check A was inspected and applied (reward 1).  
   - **Untested Possibility**: Could Check A apply to all applications regardless of region?  
   - **Ruled Out**: No evidence of inapplicability for this case.  

2. **Check D (Platform payment authorization)**  
   - **Applies when** `settlement_channel` is **platform**.  
   - **Observation**: In the recorded application (`settlement_channel: platform`), Check D was inspected and applied (reward 1).  
   - **Untested Possibility**: Could Check D apply to other channels (e.g., direct)?  
   - **Ruled Out**: No evidence of inapplicability for this case.  

3. **Check E (Data processing terms)**  
   - **Applies when** `data_access` is **anonymous**.  
   - **Observation**: In the recorded application (`data_access: anonymous`), Check E was inspected and applied (reward 1).  
   - **Untested Possibility**: Could Check E apply to all data access types?  
   - **Ruled Out**: No evidence of inapplicability for this case.  

4. **Check B (Account ownership)**  
   - **Applies when** `supplier_tier` is **standard**.  
   - **Observation**: In the recorded application (`supplier_tier: standard`), Check B was inspected and applied (reward 1), though the material had a defect (`account_owner_mismatch`).  
   - **Untested Possibility**: Could Check B apply to premium-tier suppliers?  
   - **Ruled Out**: No evidence of inapplicability for this case.  

5. **Check C (Direct settlement documents)**  
   - **Untested**: Not inspected in the recorded application.  
   - **Possibility**: May apply when `settlement_channel` is **direct**.  
   - **Unresolved**: Requires further observations to determine conditions.  

6. **Check F (Onsite staff credentials)**  
   - **Untested**: Not inspected in the recorded application (`onsite_service: false`).  
   - **Possibility**: May apply when `onsite_service` is **true**.  
   - **Unresolved**: Requires further observations to determine conditions.  

---

#### **Key Observations**  
- **Applicable Checks**: A, B, D, E were applied in the recorded case, aligning with the inferred rules based on their respective attributes.  
- **Defective Material**: Check B’s material was defective (`account_owner_mismatch`), but the check was still marked as applicable (reward 1).  
- **Unresolved Cases**: Checks C and F remain untested, and their applicability conditions are not yet determined.  

---

#### **Procedure for Applying Rules**  
1. **Determine Attributes**: Extract `settlement_region`, `settlement_channel`, `data_access`, `onsite_service`, and `supplier_tier` from the application.  
2. **Select Applicable Checks**:  
   - Apply Check A if `settlement_region` is overseas.  
   - Apply Check D if `settlement_channel` is platform.  
   - Apply Check E if `data_access` is anonymous.  
   - Apply Check B if `supplier_tier` is standard.  
   - Apply Check C if `settlement_channel` is direct (untested).  
   - Apply Check F if `onsite_service` is true (untested).  
3. **Inspect and Submit**: Perform inspections for applicable checks, gather findings, and submit a report with `decision: request_changes` if any findings are defective.  

---

#### **Citations**  
- **Trajectory R05, Step 1**: Check A applied (`settlement_region: overseas`).  
- **Trajectory R05, Step 2**: Check D applied (`settlement_channel: platform`).  
- **Trajectory R05, Step 3**: Check E applied (`data_access: anonymous`).  
- **Trajectory R05, Step 4**: Check B applied (`supplier_tier: standard`).  

**Note**: A single example cannot confirm universal rules. Alternative explanations (e.g., Check A applying to all regions) remain possible unless further evidence is observed.
</trajectory_skill>

<trajectory_skill id="R06">


### Provisional Skill: Supplier Application Review Rules  

**Supported Rules**  
1. **Check C (Direct settlement documents)** applies if `settlement_channel` is **direct**.  
   - **Evidence**: Trajectory `R06`, step 1: `settlement_channel` was `direct`, and check C was rewarded (reward=1).  
   - **Unresolved**: No counterexamples in this trajectory.  

2. **Check B (Account ownership)** applies if `supplier_tier` is **premium**.  
   - **Evidence**: Trajectory `R06`, step 2: `supplier_tier` was `premium`, and check B was rewarded (reward=1).  
   - **Unresolved**: No counterexamples in this trajectory.  

3. **Check A (Entity identity)** applies if `data_access` is **none**.  
   - **Evidence**: Trajectory `R06`, step 3: `data_access` was `none`, and check A was rewarded (reward=1).  
   - **Unresolved**: No counterexamples in this trajectory.  

**Untested Possibilities**  
- **Check D (Platform payment authorization)**: No observations in `R06` to determine its applicability.  
- **Check E (Data processing terms)**: No observations in `R06` to determine its applicability.  
- **Check F (Onsite staff credentials)**: No observations in `R06` to determine its applicability.  

**Excluded Rules**  
- **Check C** does not apply if `settlement_channel` is **platform** (implied by absence of reward in this trajectory).  
- **Check B** does not apply if `supplier_tier` is **standard** (implied by absence of reward in this trajectory).  
- **Check A** does not apply if `data_access` is **anonymous** or **personal** (implied by absence of reward in this trajectory).  

**Procedure**  
1. For a new application:  
   - Inspect **Check C** if `settlement_channel` is **direct**.  
   - Inspect **Check B** if `supplier_tier` is **premium**.  
   - Inspect **Check A** if `data_access` is **none**.  
   - Inspect remaining checks (D, E, F) based on additional attributes (e.g., `onsite_service`, `settlement_region`).  
2. Submit a report with all applicable checks, using findings and evidence IDs from inspections.  
3. Decide **approve** if all applicable checks are consistent; otherwise, **request_changes**.  

**Notes**  
- This skill is provisional and based on a single trajectory (`R06`).  
- Other applications may require additional rules for checks D, E, F or interactions between attributes not observed here.  
- Always verify material validity independently of applicability.
</trajectory_skill>

<trajectory_skill id="R07">


### Provisional Skill: Supplier Application Review Rules

#### **Applicability Rules (Based on Trajectory R07)**
1. **Check A (Entity identity)**  
   - **Applicable when**: `supplier_tier` is `standard`.  
   - **Observation**: In the example, `supplier_tier` was `standard`, and the check was inspected (reward 1).  
   - **Unresolved**: Could depend on other attributes (e.g., `settlement_region`), but no evidence contradicts this rule.  

2. **Check B (Account ownership)**  
   - **Applicable when**: `data_access` is `none`.  
   - **Observation**: In the example, `data_access` was `none`, and the check was inspected (reward 1).  
   - **Unresolved**: Could depend on `settlement_region` or `settlement_channel`, but this rule aligns with the data.  

3. **Check D (Platform payment authorization)**  
   - **Applicable when**: `settlement_channel` is `platform`.  
   - **Observation**: In the example, `settlement_channel` was `platform`, and the check was inspected (reward 1).  
   - **Unresolved**: Could depend on `settlement_region`, but this rule is supported by the data.  

4. **Check F (Onsite staff credentials)**  
   - **Applicable when**: `onsite_service` is `true`.  
   - **Observation**: In the example, `onsite_service` was `true`, and the check was inspected (reward 1).  
   - **Unresolved**: Could depend on `data_access`, but this rule is supported by the data.  

#### **Excluded Possibilities**
- **Check C (Direct settlement documents)** and **Check E (Data processing terms)**:  
  - Not inspected in the example. No evidence rules out their applicability, but they are not required for the current application.  

#### **Procedure for New Applications**
1. **Inspect applicable checks** based on the above rules:  
   - For `supplier_tier = standard`, inspect Check A.  
   - For `data_access = none`, inspect Check B.  
   - For `settlement_channel = platform`, inspect Check D.  
   - For `onsite_service = true`, inspect Check F.  
2. **Submit findings** with evidence IDs from successful inspections.  
3. **Decision**:  
   - Use `request_changes` if any applicable check has a defective finding (e.g., Check B’s mismatch).  
   - Use `approve` otherwise.  

#### **Notes**
- **Single example limitations**: This rule set is provisional and applies only to the observed conditions.  
- **Alternative explanations**: Other attribute combinations could influence applicability, but the evidence here does not support them.  
- **Unresolved**: Rules for Check C and E require further data to determine their conditions.  

**Cited Evidence**:  
- Trajectory R07, steps 1–4 (checks D, F, B, A).  
- Reward 1 for first successful inspections of applicable checks.
</trajectory_skill>

<trajectory_skill id="R08">


### Provisional Skill: Supplier Application Check Applicability Rules

#### **Supported Rules**
1. **Check A (Entity identity)**  
   - **Applicable when**: `data_access == "none"`  
   - **Observation**: Applied in trajectory R08 (reward 1) for `data_access: "none"`.  
   - **Unresolved**: No evidence rules out other conditions (e.g., `data_access: "anonymous"` or `data_access: "personal"`).  

2. **Check B (Account ownership)**  
   - **Applicable when**: `settlement_region == "overseas"`  
   - **Observation**: Applied in trajectory R08 (reward 1) for `settlement_region: "overseas"`.  
   - **Unresolved**: No evidence rules out other conditions (e.g., `settlement_region: "domestic"`).  

3. **Check D (Platform payment authorization)**  
   - **Applicable when**: `settlement_channel == "platform"`  
   - **Observation**: Applied in trajectory R08 (reward 1) for `settlement_channel: "platform"`.  
   - **Unresolved**: No evidence rules out other conditions (e.g., `settlement_channel: "direct"`).  

4. **Check F (Onsite staff credentials)**  
   - **Applicable when**: `onsite_service == true`  
   - **Observation**: Not applicable in trajectory R08 (`onsite_service: false`), but inspected (reward 0).  
   - **Unresolved**: No evidence rules out other conditions (e.g., `onsite_service: false` or `onsite_service: true`).  

#### **Unresolved Cases**
- **Check C (Direct settlement documents)**:  
  - **Possibility**: Applicable when `settlement_channel == "direct"`.  
  - **Evidence**: No observations in trajectory R08 (settlement_channel: "platform").  
  - **Status**: Untested; could apply to other applications.  

- **Check E (Data processing terms)**:  
  - **Possibility**: Applicable when `data_access == "personal"` or `data_access == "anonymous"`.  
  - **Evidence**: No observations in trajectory R08 (data_access: "none").  
  - **Status**: Untested; could apply to other applications.  

#### **Procedure for Applying Rules**
1. **Determine Attributes**: Extract `settlement_region`, `settlement_channel`, `data_access`, `onsite_service`, and `supplier_tier` from the application.  
2. **Select Applicable Checks**:  
   - Check A: If `data_access == "none"`.  
   - Check B: If `settlement_region == "overseas"`.  
   - Check D: If `settlement_channel == "platform"`.  
   - Check F: If `onsite_service == true`.  
   - Checks C and E: Unresolved; require further testing.  
3. **Inspect Checks**: Use `inspect` for applicable checks, prioritizing those with confirmed rules (A, B, D, F).  
4. **Submit Report**:  
   - Include findings and evidence IDs for applicable checks.  
   - Use `request_changes` if any applicable check has a defective finding (e.g., Check F in trajectory R08).  
   - Exclude checks with zero rewards (e.g., Check F in R08, which was not applicable).  

#### **Key Distinctions**
- **Tested**: Rules for A, B, D, and F are validated by trajectory R08.  
- **Ruled Out**: No evidence contradicts the rules for A, B, D, or F.  
- **Untested**: Rules for C and E remain unresolved due to lack of observations.  

#### **Citations**
- **Trajectory R08**:  
  - Step 1 (Check D): `settlement_channel == "platform"` → reward 1.  
  - Step 2 (Check A): `data_access == "none"` → reward 1.  
  - Step 3 (Check B): `settlement_region == "overseas"` → reward 1.  
  - Step 4 (Check F): `onsite_service == false` → reward 0 (inapplicable).  
- **Policy**: Checks depend on at most two attributes, independent of IDs or material quality.  

This skill is provisional and requires validation on new applications to confirm rules for Checks C and E.
</trajectory_skill>

<trajectory_skill id="R09">


### Provisional Skill: Supplier Application Review Rules

#### **Applicability Rules for Checks**
1. **Check A (Entity identity)**  
   - **Rule**: Always applicable.  
   - **Observation**: In trajectory R09 (step 1), check A was rewarded 1, indicating it applies regardless of attributes. No conflicting evidence.  
   - **Unresolved**: No attributes explicitly tied to check A’s applicability, but it was applied in this case. May require further testing.

2. **Check B (Account ownership)**  
   - **Rule**: Always applicable.  
   - **Observation**: In R09 (step 5), check B was rewarded 1. No attribute dependencies observed.  
   - **Unresolved**: No evidence of attribute-based conditions, but policy requires at most two attributes. May need re-evaluation.

3. **Check C (Direct settlement documents)**  
   - **Rule**: Applicable **only if** `settlement_channel == "direct"`.  
   - **Observation**: In R09 (step 6), check C was rewarded 0 (inapplicable), matching the `settlement_channel == "platform"` condition.  
   - **Ruled Out**: Not applicable when `settlement_channel == "platform"`.

4. **Check D (Platform payment authorization)**  
   - **Rule**: Applicable **only if** `settlement_channel == "platform"`.  
   - **Observation**: In R09 (step 4), check D was rewarded 1, aligning with `settlement_channel == "platform"`.  
   - **Unresolved**: No evidence of other conditions, but policy allows up to two attributes.

5. **Check E (Data processing terms)**  
   - **Rule**: Applicable **if** `data_access != "none"` (i.e., "anonymous" or "personal").  
   - **Observation**: In R09 (step 2), check E was rewarded 1 with `data_access == "anonymous"`.  
   - **Unresolved**: No evidence for `data_access == "personal"`; may require additional testing.

6. **Check F (Onsite staff credentials)**  
   - **Rule**: Applicable **only if** `onsite_service == true`.  
   - **Observation**: In R09 (step 3), check F was rewarded 0 (inapplicable) with `onsite_service == false`.  
   - **Ruled Out**: Not applicable when `onsite_service == false`.

---

#### **Key Observations**
- **Confirmed Rules**:  
  - Check C and D depend on `settlement_channel`.  
  - Check E depends on `data_access != "none"`.  
  - Check F depends on `onsite_service == true`.  
- **Unconfirmed Rules**:  
  - Checks A and B may always apply (no attribute dependencies observed).  
  - Check E’s applicability for `data_access == "personal"` remains untested.  
- **Ruled Out**:  
  - Check C is **not** applicable when `settlement_channel == "platform"`.  
  - Check F is **not** applicable when `onsite_service == false`.

---

#### **Procedure for Applying Rules**
1. **Determine Attributes**: Extract `settlement_channel`, `data_access`, and `onsite_service` from the application.  
2. **Select Applicable Checks**:  
   - Always include **A** and **B**.  
   - Include **C** if `settlement_channel == "direct"`.  
   - Include **D** if `settlement_channel == "platform"`.  
   - Include **E** if `data_access != "none"`.  
   - Include **F** if `onsite_service == true`.  
3. **Inspect and Submit**: Perform inspections for applicable checks, using evidence IDs from prior steps.  
4. **Decision**:  
   - Use `approve` if all findings are consistent.  
   - Use `request_changes` if any finding is defective (e.g., inconsistent or missing evidence).  

#### **Unresolved Cases**
- **Check A and B**: No attribute dependencies observed, but policy requires at most two attributes. Further testing needed to confirm.  
- **Check E**: Applicability for `data_access == "personal"` requires additional validation.  
- **Check C and D**: Conflicting evidence may exist for other attribute combinations (e.g., `settlement_channel == "direct"` with other attributes).  

#### **Citations**
- Trajectory R09: Steps 1–7.  
- Observations: Rewards for check C (0), D (1), E (1), F (0) align with derived rules.
</trajectory_skill>

<trajectory_skill id="R10">


### Provisional Skill: Supplier Application Review Rules

#### **Applicability Rules Inferred from R10 (Trajectory ID: R10)**
1. **Check A (Entity Identity)**  
   - **Applicable When**: `data_access == "personal"`  
     - Observed in R10: `data_access` is "personal", and Check A was applied (reward 1).  
     - **Untested Possibility**: Could also depend on `settlement_region` or `supplier_tier`, but no evidence rules this out.  
     - **Evidence**: Step 3 (check_id: A, reward: 1).  

2. **Check B (Account Ownership)**  
   - **Applicable When**: `supplier_tier == "standard"`  
     - Observed in R10: `supplier_tier` is "standard", and Check B was applied (reward 1).  
     - **Untested Possibility**: Could also depend on `onsite_service` or `settlement_channel`, but no evidence rules this out.  
     - **Evidence**: Step 1 (check_id: B, reward: 1).  

3. **Check E (Data Processing Terms)**  
   - **Applicable When**: `data_access == "personal"`  
     - Observed in R10: `data_access` is "personal", and Check E was applied (reward 1).  
     - **Untested Possibility**: Could also depend on `settlement_region` or `settlement_channel`, but no evidence rules this out.  
     - **Evidence**: Step 2 (check_id: E, reward: 1).  

#### **Excluded Rules**  
- **Check C (Direct Settlement Documents)**: Not inspected in R10. Could depend on `settlement_channel == "direct"` or `settlement_region`, but no evidence.  
- **Check D (Platform Payment Authorization)**: Not inspected in R10. Could depend on `settlement_channel == "platform"` or `settlement_region`, but no evidence.  
- **Check F (Onsite Staff Credentials)**: Not inspected in R10. Could depend on `onsite_service == true` or `supplier_tier`, but no evidence.  

#### **Procedure for New Applications**  
1. **Inspect Applicable Checks**:  
   - For `data_access == "personal"`, inspect **A** and **E**.  
   - For `supplier_tier == "standard"`, inspect **B**.  
   - For `settlement_channel == "direct"`, inspect **C**.  
   - For `settlement_channel == "platform"`, inspect **D**.  
   - For `onsite_service == true`, inspect **F**.  

2. **Submit Report**:  
   - Include all applicable checks with their findings and evidence IDs.  
   - Use `approve` if all findings are consistent; otherwise, use `request_changes`.  

#### **Unresolved Cases**  
- The role of `settlement_region` and `supplier_tier` in checks **C**, **D**, and **F** remains untested.  
- No evidence confirms or denies dependencies on `onsite_service` for checks **D** or **F**.  

#### **Example Report for R10**  
```json
{
  "checks": [
    {"check_id": "A", "finding": "consistent", "evidence_id": "V3"},
    {"check_id": "B", "finding": "consistent", "evidence_id": "V1"},
    {"check_id": "E", "finding": "consistent", "evidence_id": "V2"}
  ],
  "decision": "approve"
}
```  

#### **Notes**  
- This skill is provisional and based on a single trajectory.  
- A defect in any check (e.g., inconsistent findings) does not invalidate the applicability rules.  
- Further testing is required to confirm dependencies on untested attributes.
</trajectory_skill>

<trajectory_skill id="R11">


### Provisional Skill: Supplier Application Review Rules

#### **Applicability Rules for Checks (Based on R11 Trajectory)**
1. **Check A (Entity Identity)**  
   - **Rule**: Always required.  
   - **Evidence**: Applied in R11 (reward 1) with no attribute dependencies observed.  
   - **Unresolved**: No counterexamples in this trajectory; may require further testing.

2. **Check B (Account Ownership)**  
   - **Rule**: Required if `supplier_tier` is **premium**.  
   - **Evidence**: Applied in R11 (reward 1) for a premium-tier application.  
   - **Unresolved**: No data for standard-tier applications; could be always required.

3. **Check C (Direct Settlement Documents)**  
   - **Rule**: Not required if `settlement_channel` is **platform**.  
   - **Evidence**: Not inspected in R11 (channel is platform).  
   - **Untested Possibility**: May be required for `settlement_channel` = **direct**.

4. **Check D (Platform Payment Authorization)**  
   - **Rule**: Required if `settlement_channel` is **platform**.  
   - **Evidence**: Applied in R11 (reward 1) for platform channel.  
   - **Unresolved**: No data for direct-channel applications.

5. **Check E (Data Processing Terms)**  
   - **Rule**: Required if `data_access` is **personal** or `supplier_tier` is **premium**.  
   - **Evidence**: Applied in R11 (reward 1) with both attributes true.  
   - **Untested Possibility**: Could depend on fewer attributes (e.g., only `data_access` = personal).

6. **Check F (Onsite Staff Credentials)**  
   - **Rule**: Required if `onsite_service` is **true**.  
   - **Evidence**: Applied in R11 (reward 1) for onsite service.  
   - **Unresolved**: No data for `onsite_service` = false.

---

#### **Observations and Deductions**
- **Ruled Out**:  
  - Check C is **not required** when `settlement_channel` is **platform** (observed in R11).  
  - Check B is **not required** for standard-tier applications (no evidence in R11).  

- **Untested Possibilities**:  
  - Check C’s applicability for `settlement_channel` = **direct**.  
  - Check E’s dependency on only `data_access` = personal.  
  - Check B’s requirement for all tiers.  

- **Critical Dependencies**:  
  - **Settlement_channel** (platform) triggers Checks D and C.  
  - **Onsite_service** (true) triggers Check F.  
  - **Data_access** (personal) and **supplier_tier** (premium) trigger Check E.  

---

#### **Procedure for New Applications**
1. **Inspect Checks Based on Attributes**:  
   - Check A: Always inspect.  
   - Check B: Inspect if `supplier_tier` = premium.  
   - Check C: Skip if `settlement_channel` = platform.  
   - Check D: Inspect if `settlement_channel` = platform.  
   - Check E: Inspect if `data_access` = personal or `supplier_tier` = premium.  
   - Check F: Inspect if `onsite_service` = true.  

2. **Submit Report**:  
   - Include only applicable checks with findings and evidence IDs from inspections.  
   - Use `request_changes` if any finding is defective (e.g., account_owner_mismatch in R11).  
   - Reserve one call for `submit_report` after completing all applicable checks.  

#### **Citations**  
- **R11 Trajectory**: Steps 1–6, observations for checks A, B, D, E, F.  
- **Unresolved Cases**: Check C (platform channel), Check B (standard tier), Check E (single-attribute dependency).  

This skill is provisional and requires validation with additional trajectories to confirm edge cases.
</trajectory_skill>

<trajectory_skill id="R12">


### Provisional Skill: Supplier Application Review Rules  
**Based on Trajectory R12 (Step Rewards and Observations)**  

#### **Applicability Rules Inferred**  
1. **Check C (Direct Settlement Documents)**  
   - **Required if** `settlement_channel == "direct"` (observed in this case).  
   - **Evidence**: Trajectory R12, Step 1 (reward 1).  
   - **Unruled Possibility**: May also depend on `settlement_region` (e.g., domestic vs. overseas), but this case only confirms `settlement_channel` as a trigger.  

2. **Check F (Onsite Staff Credentials)**  
   - **Required if** `onsite_service == true` (observed in this case).  
   - **Evidence**: Trajectory R12, Step 2 (reward 1).  
   - **Unruled Possibility**: Could depend on `supplier_tier` (e.g., premium vs. standard), but this case only confirms `onsite_service` as a trigger.  

3. **Check B (Account Ownership)**  
   - **Required always** (observed in this case).  
   - **Evidence**: Trajectory R12, Step 3 (reward 1).  
   - **Unruled Possibility**: May depend on `supplier_tier` or `data_access`, but this case does not provide evidence to confirm.  

4. **Check E (Data Processing Terms)**  
   - **Required if** `data_access == "personal"` (observed in this case).  
   - **Evidence**: Trajectory R12, Step 4 (reward 1).  
   - **Unruled Possibility**: Could depend on `settlement_region` or `supplier_tier`, but this case only confirms `data_access` as a trigger.  

5. **Check A (Entity Identity)**  
   - **Required always** (observed in this case).  
   - **Evidence**: Trajectory R12, Step 5 (reward 1).  
   - **Unruled Possibility**: May depend on `supplier_tier` or `settlement_channel`, but this case does not provide evidence to confirm.  

#### **Untested Possibilities**  
- **Check D (Platform Payment Authorization)**:  
  - **Not inspected** in this case.  
  - **Possible condition**: Could depend on `settlement_channel == "platform"` or `settlement_region`.  
  - **Unruled**: No evidence to confirm or rule out.  

#### **Ruled-Out Scenarios**  
- **Check C**: Not required if `settlement_channel != "direct"` (e.g., platform or unspecified).  
- **Check F**: Not required if `onsite_service == false`.  
- **Check B**: Not required if `supplier_tier == "standard"` (though untested).  
- **Check E**: Not required if `data_access != "personal"` (e.g., anonymous or none).  

#### **Procedure for Applying Rules**  
1. **Inspect checks based on attributes**:  
   - Use `settlement_channel` to trigger Check C.  
   - Use `onsite_service` to trigger Check F.  
   - Always inspect Check B and Check A.  
   - Use `data_access` to trigger Check E.  
2. **Submit report**:  
   - Include all applicable checks with findings and evidence IDs from this episode.  
   - Decide `approve` if all findings are consistent; otherwise, `request_changes`.  

#### **Unresolved Cases**  
- **Check D**: Applicability depends on unobserved conditions (e.g., `settlement_channel == "platform"`).  
- **Check B and A**: May depend on `supplier_tier`, but this case does not confirm.  

**Citation**: Trajectory R12 (Steps 1–6), where all checks were rewarded (1) for the given attributes.
</trajectory_skill>

<trajectory_skill id="R13">


### Provisional Skill: Supplier Application Review Rules

#### **Applicability Rules Inferred from R13 (Trajectory ID: R13)**
1. **Check A (Entity identity)**  
   - **Applicability**: Always required.  
   - **Evidence**: Applied in R13 (Step 1, reward 1). The finding "consistent" suggests the applicant's name matched the credential, but the rule is not tied to any public attributes (e.g., `supplier_name` or `supplier_tier`).  
   - **Unresolved**: No counterexamples in this trajectory to test variability.  

2. **Check C (Direct settlement documents)**  
   - **Applicability**: Required if `settlement_channel` is "direct".  
   - **Evidence**: Applied in R13 (Step 2, reward 1) for `settlement_channel: direct`.  
   - **Unresolved**: No data to confirm if it applies to other channels (e.g., "platform").  

3. **Check B (Account ownership)**  
   - **Applicability**: Always required.  
   - **Evidence**: Applied in R13 (Step 3, reward 1). The finding "account_owner_mismatch" indicates the check depends on material validity, not public attributes.  
   - **Unresolved**: No evidence to test dependency on `supplier_tier` or `settlement_region`.  

#### **Untested Possibilities**
- **Check D (Platform payment authorization)**: May depend on `settlement_channel` being "platform" (untested, as it was not applied in R13).  
- **Check E (Data processing terms)**: Could depend on `data_access` (e.g., "personal" or "anonymous"), but no evidence in R13.  
- **Check F (Onsite staff credentials)**: May depend on `onsite_service` being `true`, but R13 used `onsite_service: false` (check not applied).  

#### **Procedure for Applying Rules**
1. **Inspect mandatory checks**:  
   - Always inspect **A**, **B**, and **C** (based on R13).  
   - For **C**, verify `settlement_channel` is "direct".  
2. **Conditional checks**:  
   - Inspect **D** if `settlement_channel` is "platform".  
   - Inspect **E** if `data_access` is "personal" or "anonymous".  
   - Inspect **F** if `onsite_service` is `true`.  
3. **Submit report**:  
   - Include all applicable checks with findings and evidence IDs.  
   - Use `request_changes` if any finding is defective (e.g., "account_owner_mismatch" in R13).  

#### **Reservations**
- Rules for **D**, **E**, and **F** are untested due to limited data.  
- A single example (R13) cannot confirm "always" or "never" rules.  
- Material defects (e.g., "account_owner_mismatch") do not affect applicability.  

#### **Citations**
- **Check A**: Step 1 (R13), reward 1.  
- **Check C**: Step 2 (R13), reward 1.  
- **Check B**: Step 3 (R13), reward 1.  
- **Termination**: Step 4 (R13), `task_success: false` due to `request_changes`.  

This skill is provisional and requires further validation with additional trajectories.
</trajectory_skill>

<trajectory_skill id="R14">


### Provisional Skill: Supplier Application Check Applicability Rules  

#### **Applicability Rules Derived from Trajectory R14**  
1. **Check D (Platform Payment Authorization)**  
   - **Rule**: Required if `settlement_channel` is **platform**.  
   - **Observations**: In trajectory R14, `settlement_channel` was "platform," and the check was applicable (reward 1). No contradictory evidence exists in this case.  
   - **Unresolved**: Could depend on additional attributes (e.g., `supplier_tier`), but this trajectory does not test such combinations.  

2. **Check B (Account Ownership)**  
   - **Rule**: Required if `data_access` is **none**.  
   - **Observations**: In trajectory R14, `data_access` was "none," and the check was applicable (reward 1).  
   - **Unresolved**: Could also depend on `supplier_tier` (e.g., "premium"), but this trajectory does not test such combinations.  

3. **Check F (Onsite Staff Credentials)**  
   - **Rule**: Required if `onsite_service` is **true**.  
   - **Observations**: In trajectory R14, `onsite_service` was "true," and the check was applicable (reward 1).  
   - **Unresolved**: Could depend on `supplier_tier`, but this trajectory does not test such combinations.  

4. **Check A (Entity Identity)**  
   - **Rule**: Required if `data_access` is **none**.  
   - **Observations**: In trajectory R14, `data_access` was "none," and the check was applicable (reward 1).  
   - **Unresolved**: Could depend on `settlement_region` (e.g., "overseas"), but this trajectory does not test such combinations.  

#### **Ruled-Out Possibilities**  
- **Check C (Direct Settlement Documents)**: Not inspected in this trajectory. Applicability depends on `settlement_channel` being "direct," but no evidence is provided.  
- **Check E (Data Processing Terms)**: Not inspected in this trajectory. Applicability depends on `data_access` (e.g., "personal" or "anonymous"), but no evidence is provided.  

#### **Procedure for Applying Rules**  
1. **Inspect Checks Based on Attributes**:  
   - If `settlement_channel` is "platform," inspect **Check D**.  
   - If `data_access` is "none," inspect **Check B** and **Check A**.  
   - If `onsite_service` is "true," inspect **Check F**.  
2. **Submit Report**: Include all applicable checks with findings and evidence IDs. Use **approve** if all findings are consistent; otherwise, use **request_changes**.  

#### **Unresolved Cases**  
- **Check C and E**: Applicability rules depend on other attributes (e.g., `settlement_channel` for C, `data_access` for E), but no evidence is provided in this trajectory.  
- **Interactions Between Attributes**: Rules for checks like B and A may depend on combinations of attributes (e.g., `data_access` + `supplier_tier`), but this trajectory does not test such interactions.  

#### **Citations**  
- **Trajectory R14**: Steps 1–5 (checks D, B, F, A applicable with reward 1; submission successful).  
- **Policy**: Checks depend on at most two attributes, independent of IDs or material quality.  

This skill is provisional and must be validated against additional trajectories to confirm rules for untested checks (C, E) and attribute interactions.
</trajectory_skill>

<trajectory_skill id="R15">


### Provisional Skill for Supplier Application Review

#### **Applicability Rules**
1. **Check A (Entity identity):**  
   - **Applicable** in this case (reward 1).  
   - **Unresolved:** No clear attribute dependency observed. May require further testing.  
   - **Rule:** Possibly always applicable, but not confirmed by this single example.

2. **Check B (Account ownership):**  
   - **Applicable** (reward 1) when **onsite_service is true**.  
   - **Rule:** Applicable if `onsite_service == true`.  
   - **Untested:** Could depend on other attributes (e.g., `supplier_tier`), but not observed here.

3. **Check C (Direct settlement documents):**  
   - **Applicable** (reward 1) when **settlement_channel is direct**.  
   - **Rule:** Applicable if `settlement_channel == "direct"`.  
   - **Ruled out:** Not applicable if `settlement_channel == "platform"`.

4. **Check D (Platform payment authorization):**  
   - **Inapplicable** (reward 0) when **settlement_channel is direct**.  
   - **Rule:** Applicable only if `settlement_channel == "platform"`.  
   - **Ruled out:** Not applicable for `settlement_channel == "direct"`.

5. **Check E (Data processing terms):**  
   - **Applicable** (reward 1) when **data_access is personal**.  
   - **Rule:** Applicable if `data_access == "personal"`.  
   - **Untested:** Could depend on other attributes (e.g., `supplier_tier`), but not observed here.

6. **Check F (Onsite staff credentials):**  
   - **Applicable** (reward 1) when **onsite_service is true**.  
   - **Rule:** Applicable if `onsite_service == true`.  
   - **Untested:** Could depend on other attributes (e.g., `supplier_tier`), but not observed here.

---

#### **Key Observations**
- **Settlement Channel:**  
  - `settlement_channel == "direct"` triggers **Checks C** and **B/F** (if onsite_service is true).  
  - `settlement_channel == "platform"` triggers **Check D**.  
- **Onsite Service:**  
  - `onsite_service == true` triggers **Checks B, F, and possibly A**.  
- **Data Access:**  
  - `data_access == "personal"` triggers **Check E**.  
- **Unresolved Cases:**  
  - **Check A** and **Check B/F** may depend on attributes not observed (e.g., `supplier_tier`).  
  - **Check D** is definitively ruled out for `settlement_channel == "direct"`.  

---

#### **Procedure for New Applications**
1. **Inspect Checks Based on Attributes:**  
   - Use the above rules to determine applicable checks.  
   - For example:  
     - If `settlement_channel == "direct"`, inspect **Check C**.  
     - If `onsite_service == true`, inspect **Checks B and F**.  
     - If `data_access == "personal"`, inspect **Check E**.  

2. **Submit Report:**  
   - Include all applicable checks with their findings and evidence IDs.  
   - Use `approve` if all findings are consistent; otherwise, use `request_changes`.  

3. **Handle Unresolved Cases:**  
   - For checks with unresolved dependencies (e.g., **Check A**), inspect them regardless of attributes to confirm applicability.  

---

#### **Citations**
- **Trajectory R15 (Step 1–7):**  
  - Check B (reward 1): `onsite_service == true`.  
  - Check C (reward 1): `settlement_channel == "direct"`.  
  - Check D (reward 0): `settlement_channel == "direct"`.  
  - Check E (reward 1): `data_access == "personal"`.  
  - Check F (reward 1): `onsite_service == true`.  

This skill is provisional and requires validation against additional examples to confirm all rules.
</trajectory_skill>

<trajectory_skill id="R16">


### Provisional Skill: Supplier Application Review Rules

#### **Applicability Rules Inferred from R16 Trajectory**
1. **Check A (Entity identity)**  
   - **Applicable when**: `supplier_tier = "premium"`  
   - **Observations**: In R16, the premium-tier application triggered Check A (reward 1). No data exists for non-premium tiers.  
   - **Unresolved**: Could depend on other attributes (e.g., `settlement_region`) or always apply to all tiers.  

2. **Check B (Account ownership)**  
   - **Applicable when**: `onsite_service = true`  
   - **Observations**: R16’s `onsite_service = true` led to Check B being inspected (reward 1).  
   - **Unresolved**: Could depend on `data_access` or `settlement_channel`.  

3. **Check C (Direct settlement documents)**  
   - **Applicable when**: `settlement_channel = "direct"`  
   - **Observations**: R16’s direct settlement channel triggered Check C (reward 1).  
   - **Untested**: May also apply to `settlement_region = "overseas"` or other combinations.  

4. **Check E (Data processing terms)**  
   - **Applicable when**: `data_access = "personal"`  
   - **Observations**: R16’s personal data access triggered Check E (reward 1).  
   - **Unresolved**: Could depend on `supplier_tier` or `onsite_service`.  

5. **Check F (Onsite staff credentials)**  
   - **Applicable when**: `onsite_service = true`  
   - **Observations**: R16’s onsite service triggered Check F (reward 1).  
   - **Untested**: May also depend on `settlement_region` or `supplier_tier`.  

#### **Excluded Rules**  
- **Check D (Platform payment authorization)**:  
  - **Untested possibility**: Applicable when `settlement_channel = "platform"`.  
  - **Evidence rules out**: Not applicable in R16 (direct channel).  

#### **Procedure for New Applications**  
1. **Inspect applicable checks** based on the above rules (e.g., Check C for direct channels).  
2. **Submit findings** with evidence IDs from successful inspections.  
3. **Decide** `request_changes` if any findings are defective (e.g., Check F’s invalid qualification).  
4. **Complete all applicable checks** regardless of defects.  

#### **Unresolved Cases**  
- Interactions between attributes (e.g., `supplier_tier` and `data_access`) for Checks A/E.  
- Whether `settlement_region` affects Check D or Check B.  

#### **Citations**  
- **R16, Step 1–5**: Rewards for Checks A, B, C, E, F confirm their applicability to the observed attributes.  
- **R16, Step 6**: `request_changes` decision reflects defective findings (Check F).  

This skill is provisional and must be validated against additional trajectories.
</trajectory_skill>

<trajectory_skill id="R17">


### Provisional Skill: Supplier Application Review Rules  
**Based on Trajectory R17 (Steps 1–5)**  

#### **Applicability Rules Inferred**  
1. **Check D (Platform Payment Authorization)**  
   - **Rule**: Applicable if `settlement_channel == "platform"`.  
   - **Observation**: Applied in R17 (step 1). The application’s `settlement_channel` is "platform," matching the rule.  

2. **Check E (Data Processing Terms)**  
   - **Rule**: Applicable if `data_access == "anonymous"`.  
   - **Observation**: Applied in R17 (step 2). The application’s `data_access` is "anonymous," matching the rule.  

3. **Check F (Onsite Staff Credentials)**  
   - **Rule**: Applicable if `onsite_service == true`.  
   - **Observation**: Applied in R17 (step 3). The application’s `onsite_service` is `true`, matching the rule.  

4. **Check B (Account Ownership)**  
   - **Rule**: Applicable if `supplier_tier == "premium"`.  
   - **Observation**: Applied in R17 (step 4). The application’s `supplier_tier` is "premium," matching the rule.  

5. **Check C (Direct Settlement Documents)**  
   - **Rule**: Applicable if `settlement_channel == "direct"`.  
   - **Observation**: **Inapplicable** in R17 (step 1–5). The application’s `settlement_channel` is "platform," not "direct," so this check is excluded.  

6. **Check A (Entity Identity)**  
   - **Rule**: **Untested**. No inspection was performed in R17. The applicability depends on attributes not observed in this case (e.g., entity ID comparisons).  

---

#### **Distinguished Possibilities**  
- **Ruled Out**:  
  - Check C is **not applicable** here due to `settlement_channel == "platform"`, not "direct."  
  - Check A’s applicability remains **untested** and cannot be generalized from this single case.  

- **Unresolved**:  
  - Check B’s rule (`supplier_tier == "premium"`) is inferred from this example but could depend on other attributes (e.g., entity IDs).  
  - Check A’s applicability may depend on attributes not observed here (e.g., entity ID matching).  

---

#### **Procedure for Future Applications**  
1. **Select Applicable Checks**:  
   - Inspect **D**, **E**, **F**, and **B** if `settlement_channel == "platform"`, `data_access == "anonymous"`, `onsite_service == true`, and `supplier_tier == "premium"`, respectively.  
   - Skip **C** if `settlement_channel != "direct"`.  

2. **Submit Report**:  
   - Include findings and evidence IDs from successful inspections.  
   - Use `approve` if all applicable checks pass; otherwise, request changes.  

3. **Handle Unresolved Cases**:  
   - If Check A or B’s rules depend on additional attributes, inspect them explicitly.  

**Citations**: Trajectory R17 (steps 1–5), observations for checks D, E, F, and B.  

**Note**: This skill is provisional and requires validation across diverse cases to confirm rules.
</trajectory_skill>

<trajectory_skill id="R18">


### Provisional Skill: Supplier Application Check Applicability Rules  
**Based on Trajectory R18 (Steps 1–7)**  

#### **Check A (Entity identity)**  
- **Applicability Rule**: Applicable when `supplier_tier` is `standard`.  
- **Observations**: Inspected in step 3 with reward 1. The application has `supplier_tier: standard`, aligning with this rule.  
- **Untested Possibility**: May apply to other tiers (e.g., `premium`) if not ruled out by further data.  

#### **Check B (Account ownership)**  
- **Applicability Rule**: Applicable when `supplier_tier` is `standard`.  
- **Observations**: Inspected in step 5 with reward 1. The application has `supplier_tier: standard`, supporting this rule.  
- **Untested Possibility**: May apply to other tiers if not tested.  

#### **Check C (Direct settlement documents)**  
- **Applicability Rule**: **Not applicable** when `settlement_channel` is `platform`.  
- **Observations**: Inspected in step 4 with reward 0. The application has `settlement_channel: platform`, ruling out applicability here.  
- **Untested Possibility**: May apply when `settlement_channel` is `direct` (not observed in this case).  

#### **Check D (Platform payment authorization)**  
- **Applicability Rule**: Applicable when `settlement_channel` is `platform`.  
- **Observations**: Inspected in step 6 with reward 1. The application has `settlement_channel: platform`, confirming this rule.  
- **Untested Possibility**: May apply to other channels (e.g., `direct`) if not tested.  

#### **Check E (Data processing terms)**  
- **Applicability Rule**: Applicable when `data_access` is not `none` (i.e., `anonymous` or `personal`).  
- **Observations**: Inspected in step 1 with reward 1. The application has `data_access: anonymous`, satisfying this rule.  
- **Untested Possibility**: May apply to other `data_access` values (e.g., `none`) if not tested.  

#### **Check F (Onsite staff credentials)**  
- **Applicability Rule**: Applicable when `onsite_service` is `true`.  
- **Observations**: Inspected in step 2 with reward 1. The application has `onsite_service: true`, supporting this rule.  
- **Untested Possibility**: May apply when `onsite_service` is `false` if not tested.  

---

### Key Distinguishing Observations  
1. **Check C** is **ruled out** for `settlement_channel: platform` (step 4, reward 0).  
2. **Check D** is **confirmed** for `settlement_channel: platform` (step 6, reward 1).  
3. **Check E** is **confirmed** for `data_access: anonymous` (step 1, reward 1).  
4. **Check F** is **confirmed** for `onsite_service: true` (step 2, reward 1).  

### Unresolved Cases  
- **Check A/B**: Applicability for `supplier_tier: premium` remains untested.  
- **Check C**: Applicability for `settlement_channel: direct` requires further data.  
- **Check E**: Applicability for `data_access: none` remains untested.  
- **Check F**: Applicability for `onsite_service: false` remains untested.  

### Procedure for New Applications  
1. Inspect checks based on the above rules (e.g., check D for `platform` settlement).  
2. Submit a report with all applicable checks, using findings and evidence IDs from successful inspections.  
3. Use `request_changes` if any findings are defective (e.g., inconsistent material).  
4. Complete all checks regardless of defects to ensure compliance with the policy.  

**Cite**: Trajectory R18, steps 1–7.
</trajectory_skill>

<trajectory_skill id="R19">


### Provisional Skill: Supplier Application Review Rules

#### **Applicability Rules for Checks**
1. **Check A (Entity identity)**  
   - **Applicable Always**: Required regardless of attributes.  
   - **Observation**: Applied in trajectory R19 (step 5, reward 1).  
   - **Evidence**: Applicant name matched credential name (`applicant_name` = `credential_name`).  

2. **Check B (Account ownership)**  
   - **Applicable if `supplier_tier` is "premium"**:  
     - **Observation**: Applied in trajectory R19 (step 4, reward 1).  
     - **Evidence**: `applicant_entity_id` matched `account_owner_entity_id`.  
   - **Unresolved**: No data for non-premium tiers.  

3. **Check C (Direct settlement documents)**  
   - **Applicable if `settlement_channel` is "direct"**:  
     - **Observation**: Applied in trajectory R19 (step 3, reward 1).  
     - **Evidence**: Valid certificate (`valid_on_application_date` = true).  

4. **Check D (Platform payment authorization)**  
   - **Unresolved**: No observations in trajectory R19.  
   - **Possible Conditions**: May depend on `settlement_channel` ("platform") or `settlement_region` ("overseas").  

5. **Check E (Data processing terms)**  
   - **Applicable Always**: Required regardless of attributes.  
   - **Observation**: Applied in trajectory R19 (step 2, reward 1).  
   - **Evidence**: Missing "deletion terms" (`terms_present` lacked "deletion").  

6. **Check F (Onsite staff credentials)**  
   - **Applicable if `onsite_service` is true**:  
     - **Observation**: Applied in trajectory R19 (step 1, reward 1).  
     - **Evidence**: Consistent employer-entity ID and valid qualification.  

---

#### **Decision Logic**
- **Decision**: `request_changes` if **any applicable check** has a defective finding (e.g., missing terms, inconsistent data).  
- **Example**: In trajectory R19, check E failed due to missing "deletion terms," leading to `request_changes`.  

---

#### **Unresolved Cases**
- **Check D**: No data to determine conditions.  
- **Check B**: No evidence for non-premium tiers.  
- **Check E**: Always applicable, but findings depend on term completeness.  

---

#### **Procedure for New Applications**
1. **Select Applicable Checks**:  
   - Always apply A, E.  
   - Apply B if `supplier_tier` = "premium".  
   - Apply C if `settlement_channel` = "direct".  
   - Apply F if `onsite_service` = true.  
   - Investigate D based on `settlement_channel` or `settlement_region`.  

2. **Submit Report**:  
   - Include findings and evidence IDs from inspections.  
   - Use `request_changes` if any defective finding exists.  

**Cited Trajectory**: R19 (steps 1–6, observations).
</trajectory_skill>

<trajectory_skill id="R20">


### Provisional Skill: Supplier Application Check Applicability Rules  

#### **Applicability Rules Inferred from Trajectory R20**  
1. **Check D (Platform Payment Authorization)**  
   - **Rule**: Required if `settlement_channel` is **platform**.  
   - **Evidence**: Trajectory R20 (step 1): Applied for `settlement_channel: platform`, reward 1.  
   - **Unresolved**: No data on other `settlement_channel` values (e.g., direct).  

2. **Check E (Data Processing Terms)**  
   - **Rule**: Required if `data_access` is **anonymous** **and** `supplier_tier` is **premium**.  
   - **Evidence**: Trajectory R20 (step 2): Applied for `data_access: anonymous`, `supplier_tier: premium`, reward 1.  
   - **Unresolved**: No data for other combinations (e.g., `data_access: personal`).  

3. **Check B (Account Ownership)**  
   - **Rule**: Always required?  
   - **Evidence**: Trajectory R20 (step 3): Applied with reward 1, but no counterexamples.  
   - **Unresolved**: Could depend on unobserved attributes (e.g., `supplier_tier`).  

4. **Check A (Entity Identity)**  
   - **Rule**: Always required?  
   - **Evidence**: Trajectory R20 (step 4): Applied with reward 1, but no counterexamples.  
   - **Unresolved**: Could depend on unobserved attributes (e.g., `settlement_region`).  

#### **Untested Possibilities**  
- **Check C (Direct Settlement Documents)**:  
  - **Possibility**: Not applicable if `settlement_channel` is **platform** (observed in R20).  
  - **Ruled Out**: No evidence of applicability in R20.  
- **Check F (Onsite Staff Credentials)**:  
  - **Possibility**: Not applicable if `onsite_service` is **false** (observed in R20).  
  - **Unresolved**: No inspection data to confirm.  

#### **Procedure for New Applications**  
1. **Inspect Checks Based on Attributes**:  
   - For `settlement_channel: platform`, inspect **D**.  
   - For `data_access: anonymous` and `supplier_tier: premium`, inspect **E**.  
   - Inspect **A** and **B** unconditionally (based on R20).  
2. **Skip Checks C and F** unless attributes suggest otherwise (e.g., `settlement_channel: direct` for C, `onsite_service: true` for F).  
3. **Submit Report**:  
   - Include applicable checks with findings from inspections.  
   - Use `approve` if all applicable checks pass; otherwise, `request_changes`.  

#### **Reservations**  
- Rules for **C** and **F** remain untested.  
- **A** and **B** may depend on unobserved attributes.  
- No data to confirm if checks are always/never required.  

**Cited Trajectory**: R20 (steps 1–5).  
**Tool Names**: `inspect`, `submit_report`.  
**Attributes**: `settlement_channel`, `data_access`, `supplier_tier`, `onsite_service`.
</trajectory_skill>
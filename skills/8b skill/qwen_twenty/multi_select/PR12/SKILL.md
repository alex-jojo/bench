<trajectory_skill id="R01">


### Provisional Skill: Supplier Application Check Applicability Rules  

#### **Supported Rules**  
1. **Check B (Account ownership)**  
   - **Applicability**: Always required.  
   - **Evidence**: In trajectory R01, check B was inspected first (step 1) and rewarded (reward=1). The application attributes do not directly influence this check, suggesting it is universally required.  
   - **Unresolved**: No counterexamples in this trajectory.  

2. **Check D (Platform payment authorization)**  
   - **Applicability**: Required if `settlement_channel` is **platform**.  
   - **Evidence**: In trajectory R01, `settlement_channel` is "platform," and check D was inspected (step 2) with reward=1.  
   - **Ruled Out**: Not required if `settlement_channel` is "direct."  

3. **Check E (Data processing terms)**  
   - **Applicability**: Required if `data_access` is **anonymous** or **personal**.  
   - **Evidence**: In trajectory R01, `data_access` is "anonymous," and check E was inspected (step 3) with reward=1.  
   - **Unresolved**: No evidence for `data_access`="personal" in this trajectory.  

#### **Unresolved Cases**  
- **Checks A, C, F**: No observations in trajectory R01. Their applicability depends on other attributes (e.g., `onsite_service`, `supplier_tier`) not tested here.  
- **Check B**: While always required in this case, the policy allows for conditional applicability (e.g., based on `supplier_tier`). Further data is needed to confirm.  

#### **Procedure**  
1. **Inspect checks based on rules**:  
   - Always inspect **B**.  
   - Inspect **D** if `settlement_channel` is "platform."  
   - Inspect **E** if `data_access` is "anonymous" or "personal."  
2. **Submit report**: Include all applicable checks with findings and evidence IDs. Use `approve` if no defective findings; otherwise, use `request_changes`.  

#### **Citations**  
- **Check B**: Trajectory R01, step 1 (reward=1).  
- **Check D**: Trajectory R01, step 2 (reward=1).  
- **Check E**: Trajectory R01, step 3 (reward=1).  

#### **Notes**  
- A single example cannot establish an "always" or "never" rule. Further trajectories are needed to validate conditional rules (e.g., Check B's dependency on `supplier_tier`).  
- Untested checks (A, C, F) may depend on attributes not observed in this case.
</trajectory_skill>

<trajectory_skill id="R02">


### Provisional Skill: Supplier Application Check Applicability Rules

#### **Applicability Rules**
1. **Check A (Entity identity)**  
   - **Rule**: Always applicable.  
   - **Observation**: In trajectory R02 (step 6), the check was inspected and rewarded (reward 1) regardless of attributes. No evidence of dependency on attributes.  
   - **Unresolved**: May depend on attributes not recorded in this case (e.g., credential type).  

2. **Check B (Account ownership)**  
   - **Rule**: Always applicable.  
   - **Observation**: In R02 (step 1), the check was inspected and rewarded (reward 1). The facts showed consistent entity IDs, but no explicit attribute dependency.  
   - **Unresolved**: Could depend on attributes like `supplier_tier` or `settlement_region` not observed here.  

3. **Check C (Direct settlement documents)**  
   - **Rule**: Applicable if `settlement_channel` is **direct**.  
   - **Observation**: In R02 (step 5), the check was inspected and rewarded (reward 1) because `settlement_channel` was direct.  
   - **Ruled Out**: Not applicable if `settlement_channel` is platform (e.g., check D).  

4. **Check D (Platform payment authorization)**  
   - **Rule**: Applicable if `settlement_channel` is **platform**.  
   - **Observation**: In R02 (step 4), the check was inspected but not rewarded (reward 0) because `settlement_channel` was direct.  
   - **Unresolved**: Could depend on `settlement_region` (e.g., overseas vs. domestic).  

5. **Check E (Data processing terms)**  
   - **Rule**: Applicable if `data_access` is **anonymous** or **personal**.  
   - **Observation**: In R02 (step 2), the check was inspected and rewarded (reward 1) because `data_access` was anonymous.  
   - **Unresolved**: May require additional attributes like `supplier_tier` for stricter conditions.  

6. **Check F (Onsite staff credentials)**  
   - **Rule**: Applicable if `onsite_service` is **true**.  
   - **Observation**: In R02 (step 3), the check was inspected and rewarded (reward 1) because `onsite_service` was true.  
   - **Ruled Out**: Not applicable if `onsite_service` is false.  

---

#### **Key Distinctions**
- **Ruled Out**:  
  - Check D is **not applicable** if `settlement_channel` is direct (R02, step 4, reward 0).  
  - Check C is **not applicable** if `settlement_channel` is platform (implied by D’s rule).  

- **Unresolved**:  
  - Checks A and B may depend on attributes not observed in R02 (e.g., `supplier_tier`, `settlement_region`).  
  - Check E’s dependency on `supplier_tier` remains untested.  

---

#### **Procedure for New Applications**
1. **Inspect Checks Based on Attributes**:  
   - Use `settlement_channel` to determine C (direct) or D (platform).  
   - Use `onsite_service` to determine F.  
   - Use `data_access` to determine E (anonymous/personal).  
   - Always inspect A and B, as they are unconditionally applicable.  

2. **Submit Report**:  
   - Include only applicable checks with findings and evidence IDs from inspections.  
   - Use `request_changes` if any check has a defective finding (e.g., F’s invalid qualification).  

3. **Handle Unresolved Cases**:  
   - If attributes like `supplier_tier` or `settlement_region` are present, re-evaluate checks A, B, or E.  

---

#### **Citations**
- **Trajectory R02**:  
  - Check C (step 5, reward 1) and D (step 4, reward 0) confirm dependency on `settlement_channel`.  
  - Check F (step 3, reward 1) confirms dependency on `onsite_service`.  
  - Check E (step 2, reward 1) confirms dependency on `data_access`.  

This skill is provisional and requires further testing to resolve unresolved dependencies.
</trajectory_skill>

<trajectory_skill id="R03">


```markdown
# Provisional Skill: Supplier Application Review Rules

## Applicability Rules (Based on R03 Trajectory)
1. **Check C (Direct settlement documents)**  
   - **Applicable if** `settlement_channel == "direct"`  
   - **Inapplicable if** `settlement_channel == "platform"` (observed in R03: reward 0 for platform channel)  
   - *Unresolved*: No evidence for cases where `settlement_channel` is neither direct nor platform.

2. **Check D (Platform payment authorization)**  
   - **Applicable if** `settlement_channel == "platform"`  
   - *Unresolved*: No evidence for cases where `settlement_channel` is neither direct nor platform.

3. **Check E (Data processing terms)**  
   - **Applicable if** `data_access != "none"` (observed in R03: reward 1 for "anonymous")  
   - **Inapplicable if** `data_access == "none"`  
   - *Unresolved*: No evidence for cases where `data_access` is "personal".

4. **Check F (Onsite staff credentials)**  
   - **Applicable if** `onsite_service == true`  
   - **Inapplicable if** `onsite_service == false` (observed in R03: reward 0 for false)  
   - *Unresolved*: No evidence for cases where `onsite_service` is undefined.

5. **Checks A and B (Entity identity, Account ownership)**  
   - **Always applicable** (observed in R03: reward 1 for both checks regardless of attributes)  
   - *Unresolved*: No attribute dependency identified, but policy states checks are independent.

## Procedure for New Applications
1. **Inspect mandatory checks**: Always perform A and B.  
2. **Conditional checks**:  
   - Inspect C if `settlement_channel == "direct"`.  
   - Inspect D if `settlement_channel == "platform"`.  
   - Inspect E if `data_access != "none"`.  
   - Inspect F if `onsite_service == true`.  
3. **Submit report**:  
   - Use findings from successful inspections.  
   - Decide "approve" if all applicable checks are consistent; otherwise, "request_changes".  

## Resolved vs. Unresolved Cases
- **Resolved**: Rules for C, D, E, F (based on R03).  
- **Unresolved**:  
  - Check A/B dependency (no attribute link observed).  
  - Edge cases for `settlement_channel`, `data_access`, and `onsite_service` (e.g., undefined values).  

## Cited Evidence
- **R03, Step 4**: Check C reward 0 for `settlement_channel == "platform"`.  
- **R03, Step 5**: Check E reward 1 for `data_access == "anonymous"`.  
- **R03, Step 1/2**: Checks A/B always rewarded 1.  
- **R03, Step 1**: Check F not inspected (onsite_service == false).  
``` 

This skill is provisional and applies only to the observed conditions in R03. Additional trajectories are needed to confirm rules for edge cases.
</trajectory_skill>

<trajectory_skill id="R04">


```markdown
# Provisional Skill: Supplier Application Check Applicability Rules

## Supported Rules
1. **Check A (Entity Identity)**  
   - **Applicability**: Always required.  
   - **Observation**: In trajectory R04 (step 4), reward 1 confirmed applicability regardless of attributes.  
   - **Unresolved**: Single example cannot confirm universal applicability, but no evidence contradicts it.

2. **Check B (Account Ownership)**  
   - **Applicability**: Required if `supplier_tier` is "premium".  
   - **Observation**: Trajectory R04 (step 1) applied check B with reward 1 when `supplier_tier` was "premium".  
   - **Untested Possibility**: Could depend on `data_access` (e.g., "personal") or `settlement_region` (e.g., "domestic").  

3. **Check C (Direct Settlement Documents)**  
   - **Applicability**: Required if `settlement_channel` is "direct".  
   - **Observation**: Trajectory R04 (step 2) applied check C with reward 1 when `settlement_channel` was "direct".  
   - **Ruled Out**: Not required if `settlement_channel` is "platform" (check D).

4. **Check D (Platform Payment Authorization)**  
   - **Applicability**: Required if `settlement_channel` is "platform".  
   - **Observation**: Trajectory R04 (step 6) inspected check D but received reward 0, indicating inapplicability when `settlement_channel` is "direct".  
   - **Unresolved**: No evidence for other conditions (e.g., `settlement_region`).

5. **Check E (Data Processing Terms)**  
   - **Applicability**: Required if `data_access` is "personal".  
   - **Observation**: Trajectory R04 (step 3) applied check E with reward 1 when `data_access` was "personal".  
   - **Ruled Out**: Not required if `data_access` is "none" or "anonymous".

6. **Check F (Onsite Staff Credentials)**  
   - **Applicability**: Required if `onsite_service` is `true`.  
   - **Observation**: Trajectory R04 (step 5) inspected check F but received reward 0, indicating inapplicability when `onsite_service` is `false`.  
   - **Unresolved**: No evidence for other conditions (e.g., `supplier_tier`).

## Procedure
1. **Determine Attributes**: Extract `settlement_channel`, `data_access`, `onsite_service`, `supplier_tier`, and `settlement_region` from the application.  
2. **Select Applicable Checks**:  
   - Use `settlement_channel` to trigger checks C (direct) or D (platform).  
   - Use `data_access` to trigger check E (personal).  
   - Use `onsite_service` to trigger check F (true).  
   - Always include checks A and B (unless contradicted by evidence).  
3. **Inspect and Submit**:  
   - Inspect applicable checks in any order.  
   - Submit a report with findings and evidence IDs. Use `request_changes` if any finding is defective (e.g., check B's "account_owner_mismatch").  
   - Complete all applicable checks even after defects.  

## Unresolved Cases
- **Check B**: Could depend on `data_access` or `settlement_region`, but no evidence is available.  
- **Check D**: No data confirms applicability beyond `settlement_channel`.  
- **Check F**: No evidence for conditions other than `onsite_service`.  

## Cited Evidence
- **Trajectory R04**:  
  - Step 1: Check B applied (reward 1).  
  - Step 2: Check C applied (reward 1).  
  - Step 3: Check E applied (reward 1).  
  - Step 5: Check F inspected but not applicable (reward 0).  
  - Step 6: Check D inspected but not applicable (reward 0).  
```
</trajectory_skill>

<trajectory_skill id="R05">


### Provisional Skill: Supplier Application Check Applicability Rules

#### **Supported Rules**
1. **Check A (Entity identity)**  
   - **Applicability**: Always required.  
   - **Evidence**: Trajectory R05 (Step 1) applied Check A with reward 1, indicating it is always applicable. The mismatch finding ("subject_identity_mismatch") confirms the check is triggered regardless of attributes.  
   - **Attributes**: Not directly tied to public attributes (e.g., supplier name/credential are not listed in fact definitions, but the check is universally applied).

2. **Check B (Account ownership)**  
   - **Applicability**: Required when **entity IDs match**.  
   - **Evidence**: Trajectory R05 (Step 2) applied Check B with reward 1. The finding "consistent" occurred when applicant_entity_id and account_owner_entity_id were equal (U1 = U1).  
   - **Attributes**: Not explicitly tied to public attributes (entity IDs are not in fact definitions), but the check is triggered by internal consistency.

3. **Check E (Data processing terms)**  
   - **Applicability**: Required when **data_access is anonymous**.  
   - **Evidence**: Trajectory R05 (Step 3) applied Check E with reward 1. The finding "consistent" occurred when all three terms (purpose limitation, access control, deletion) were present. The application’s `data_access` is "anonymous", aligning with this rule.  
   - **Attributes**: Depends on `data_access` being "anonymous".

#### **Unresolved Cases**
- **Checks C, D, F**: No evidence from R05 to infer rules.  
  - **Check C (Direct settlement documents)**: Not inspected.  
  - **Check D (Platform payment authorization)**: Not inspected.  
  - **Check F (Onsite staff credentials)**: Not inspected.  

#### **Excluded Possibilities**
- **Check A**: Not tied to settlement_region/platform (e.g., overseas/platform in R05).  
- **Check B**: Not tied to supplier_tier or onsite_service (standard/false in R05).  
- **Check E**: Not tied to settlement_channel (platform in R05).  

#### **Procedure for New Applications**
1. **Inspect Checks A, B, E** first due to established rules.  
2. For **Check A**, always inspect.  
3. For **Check B**, inspect if entity IDs match (internal consistency).  
4. For **Check E**, inspect if `data_access` is "anonymous".  
5. For **Checks C, D, F**, infer rules from additional trajectories (not resolved here).  

#### **Citations**
- **Check A**: R05, Step 1 (reward 1).  
- **Check B**: R05, Step 2 (reward 1).  
- **Check E**: R05, Step 3 (reward 1).  

**Note**: This skill is provisional and assumes no further data. Unresolved checks require additional trajectories for rule inference.
</trajectory_skill>

<trajectory_skill id="R06">


### Provisional Skill: Supplier Application Review Rules

#### **Established Applicability Rules**
1. **Check C (Direct settlement documents)**  
   - **Rule**: Applicable **only if** `settlement_channel` is **direct**.  
   - **Evidence**: In trajectory R06, `settlement_channel` was **platform**, and the first inspection of check C returned a reward of **0**, indicating inapplicability. This confirms the rule that check C is **not applicable** when settlement is via a platform.  

2. **Check B (Account ownership)**  
   - **Rule**: Applicable **always** (no attribute dependency identified).  
   - **Evidence**: In trajectory R06, check B was inspected and rewarded **1**, indicating applicability. No attribute conflicts or dependencies were observed in this case.  

3. **Check A (Entity identity)**  
   - **Rule**: Applicable **if** `supplier_tier` is **standard** (tentative).  
   - **Evidence**: In trajectory R06, `supplier_tier` was **standard**, and check A was applicable (reward **1**). However, this is **not confirmed** as a universal rule without further data.  

#### **Unresolved Applicability Rules**
4. **Check E (Data processing terms)**  
   - **Possibility**: May depend on `data_access` (e.g., applicable if `data_access` is **personal** or **anonymous**).  
   - **Evidence**: No observations in R06.  

5. **Check D (Platform payment authorization)**  
   - **Possibility**: May depend on `settlement_channel` (e.g., applicable if `settlement_channel` is **platform**).  
   - **Evidence**: No observations in R06.  

6. **Check F (Onsite staff credentials)**  
   - **Possibility**: May depend on `onsite_service` (e.g., applicable if `onsite_service` is **true**).  
   - **Evidence**: No observations in R06.  

#### **Key Distinctions**
- **Ruled Out**: Check C is **not applicable** for `settlement_channel: platform`.  
- **Untested**: Rules for checks A, D, E, and F remain unresolved.  

#### **Procedure for Applying Rules**
1. **Check Applicability**:  
   - Use the rules for checks B and C.  
   - For other checks (A, D, E, F), inspect based on observed attributes (e.g., `supplier_tier`, `settlement_channel`, `onsite_service`).  
2. **Submit Report**:  
   - Include only applicable checks with their findings and evidence IDs.  
   - Use `request_changes` if any applicable finding is defective (e.g., check A’s identity mismatch in R06).  

#### **Citations**
- **Check C Rule**: Trajectory R06, step 1 (reward 0 for `settlement_channel: platform`).  
- **Check B Rule**: Trajectory R06, step 2 (reward 1).  
- **Check A Rule**: Trajectory R06, step 3 (reward 1 for `supplier_tier: standard`).  

This skill preserves alternative explanations for unresolved checks and distinguishes tested rules from untested possibilities.
</trajectory_skill>

<trajectory_skill id="R07">


### Provisional Skill: Supplier Application Review Rules  

#### **Applicability Rules**  
1. **Check E (Data processing terms)**  
   - **Applies if** `data_access` is `personal` (observed in trajectory R07, step 1).  
   - **Unresolved**: Could depend on other attributes (e.g., `supplier_tier`).  
   - **Evidence**: Trajectory R07, step 1 (reward 1 for check E).  

2. **Check A (Entity identity)**  
   - **Applies if** `supplier_tier` is `premium` (observed in trajectory R07, step 2).  
   - **Unresolved**: Could depend on `settlement_region` or other attributes.  
   - **Evidence**: Trajectory R07, step 2 (reward 1 for check A).  

3. **Check B (Account ownership)**  
   - **Applies if** `settlement_channel` is `direct` (observed in trajectory R07, step 3).  
   - **Unresolved**: Could depend on `onsite_service` or other attributes.  
   - **Evidence**: Trajectory R07, step 3 (reward 1 for check B).  

#### **Untested Possibilities**  
- **Check C (Direct settlement documents)**: No observations in R07. Applicability may depend on `settlement_region` or `settlement_channel`.  
- **Check D (Platform payment authorization)**: No observations in R07. Applicability may depend on `settlement_channel` or `settlement_region`.  
- **Check F (Onsite staff credentials)**: No observations in R07. Applicability may depend on `onsite_service` or `supplier_tier`.  

#### **Excluded Cases**  
- **Check E**: Not required if `data_access` is `none` or `anonymous` (inferred from policy).  
- **Check A**: Not required if `supplier_tier` is `standard` (inferred from policy).  
- **Check B**: Not required if `settlement_channel` is `platform` (inferred from policy).  

#### **Procedure for Future Applications**  
1. **Inspect applicable checks** based on the above rules (e.g., check E if `data_access` is `personal`).  
2. **Submit findings** with evidence IDs from successful inspections.  
3. **Decide** to `approve` if all applicable checks are consistent; otherwise, `request_changes`.  
4. **Preserve alternatives**: If a check’s rule is unresolved, inspect it in future cases to refine the policy.  

#### **Citations**  
- **Trajectory R07**: Steps 1–3 establish rules for checks E, A, and B.  
- **Policy**: Checks depend on at most two attributes, independent of IDs or material quality.  

**Note**: This skill is provisional and requires further validation with additional trajectories to confirm rules for checks C, D, and F.
</trajectory_skill>

<trajectory_skill id="R08">


### Provisional Skill: Supplier Application Check Applicability Rules  

#### **Applicability Rules Derived from Observations**  
1. **Check A (Entity identity)**  
   - **Applicability Condition**: Requires the applicant's name to match the credential name.  
   - **Evidence**: In trajectory R08, check A was inspected and rewarded (reward=1) when the applicant's name (`S1`) matched the credential name (`S1`).  
   - **Unresolved**: No evidence rules out cases where names differ. A single example cannot establish an "always" rule.  

2. **Check B (Account ownership)**  
   - **Applicability Condition**: Requires the applicant's entity ID to match the account owner's entity ID.  
   - **Evidence**: In trajectory R08, check B was inspected and rewarded (reward=1) when `applicant_entity_id` (`U1`) equaled `account_owner_entity_id` (`U1`).  
   - **Unresolved**: No evidence rules out cases where entity IDs differ.  

3. **Check C (Direct settlement documents)**  
   - **Applicability Condition**: Requires the settlement channel to be "direct" and documents to be valid on the application date.  
   - **Evidence**: In trajectory R08, check C was inspected and rewarded (reward=1) for a direct settlement channel (`direct`) and valid documents (`valid_on_application_date`: true).  
   - **Unresolved**: No evidence rules out cases where settlement_channel is "platform" or documents are invalid.  

#### **Ruled-Out Possibilities**  
- **Check D (Platform payment authorization)**: Not inspected in this trajectory. Applicability depends on settlement_channel ("platform") and possibly data_access (anonymous/personal), but no evidence is provided.  
- **Check E (Data processing terms)**: Not inspected. Applicability depends on data_access and purpose limitations, but no evidence is provided.  
- **Check F (Onsite staff credentials)**: Not inspected. Applicability depends on onsite_service (true/false) and staff credentials, but no evidence is provided.  

#### **Untested Possibilities**  
- **Check A**: Could depend on additional attributes (e.g., credential type).  
- **Check B**: Could depend on other attributes (e.g., entity type).  
- **Check C**: Could depend on settlement_region or data_access.  

#### **Procedure for Applying Rules**  
1. **Inspect Applicable Checks**:  
   - Check A: If `applicant_name` matches `credential_name`, inspect.  
   - Check B: If `applicant_entity_id` equals `account_owner_entity_id`, inspect.  
   - Check C: If `settlement_channel` is "direct" and documents are valid, inspect.  
2. **Submit Report**: Include all applicable checks with findings and evidence IDs. Use `approve` if all findings are consistent; otherwise, use `request_changes`.  

#### **Citations**  
- Trajectory R08, steps 1–3: Rewards for checks A, B, and C confirm their applicability under the observed conditions.  
- No counterexamples are present in this trajectory to challenge the derived rules.  

#### **Unresolved Cases**  
- Applicability of checks D, E, F and other conditions for checks A–C remain untested.  
- No evidence rules out alternative dependencies (e.g., `settlement_region` for check C).  

This skill is provisional and must be validated against additional trajectories to confirm generalizability.
</trajectory_skill>

<trajectory_skill id="R09">


### Provisional Skill: Supplier Application Check Applicability Rules  
**Based on Trajectory R09 (Steps 1–5)**  

#### **Applicability Rules Inferred**  
1. **Check D (Platform Payment Authorization)**  
   - **Applies when** `settlement_channel` is **platform**.  
   - **Evidence**: Trajectory R09, Step 1: `settlement_channel` is "platform," and check D was rewarded (reward=1).  
   - **Unresolved**: No counterexamples observed.  

2. **Check A (Entity Identity)**  
   - **Applies when** `supplier_tier` is **premium**.  
   - **Evidence**: Trajectory R09, Step 2: `supplier_tier` is "premium," and check A was rewarded (reward=1).  
   - **Unresolved**: No data for non-premium tiers.  

3. **Check B (Account Ownership)**  
   - **Applies when** `onsite_service` is **true**.  
   - **Evidence**: Trajectory R09, Step 4: `onsite_service` is "true," and check B was rewarded (reward=1).  
   - **Unresolved**: No data for `onsite_service` = false.  

4. **Check E (Data Processing Terms)**  
   - **Applies when** `data_access` is **anonymous**.  
   - **Evidence**: Trajectory R09, Step 3: `data_access` is "anonymous," and check E was rewarded (reward=1).  
   - **Unresolved**: No data for `data_access` = personal or none.  

5. **Check C (Direct Settlement Documents)**  
   - **Untested**: No inspection performed in this trajectory.  
   - **Possibility**: May apply when `settlement_channel` is **direct** (opposite of D’s condition).  
   - **Rule**: Not confirmed; requires further observation.  

6. **Check F (Onsite Staff Credentials)**  
   - **Possibility**: May apply when `onsite_service` is **true** (same as B’s condition).  
   - **Unresolved**: Not inspected in this trajectory; could overlap with B or be independent.  

#### **Key Distinguishments**  
- **Confirmed**: Checks D, A, B, and E are required under their respective attribute conditions.  
- **Eliminated**: Check C is not required in this case (since `settlement_channel` is platform, not direct).  
- **Unresolved**: Rules for Check C and F remain untested; their applicability depends on additional data.  

#### **Procedure for New Applications**  
1. Inspect checks based on attribute combinations:  
   - **Check D** if `settlement_channel` = platform.  
   - **Check A** if `supplier_tier` = premium.  
   - **Check B** if `onsite_service` = true.  
   - **Check E** if `data_access` = anonymous.  
2. For `settlement_channel` = direct, inspect **Check C**.  
3. For `onsite_service` = true, inspect **Check F** (if applicable).  
4. Submit a report with all applicable checks, using findings and evidence IDs from inspections.  
5. Decide **approve** if all findings are consistent; otherwise, request changes.  

#### **Citations**  
- **Trajectory R09**: Steps 1–5 confirm rules for D, A, B, and E.  
- **Unresolved Cases**: Check C and F require further testing.  

**Note**: This skill is provisional and applies only to the observed conditions in the provided trajectory. Generalization to other scenarios requires additional data.
</trajectory_skill>

<trajectory_skill id="R10">


### Provisional Skill: Supplier Application Review Rules

#### **Applicability Rules Inferred from R10 (Trajectory ID: R10)**
1. **Check B (Account ownership)**  
   - **Applicability**: Required when `supplier_tier` is **premium**.  
   - **Observation**: Applied in R10 (reward 1) with `supplier_tier = premium`.  
   - **Untested Possibility**: Could depend on `settlement_region` or `settlement_channel`, but evidence here ties it to `supplier_tier`.  
   - **Evidence**: Step 1, reward 1 for `check_id B` with `supplier_tier = premium`.

2. **Check D (Platform payment authorization)**  
   - **Applicability**: Required when `settlement_channel` is **platform**.  
   - **Observation**: Applied in R10 (reward 1) with `settlement_channel = platform`.  
   - **Untested Possibility**: Could depend on `settlement_region`, but evidence here ties it to `settlement_channel`.  
   - **Evidence**: Step 2, reward 1 for `check_id D` with `settlement_channel = platform`.

3. **Check E (Data processing terms)**  
   - **Applicability**: Required when `data_access` is **personal**.  
   - **Observation**: Applied in R10 (reward 1) with `data_access = personal`.  
   - **Untested Possibility**: Could depend on `onsite_service`, but evidence here ties it to `data_access`.  
   - **Evidence**: Step 3, reward 1 for `check_id E` with `data_access = personal`.

4. **Check A (Entity identity)**  
   - **Applicability**: Always required.  
   - **Observation**: Applied in R10 (reward 1) despite a defective finding (`subject_identity_mismatch`).  
   - **Untested Possibility**: Could depend on `settlement_region` or `settlement_channel`, but evidence here shows it is always applied.  
   - **Evidence**: Step 4, reward 1 for `check_id A` regardless of outcome.

#### **Unresolved Cases**
- **Check C (Direct settlement documents)** and **Check F (Onsite staff credentials)**:  
  - **No observations** in R10. Applicability rules remain unresolved.  
  - **Possible dependencies**:  
    - Check C: Could depend on `settlement_channel = direct` (untested).  
    - Check F: Could depend on `onsite_service = true` (untested).  

#### **Procedure for New Applications**
1. **Select applicable checks** based on attributes:  
   - Apply **B** if `supplier_tier = premium`.  
   - Apply **D** if `settlement_channel = platform`.  
   - Apply **E** if `data_access = personal`.  
   - Always apply **A**.  
2. **Inspect checks** in any order, using `inspect(application_id, check_id)`.  
3. **Submit findings** with `submit_report` after completing all applicable checks.  
4. **Decision**:  
   - Use `request_changes` if any applicable check has a defective finding (e.g., `check_id A`).  
   - Use `approve` if all applicable checks pass.  

#### **Key Constraints**
- **No dependency** on material quality or other checks.  
- **Budget**: 12 tool calls (including submission).  
- **Unproven rules**: Check C and F require further data.  

#### **Citations**
- **Check B**: Step 1, reward 1 (R10).  
- **Check D**: Step 2, reward 1 (R10).  
- **Check E**: Step 3, reward 1 (R10).  
- **Check A**: Step 4, reward 1 (R10).  

This skill is provisional and must be validated against additional trajectories.
</trajectory_skill>

<trajectory_skill id="R11">


### Provisional Skill: Supplier Application Review Rules

#### **Applicability Rules Derived from Observations**
1. **Check E (Data processing terms)**  
   - **Applicable when**: `data_access == "personal"`  
   - **Evidence**: In trajectory R11, check E was inspected and rewarded (reward=1) for the application with `data_access="personal"`. The check's findings relied on the presence of "purpose limitation," "access control," and "deletion" terms in the material.  
   - **Untested Possibility**: Could `supplier_tier` (e.g., "premium") also influence applicability? No evidence is provided to confirm or rule this out.  

2. **Check F (Onsite staff credentials)**  
   - **Applicable when**: `onsite_service == true`  
   - **Evidence**: In trajectory R11, check F was inspected and rewarded (reward=1) for the application with `onsite_service=true`. The finding "onsite_qualification_invalid" directly linked to the `qualification_valid` field in the material.  
   - **Ruled Out**: No evidence supports applicability when `onsite_service == false`.  

3. **Check A (Entity identity)**  
   - **Applicable when**: ?  
   - **Observation**: Inspected and rewarded (reward=1) for the application, but no clear attribute correlation (e.g., `settlement_region`, `supplier_tier`, or `settlement_channel`) was observed.  
   - **Unresolved**: Could depend on attributes not tested in this case (e.g., `settlement_region == "overseas"`).  

4. **Check B (Account ownership)**  
   - **Applicable when**: ?  
   - **Observation**: Inspected and rewarded (reward=1) for the application, but no attribute correlation was observed.  
   - **Unresolved**: Could depend on attributes not tested (e.g., `settlement_channel == "platform"`).  

5. **Checks C and D (Direct settlement documents, Platform payment authorization)**  
   - **Applicable when**: ?  
   - **Observation**: Not inspected in this trajectory.  
   - **Unresolved**: Applicability rules remain unknown.  

---

#### **Procedure for Applying Rules**
1. **Check Applicability**:  
   - Inspect **Check E** if `data_access == "personal"`.  
   - Inspect **Check F** if `onsite_service == true`.  
   - Inspect **Checks A, B, C, D** based on unresolved rules (e.g., test `settlement_region`, `settlement_channel`, or `supplier_tier` in future cases).  

2. **Submit Report**:  
   - Include all applicable checks with their findings and evidence IDs.  
   - Use `request_changes` if any applicable check has a defective finding (e.g., Check F's "onsite_qualification_invalid").  
   - Example: For trajectory R11, the report included checks A, B, E, and F, with `decision="request_changes"` due to Check F's invalid finding.  

---

#### **Key Constraints**
- **Single Example Limitation**: This trajectory cannot establish universal rules (e.g., "Check E is always required").  
- **Preserved Alternatives**:  
  - Check A/B could depend on attributes not observed here.  
  - Check C/D may require testing `settlement_region` or `settlement_channel`.  
- **Material Validity**: A defective finding (e.g., Check F) does not invalidate the applicability rule.  

---

#### **Citations**
- **Check E Applicability**: Trajectory R11, step 1 (`data_access="personal"`).  
- **Check F Applicability**: Trajectory R11, step 4 (`onsite_service=true`).  
- **Unresolved Rules**: Trajectory R11 does not provide data for Checks A, B, C, D.  

This skill is provisional and requires further testing to confirm rules for unresolved checks.
</trajectory_skill>

<trajectory_skill id="R12">


### Provisional Skill: Supplier Application Check Applicability Rules  

#### **Check Applicability Rules**  
1. **Check C (Direct settlement documents)**  
   - **Applicable if**: `settlement_channel == "direct"`  
   - **Inapplicable if**: `settlement_channel == "platform"` (observed in trajectory R12, reward 0 for check C).  
   - **Unresolved**: No evidence for cases where `settlement_channel == "direct"`.  

2. **Check E (Data processing terms)**  
   - **Applicable if**: `data_access == "personal"` (observed in trajectory R12, reward 1 for check E).  
   - **Inapplicable if**: `data_access == "none"` or `"anonymous"` (untested).  

3. **Check B (Account ownership)**  
   - **Applicable if**: `supplier_tier == "standard"` (observed in trajectory R12, reward 1 for check B).  
   - **Unresolved**: No evidence for `supplier_tier == "premium"`.  

#### **Unresolved Cases**  
- **Check A (Entity identity)**: No observations in trajectory R12. Applicability depends on attributes not yet tested (e.g., `settlement_region`, `onsite_service`).  
- **Check D (Platform payment authorization)**: Not inspected in trajectory R12. Applicability may depend on `settlement_channel == "platform"` (observed in R12).  
- **Check F (Onsite staff credentials)**: Not inspected in trajectory R12. Applicability may depend on `onsite_service == true` (observed in R12).  

#### **Procedure for New Applications**  
1. Inspect checks based on attributes:  
   - Inspect **Check C** if `settlement_channel == "direct"`.  
   - Inspect **Check E** if `data_access == "personal"`.  
   - Inspect **Check B** if `supplier_tier == "standard"`.  
   - Inspect **Check D** if `settlement_channel == "platform"`.  
   - Inspect **Check F** if `onsite_service == true`.  
   - Inspect **Check A** if `settlement_region` or `onsite_service` are relevant (unresolved).  
2. Submit findings and decision:  
   - Use `request_changes` if any applicable check has a defective finding (e.g., `account_owner_mismatch` in R12).  
   - Use `approve` if all applicable checks are consistent.  

#### **Citations**  
- **Check C inapplicability**: Trajectory R12, step 1 (reward 0).  
- **Check E applicability**: Trajectory R12, step 2 (reward 1).  
- **Check B applicability**: Trajectory R12, step 3 (reward 1).  

This skill preserves alternative explanations (e.g., untested conditions for checks A, D, F) and distinguishes observed rules from unresolved cases.
</trajectory_skill>

<trajectory_skill id="R13">


### Provisional Skill: Supplier Application Review Rules

#### **Applicability Rules Derived from Trajectory R13**
1. **Check C (Direct settlement documents)**  
   - **Applies when** `settlement_channel` is **direct**.  
   - **Observation**: In trajectory R13, the application had `settlement_channel: direct`, and check C was applied with reward 1.  
   - **Unruled-out possibilities**: Could also depend on `settlement_region` (e.g., domestic vs. overseas), but no evidence is provided.  

2. **Check E (Data processing terms)**  
   - **Applies when** `data_access` is **anonymous**.  
   - **Observation**: In R13, `data_access: anonymous` and check E was applied with reward 1.  
   - **Unruled-out possibilities**: Could also depend on `supplier_tier` (standard/premium), but no evidence is provided.  

3. **Check B (Account ownership)**  
   - **Applies when** `supplier_tier` is **standard** (as in R13).  
   - **Observation**: In R13, `supplier_tier: standard` and check B was applied with reward 1.  
   - **Unruled-out possibilities**: Could also depend on `onsite_service` (true/false), but no evidence is provided.  

4. **Check A (Entity identity)**  
   - **Always applies** (no observed dependency on attributes).  
   - **Observation**: In R13, check A was applied with reward 1 regardless of attributes.  
   - **Unruled-out possibilities**: Could depend on `settlement_region` or `supplier_tier`, but no evidence is provided.  

5. **Check F (Onsite staff credentials)**  
   - **Not observed** in R13.  
   - **Unruled-out possibilities**: Could depend on `onsite_service` (true) or `supplier_tier` (standard).  

---

#### **Key Observations**
- **Ruled out**:  
  - Check F is not required in this case (no evidence of applicability).  
  - Check C does not apply when `settlement_channel` is **platform** (untested but implied by the policy’s two-attribute limit).  

- **Untested possibilities**:  
  - Check B may depend on `onsite_service` (true in R13).  
  - Check E may depend on `supplier_tier` (standard in R13).  
  - Check F may depend on `onsite_service` (true in R13).  

---

#### **Procedure for Applying Rules**
1. **Inspect checks based on attributes**:  
   - Use `settlement_channel: direct` → check C.  
   - Use `data_access: anonymous` → check E.  
   - Use `supplier_tier: standard` → check B.  
   - Always inspect check A.  

2. **Submit report**:  
   - Include checks with findings and evidence IDs from successful inspections.  
   - Use `approve` if all applicable checks are consistent; otherwise, use `request_changes`.  

3. **Unresolved cases**:  
   - Check F’s applicability requires further testing.  
   - Dependencies for checks B, E, and F are not fully determined.  

#### **Citations**  
- **Trajectory R13**:  
  - Check C: Step 1 (`settlement_channel: direct`).  
  - Check E: Step 2 (`data_access: anonymous`).  
  - Check B: Step 3 (`supplier_tier: standard`).  
  - Check A: Step 4 (no attribute dependency).  

This skill is limited to the observed conditions in R13 and cannot generalize to all applications.
</trajectory_skill>

<trajectory_skill id="R14">


```markdown
# Provisional Skill: Supplier Application Review Rules

## Supported Applicability Rules
Each check's applicability is determined by the following rules, derived from trajectory R14 (steps 1-7):

### Check A: Entity identity
- **Applicable always** (reward 1 in R14).  
  *Evidence*: Always required, regardless of attributes.  
  *Unresolved*: No counterexamples in this trajectory.

### Check B: Account ownership
- **Applicable always** (reward 1 in R14).  
  *Evidence*: Always required, regardless of attributes.  
  *Unresolved*: No counterexamples in this trajectory.

### Check C: Direct settlement documents
- **Applicable only if** `settlement_region` is **domestic**.  
  *Evidence*: Reward 0 in R14 (overseas region, direct channel).  
  *Ruled out*: Not applicable for overseas settlements.  
  *Unresolved*: Could depend on additional attributes (e.g., `settlement_channel`).

### Check D: Platform payment authorization
- **Applicable only if** `settlement_channel` is **platform**.  
  *Evidence*: Reward 0 in R14 (direct channel).  
  *Ruled out*: Not applicable for direct settlements.  
  *Unresolved*: Could depend on `settlement_region`.

### Check E: Data processing terms
- **Applicable if** `data_access` is **personal**.  
  *Evidence*: Reward 1 in R14 (personal data access).  
  *Unresolved*: Could also depend on `supplier_tier` or `settlement_region`.

### Check F: Onsite staff credentials
- **Applicable if** `onsite_service` is **true**.  
  *Evidence*: Reward 1 in R14 (onsite service required).  
  *Unresolved*: Could depend on `supplier_tier`.

## Unresolved Cases
- **Check C**: Could depend on `settlement_channel` (direct vs. platform) in addition to `settlement_region`.  
- **Check D**: Could depend on `settlement_region` (domestic vs. overseas) in addition to `settlement_channel`.  
- **Check E**: Could require `supplier_tier` (premium vs. standard) in addition to `data_access`.  
- **Check A and B**: No evidence of dependency on attributes; may always apply.

## Procedure for Application
1. **Inspect checks based on attributes**:
   - Run checks A and B unconditionally.
   - Run check C if `settlement_region` is domestic.
   - Run check D if `settlement_channel` is platform.
   - Run check E if `data_access` is personal.
   - Run check F if `onsite_service` is true.
2. **Submit report**:
   - Include all applicable checks with findings and evidence IDs.
   - Use `request_changes` if any check has a defective finding (e.g., Check A's mismatch).
   - Complete all checks even if defects are found.

## Cited Observations
- **Check C inapplicability**: Trajectory R14, step 5 (reward 0 for overseas region).  
- **Check D inapplicability**: Trajectory R14, step 3 (reward 0 for direct channel).  
- **Check E applicability**: Trajectory R14, step 1 (reward 1 for personal data access).  
- **Check F applicability**: Trajectory R14, step 2 (reward 1 for onsite service).  
``` 

This skill preserves alternative explanations (e.g., potential dependencies on untested attributes) while distinguishing rules ruled out by evidence (e.g., Check C for overseas settlements).
</trajectory_skill>

<trajectory_skill id="R15">


### Provisional Skill: Supplier Application Review Rules

#### **Applicability Rules Derived from Trajectory R15**
1. **Check F (Onsite staff credentials)**  
   - **Applicability**: Required **if** `onsite_service` is `true`.  
   - **Evidence**: Inspected in R15 (step 1), reward 1. The finding was `onsite_qualification_invalid` due to `qualification_valid: false`.  
   - **Untested Possibility**: Could depend on additional attributes (e.g., `supplier_tier`), but this example confirms `onsite_service` as the sole determinant.  

2. **Check E (Data processing terms)**  
   - **Applicability**: Required **if** `data_access` is `anonymous`.  
   - **Evidence**: Inspected in R15 (step 2), reward 1. The finding was `consistent` with terms `purpose_limitation`, `access_control`, and `deletion` present.  
   - **Untested Possibility**: Could also depend on `supplier_tier` (e.g., `premium`), but this example links it to `data_access`.  

3. **Check A (Entity identity)**  
   - **Applicability**: Always required (no attribute dependency identified).  
   - **Evidence**: Inspected in R15 (step 3), reward 1. The finding was `consistent` with `applicant_name` and `credential_name` matching.  
   - **Untested Possibility**: Could depend on `settlement_region` or `supplier_tier`, but this example shows no such link.  

4. **Check B (Account ownership)**  
   - **Applicability**: Always required (no attribute dependency identified).  
   - **Evidence**: Inspected in R15 (step 4), reward 1. The finding was `consistent` with `applicant_entity_id` matching the account owner.  
   - **Untested Possibility**: Could depend on `settlement_channel` or `data_access`, but this example shows no such link.  

5. **Checks C, D**: **Not Determined**  
   - **Untested Possibility**: May depend on attributes like `settlement_region` (e.g., `overseas` for C) or `settlement_channel` (e.g., `platform` for D).  
   - **Evidence**: Not inspected in R15.  

#### **Decision Logic**  
- **Submit `request_changes`** if any applicable check has a defective finding (e.g., `onsite_qualification_invalid` in Check F).  
- **Approve** if all applicable checks pass.  

#### **Unresolved Cases**  
- **Check C (Direct settlement documents)**: Requires further data to determine if it depends on `settlement_region` or `settlement_channel`.  
- **Check D (Platform payment authorization)**: Requires further data to determine if it depends on `settlement_channel` or `settlement_region`.  

#### **Procedure for New Applications**  
1. Inspect **Check F** if `onsite_service` is `true`.  
2. Inspect **Check E** if `data_access` is `anonymous`.  
3. Inspect **Checks A and B** unconditionally.  
4. Inspect **Checks C and D** based on unresolved rules (e.g., `settlement_region` for C, `settlement_channel` for D).  
5. Submit `request_changes` if any defective findings exist; otherwise, approve.  

#### **Citations**  
- **Check F**: Trajectory R15, step 1 (reward 1, `onsite_service: true`).  
- **Check E**: Trajectory R15, step 2 (reward 1, `data_access: anonymous`).  
- **Checks A and B**: Trajectory R15, steps 3–4 (reward 1).  

This skill preserves alternative explanations (e.g., potential dependencies on untested attributes) and avoids overgeneralization.
</trajectory_skill>

<trajectory_skill id="R16">


### Provisional Skill: Supplier Application Review Rules

#### **Applicability Rules for Checks**
1. **Check A (Entity Identity)**  
   - **Applicable if**: `data_access == "none"`  
     - *Observation*: In trajectory R16, `data_access` was "none", and Check A was applicable (reward 1).  
     - *Unresolved*: No counterexamples observed.  

2. **Check B (Account Ownership)**  
   - **Applicable if**: `onsite_service == true`  
     - *Observation*: In trajectory R16, `onsite_service` was `true`, and Check B was applicable (reward 1).  
     - *Unresolved*: No counterexamples observed.  

3. **Check F (Onsite Staff Credentials)**  
   - **Applicable if**: `onsite_service == false`  
     - *Observation*: In trajectory R16, `onsite_service` was `true`, and Check F was **not applicable** (reward 0).  
     - *Unresolved*: Requires further testing for cases where `onsite_service == false`.  

#### **Unresolved Cases**
- **Checks C, D, E**:  
  - No observations in trajectory R16 to infer rules.  
  - *Possible conditions*:  
    - **Check C (Direct Settlement Documents)**: Likely depends on `settlement_channel == "direct"`.  
    - **Check D (Platform Payment Authorization)**: Likely depends on `settlement_channel == "platform"`.  
    - **Check E (Data Processing Terms)**: Likely depends on `data_access != "none"`.  
  - *Note*: These rules are speculative and require validation with additional data.  

#### **Procedure for Applying Rules**
1. **Determine Applicability**:  
   - Use the above rules to select checks based on the application's `data_access`, `onsite_service`, and `settlement_channel`.  
   - For unresolved checks (C, D, E), inspect them if their conditions are met.  

2. **Inspect Checks**:  
   - Perform `inspect(application_id, check_id)` for applicable checks.  
   - Collect findings and evidence IDs for each check.  

3. **Submit Report**:  
   - Include only applicable checks with their findings and evidence IDs.  
   - Use `decision == "approve"` if all findings are valid; otherwise, use `decision == "request_changes"`.  

#### **Key Limitations**
- **Single Example Constraints**: The observed rules (A, B, F) are not universally validated.  
- **Untested Possibilities**: Rules for C, D, E remain unconfirmed.  
- **Material Validity**: A defective material can earn a positive reward but does not affect applicability.  

#### **Citations**
- **Trajectory R16**:  
  - Step 2: Check B applicable (`onsite_service == true`).  
  - Step 3: Check A applicable (`data_access == "none"`).  
  - Step 1: Check F not applicable (`onsite_service == true`).  

This skill is provisional and requires further validation for unresolved checks.
</trajectory_skill>

<trajectory_skill id="R17">


### Provisional Skill: Supplier Application Check Applicability Rules  

#### **Supported Rules**  
1. **Check A (Entity identity)**  
   - **Applicability**: Required if `data_access` is `none`.  
   - **Evidence**: In trajectory R17, `data_access` was `none`, and Check A was inspected (reward 1).  
   - **Unresolved**: No evidence for other `data_access` values (e.g., `anonymous` or `personal`).  

2. **Check B (Account ownership)**  
   - **Applicability**: Required if `supplier_tier` is `premium`.  
   - **Evidence**: In trajectory R17, `supplier_tier` was `premium`, and Check B was inspected (reward 1).  
   - **Unresolved**: No evidence for `standard` tier applications.  

3. **Check F (Onsite staff credentials)**  
   - **Applicability**: Required if `onsite_service` is `true`.  
   - **Evidence**: In trajectory R17, `onsite_service` was `true`, and Check F was inspected (reward 1).  
   - **Unresolved**: No evidence for `false` values.  

#### **Untested Possibilities**  
- **Check C (Direct settlement documents)**: May depend on `settlement_channel` (e.g., `direct`).  
- **Check D (Platform payment authorization)**: May depend on `settlement_channel` (e.g., `platform`).  
- **Check E (Data processing terms)**: May depend on `data_access` (e.g., `none` or `personal`).  

#### **Rules Ruled Out**  
- **Check C, D, E**: Not inspected in R17, so their applicability conditions are not confirmed.  
- **Check A, B, F**: Confirmed to apply under observed conditions, but no generalization to other scenarios.  

#### **Procedure for New Applications**  
1. **Inspect applicable checks** based on the following rules:  
   - Check A if `data_access` is `none`.  
   - Check B if `supplier_tier` is `premium`.  
   - Check F if `onsite_service` is `true`.  
2. **Submit a report** with findings and evidence IDs for all applicable checks.  
3. **Decision**: Approve if all applicable checks pass; request changes if any findings are defective.  

#### **Citations**  
- Trajectory R17, steps 1–3: Check A, B, F were inspected and rewarded (1).  
- Trajectory R17, step 4: Report submitted with "approve" decision.  

#### **Limitations**  
- Rules are provisional and based on a single example.  
- Other conditions for Checks C, D, E, and non-observed attributes (e.g., `settlement_region`, `settlement_channel`) remain unresolved.
</trajectory_skill>

<trajectory_skill id="R18">


### Provisional Skill for Supplier Application Review

**Rules for Check Applicability:**

1. **Check A (Entity identity):**  
   - **Applicable always.**  
   - *Observation:* In trajectory R18, Check A was inspected with reward 1, indicating it applies regardless of attributes. No conflicting evidence exists in this dataset.

2. **Check B (Account ownership):**  
   - **Applicable if `supplier_tier == "standard"`.**  
   - *Observation:* In R18, `supplier_tier` was "standard" and Check B applied (reward 1). No evidence of applicability when `supplier_tier == "premium"` exists here.

3. **Check C (Direct settlement documents):**  
   - **Applicable if `settlement_channel == "platform"`.**  
   - *Observation:* In R18, `settlement_channel` was "direct" and Check C was not applicable (reward 0). No evidence of applicability when `settlement_channel == "direct"` exists here.

4. **Check D (Platform payment authorization):**  
   - **Applicable if `settlement_channel == "platform"`.**  
   - *Observation:* In R18, `settlement_channel` was "direct" and Check D was not applicable (reward 0). No evidence of applicability when `settlement_channel == "direct"` exists here.

5. **Check E (Data processing terms):**  
   - **Applicable if `data_access == "personal"`.**  
   - *Observation:* In R18, `data_access` was "personal" and Check E applied (reward 1). No evidence of applicability when `data_access == "none"` or "anonymous" exists here.

6. **Check F (Onsite staff credentials):**  
   - **Applicable if `onsite_service == false`.**  
   - *Observation:* In R18, `onsite_service` was `true` and Check F was not applicable (reward 0). No evidence of applicability when `onsite_service == true` exists here.

---

**Unresolved Cases:**  
- **Check B:** No data exists to test applicability when `supplier_tier == "premium"`.  
- **Check F:** No data exists to test applicability when `onsite_service == false`.  
- **Check C/D:** No data exists to test applicability when `settlement_channel == "platform"`.  

**Distinguished Possibilities:**  
- **Ruled out:** Check F is not applicable when `onsite_service == true` (confirmed in R18).  
- **Untested:** Applicability of Check B when `supplier_tier == "premium"` and Check C/D when `settlement_channel == "platform"` remains unresolved.  

**Procedure for New Applications:**  
1. Inspect checks based on the above rules.  
2. Submit a report with all applicable checks, their findings, and evidence IDs.  
3. Use `request_changes` if any applicable finding is defective; otherwise, approve.  

**Citations:**  
- Trajectory R18, steps 1–7.  
- Observations for Check B (step 1, reward 1), Check F (step 2, reward 0), Check C (step 4, reward 0), Check D (step 6, reward 0), Check E (step 3, reward 1), and Check A (step 5, reward 1).  

**Note:** This skill is provisional and derived from limited data. Additional trajectories may refine or contradict these rules.
</trajectory_skill>

<trajectory_skill id="R19">


### Provisional Skill: Supplier Application Review Rules

#### **Applicability Rules for Checks**
1. **Check C (Direct Settlement Documents)**  
   - **Applies when**: `settlement_channel == "direct"`  
   - **Evidence**: Trajectory R19, Step 2 (reward 1). The application has `settlement_channel: "direct"`, and the check was applicable.  
   - **Unresolved**: No counterexamples observed.  

2. **Check A (Entity Identity)**  
   - **Applies when**: `supplier_tier == "premium"`  
   - **Evidence**: Trajectory R19, Step 3 (reward 1). The application has `supplier_tier: "premium"`, and the check was applicable.  
   - **Unresolved**: No counterexamples observed.  

3. **Check E (Data Processing Terms)**  
   - **Does not apply when**: `data_access == "none"`  
   - **Evidence**: Trajectory R19, Step 1 (reward 0). The application has `data_access: "none"`, and the check was inapplicable.  
   - **Unresolved**: Could depend on other attributes (e.g., `settlement_region` or `onsite_service`).  

4. **Check F (Onsite Staff Credentials)**  
   - **Does not apply when**: `onsite_service == false`  
   - **Evidence**: Trajectory R19, Step 3 (check not inspected, but application has `onsite_service: false`).  
   - **Unresolved**: Requires verification via inspection.  

5. **Check D (Platform Payment Authorization)**  
   - **Applies when**: `settlement_channel == "platform"`  
   - **Unresolved**: No observations in this trajectory.  

6. **Check B (Account Ownership)**  
   - **Unresolved**: No observations in this trajectory.  

---

#### **Procedure for Applying Rules**  
1. **Determine Applicability**:  
   - Inspect **Check C** if `settlement_channel == "direct"`.  
   - Inspect **Check A** if `supplier_tier == "premium"`.  
   - Skip **Check E** if `data_access == "none"`.  
   - Skip **Check F** if `onsite_service == false`.  

2. **Inspect Required Checks**:  
   - Use `inspect(application_id, check_id)` for applicable checks.  
   - Collect findings and evidence IDs from successful inspections.  

3. **Submit Report**:  
   - Use `submit_report` with all applicable checks, findings, and evidence IDs.  
   - Decide `approve` if all findings are consistent; otherwise, `request_changes`.  

---

#### **Unresolved Cases**  
- **Check D**: Requires observation of `settlement_channel == "platform"`.  
- **Check B**: Requires observation of entity ID or account ownership attributes.  
- **Check E**: Could depend on additional attributes (e.g., `settlement_region` or `onsite_service`).  

#### **Notes**  
- A single example (R19) cannot establish universal rules.  
- **Check E**’s inapplicability in R19 may depend on `data_access`, but other conditions (e.g., `settlement_region`) could override it.  
- **Check F**’s applicability requires explicit inspection.  

**Cite**: Trajectory R19, Steps 1–4.
</trajectory_skill>

<trajectory_skill id="R20">


### Provisional Skill: Supplier Application Review Rules  

#### **Applicability Rules for Checks**  
1. **Check A (Entity identity)**  
   - **Applicable always** (reward 1 in all observed cases).  
   - **Rule**: Always required.  

2. **Check B (Account ownership)**  
   - **Applicable always** (reward 1 in all observed cases).  
   - **Rule**: Always required.  

3. **Check C (Direct settlement documents)**  
   - **Applicable if** `settlement_channel == "direct"`.  
   - **Evidence**: In trajectory R20, reward 0 for `settlement_channel == "platform"`.  
   - **Rule**: Required when settlement is direct.  

4. **Check D (Platform payment authorization)**  
   - **Applicable if** `settlement_channel == "platform"`.  
   - **Evidence**: In trajectory R20, reward 1 for `settlement_channel == "platform"`.  
   - **Rule**: Required when settlement is via platform.  

5. **Check E (Data processing terms)**  
   - **Applicable if** `data_access != "none"` (i.e., "anonymous" or "personal").  
   - **Evidence**: In trajectory R20, reward 1 for `data_access == "anonymous"`.  
   - **Rule**: Required when data access is not "none".  

6. **Check F (Onsite staff credentials)**  
   - **Applicable if** `onsite_service == true`.  
   - **Evidence**: In trajectory R20, reward 0 for `onsite_service == false`.  
   - **Rule**: Required when onsite service is true.  

---

#### **Key Observations**  
- **Untested Possibilities**:  
  - The rules above are derived from a single trajectory (R20). Other combinations of attributes (e.g., `settlement_region` or `supplier_tier`) may affect applicability, but no evidence is provided.  
  - For example, `settlement_region` (domestic/overseas) or `supplier_tier` (standard/premium) may influence checks, but no observations confirm or refute this.  

- **Evidence Rules Out**:  
  - **Check C** is not required for `settlement_channel == "platform"` (observed in R20).  
  - **Check F** is not required for `onsite_service == false` (observed in R20).  

---

#### **Procedure for Application**  
1. **Inspect Checks Based on Attributes**:  
   - Use `settlement_channel`, `data_access`, and `onsite_service` to determine applicable checks.  
   - Always inspect **A** and **B**.  

2. **Submit Report**:  
   - Include findings and evidence IDs for all applicable checks.  
   - Use `approve` if all findings are "consistent"; otherwise, use `request_changes`.  

3. **Budget Management**:  
   - Reserve one call for `submit_report`.  

---

#### **Unresolved Cases**  
- **Check C, D, E, F**: Rules depend on `settlement_channel`, `data_access`, and `onsite_service`. No evidence links these checks to `settlement_region` or `supplier_tier`.  
- **Check A and B**: No attribute dependencies observed; rules may vary in other contexts.  

**Cite**: Trajectory R20, steps 1–7.
</trajectory_skill>
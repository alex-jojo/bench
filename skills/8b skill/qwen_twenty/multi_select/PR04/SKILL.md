<trajectory_skill id="R01">


### Provisional Skill: Supplier Application Check Applicability Rules

#### **Applicability Rules Derived from Observations**
1. **Check C (Direct settlement documents)**  
   - **Applicable** if `settlement_channel` is **direct**.  
   - **Evidence**: In trajectory R01, `settlement_channel` was "direct," and check C was rewarded (reward=1).  
   - **Untested Possibility**: Could depend on `settlement_region` (e.g., overseas vs. domestic), but no evidence in this case.  

2. **Check E (Data processing terms)**  
   - **Applicable** if `data_access` is **personal**.  
   - **Evidence**: In trajectory R01, `data_access` was "personal," and check E was rewarded (reward=1).  
   - **Untested Possibility**: Could also depend on `supplier_tier`, but no evidence here.  

3. **Check B (Account ownership)**  
   - **Applicable** if `supplier_tier` is **premium**.  
   - **Evidence**: In trajectory R01, `supplier_tier` was "premium," and check B was rewarded (reward=1).  
   - **Untested Possibility**: Could depend on `settlement_region` or `onsite_service`, but no evidence here.  

4. **Check D (Platform payment authorization)**  
   - **Inapplicable** if `settlement_channel` is **direct**.  
   - **Evidence**: In trajectory R01, `settlement_channel` was "direct," and check D was unrewarded (reward=0).  
   - **Untested Possibility**: Could depend on `settlement_region`, but no evidence here.  

5. **Check F (Onsite staff credentials)**  
   - **Inapplicable** if `onsite_service` is **false**.  
   - **Evidence**: In trajectory R01, `onsite_service` was "false," and check F was unrewarded (reward=0).  
   - **Untested Possibility**: Could depend on `supplier_tier`, but no evidence here.  

6. **Check A (Entity identity)**  
   - **Applicable** in this case, but **no clear attribute dependency** is observed.  
   - **Evidence**: In trajectory R01, check A was rewarded (reward=1), but its applicability does not align with the listed attributes.  
   - **Untested Possibility**: Could depend on `supplier_name` or `credential` attributes not explicitly mapped.  

---

#### **Key Observations**
- **Confirmed Rules**:  
  - Checks C, E, and B are applicable based on `settlement_channel`, `data_access`, and `supplier_tier`, respectively.  
  - Checks D and F are inapplicable when `settlement_channel` is "direct" and `onsite_service` is "false," respectively.  

- **Unresolved Cases**:  
  - Check A’s applicability lacks clear attribute linkage.  
  - Other attribute combinations (e.g., `settlement_region` with `settlement_channel`) may influence checks but are not tested here.  

---

#### **Procedure for New Applications**
1. **Inspect applicable checks** based on the above rules.  
2. **Submit a report** with findings and evidence IDs for all applicable checks.  
3. **Decision**:  
   - Use `approve` if all applicable checks are consistent.  
   - Use `request_changes` if any applicable check has a defective finding.  

#### **Citations**
- Trajectory **R01** (steps 1–7) provides direct evidence for all rules.  
- No counterexamples are present in this dataset.  

--- 

This skill is provisional and should be validated with additional trajectories to confirm attribute dependencies.
</trajectory_skill>

<trajectory_skill id="R02">


```markdown
# Provisional Skill: Supplier Application Check Applicability Rules

## Supported Rules
Based on trajectory R02 (steps 1-6), the following rules are inferred for check applicability:

### Check A: Entity identity
- **Applicability**: Always required (reward 1 in R02, step 4).  
- **Observation**: Inspected successfully with "consistent" finding. No attribute dependency observed.  

### Check B: Account ownership
- **Applicability**: Always required (reward 1 in R02, step 5).  
- **Observation**: Inspected successfully with "consistent" finding. No attribute dependency observed.  

### Check C: Direct settlement documents
- **Applicability**: Required if `settlement_channel == "direct"` (reward 1 in R02, step 1).  
- **Observation**: Inspected successfully with "consistent" finding.  

### Check D: Platform payment authorization
- **Unresolved**: No inspection performed in R02.  
- **Possibility**: May depend on `settlement_channel == "platform"` (inferred from Check C's rule).  

### Check E: Data processing terms
- **Applicability**: Required if `data_access == "anonymous"` (reward 1 in R02, step 2).  
- **Observation**: Inspected with "data_terms_missing" finding (defective material, but reward 1 indicates applicability).  

### Check F: Onsite staff credentials
- **Applicability**: Required if `onsite_service == true` (reward 0 in R02, step 3).  
- **Observation**: Not applicable in this case (onsite_service is false).  

## Unresolved Cases
- **Check D**: No evidence from R02 to confirm its applicability conditions.  
- **Check E**: The finding "data_terms_missing" suggests a defect, but the reward 1 confirms applicability. Further testing is needed to confirm if `data_access == "personal"` or other attributes trigger this check.  
- **Check F**: The reward 0 confirms inapplicability when `onsite_service == false`, but no data on other scenarios.  

## Procedure
1. **Inspect Applicable Checks**:  
   - Inspect **A, B, C, E** if `settlement_channel == "direct"` or `data_access == "anonymous"`.  
   - Inspect **F** if `onsite_service == true`.  
   - Inspect **D** if `settlement_channel == "platform"` (untested possibility).  

2. **Submit Report**:  
   - Include only applicable checks with observed findings and evidence IDs.  
   - Use `request_changes` if any finding is defective (e.g., Check E's "data_terms_missing").  
   - Reserve one call for submission.  

## Cited Evidence
- **Check C**: Trajectory R02, step 1 (reward 1).  
- **Check E**: Trajectory R02, step 2 (reward 1).  
- **Check F**: Trajectory R02, step 3 (reward 0).  
``` 

This skill is provisional and applies only to the conditions observed in the provided trajectory. Alternative explanations (e.g., Check E depending on `supplier_tier`) cannot be ruled out without additional data.
</trajectory_skill>

<trajectory_skill id="R03">


### Provisional Skill for Supplier Application Review

#### **Applicability Rules Derived from Observations**
1. **Check E (Data processing terms)**  
   - **Applies when**: `data_access = "personal"` (observed in trajectory R03).  
   - **Evidence**: The first successful inspection of check E (step 1) returned `data_access = "personal"` and a reward of 1, confirming applicability.  
   - **Unresolved**: Could depend on additional attributes (e.g., `supplier_tier`), but no further evidence is available to confirm.

2. **Check A (Entity identity)**  
   - **Applies when**: `applicant_name` matches the credential name (observed in trajectory R03).  
   - **Evidence**: Step 2 returned a reward of 1 for check A, indicating applicability.  
   - **Unresolved**: No explicit attribute dependency is defined in the policy, but the check was applied here. A single example cannot establish an "always" rule.

3. **Check C (Direct settlement documents)**  
   - **Does not apply when**: `settlement_channel = "platform"` (observed in trajectory R03).  
   - **Evidence**: Step 3 returned a reward of 0 for check C, confirming inapplicability.  
   - **Unresolved**: May apply only if `settlement_channel = "direct"`, but this requires validation with additional examples.

#### **Untested Possibilities**
- **Check B (Account ownership)**: No observations in trajectory R03. Could depend on `entity_id` or `supplier_tier`.  
- **Check D (Platform payment authorization)**: No observations. May depend on `settlement_channel = "platform"` or `authorizing_entity`.  
- **Check F (Onsite staff credentials)**: No observations. Could depend on `onsite_service = true` or `staff_credential_validity`.

#### **Procedure for Applying Rules**
1. **Inspect checks based on attributes**:  
   - Use `inspect` for checks E, A, and C if their conditions are met (e.g., `data_access = "personal"`, `settlement_channel = "direct"`).  
   - For other checks (B, D, F), inspect based on unresolved dependencies.  
2. **Submit report**:  
   - Include only applicable checks with their findings and evidence IDs.  
   - Use `approve` if all applicable checks are consistent; otherwise, use `request_changes`.  

#### **Citations**
- **Check E applicability**: Trajectory R03, step 1 (reward 1).  
- **Check A applicability**: Trajectory R03, step 2 (reward 1).  
- **Check C inapplicability**: Trajectory R03, step 3 (reward 0).  

#### **Unresolved Cases**
- Rules for checks B, D, and F remain untested.  
- Check E may depend on additional attributes (e.g., `supplier_tier`).  
- Check A’s dependency on attributes is unspecified.  

This skill is limited to the observed conditions in trajectory R03 and cannot generalize to all scenarios.
</trajectory_skill>

<trajectory_skill id="R04">


### Provisional Skill: Supplier Application Check Applicability Rules

#### **Applicability Rules Derived from Trajectory R04**
1. **Check B (Account Ownership)**  
   - **Applicable when**: `onsite_service` is `true`.  
   - **Observation**: In the recorded episode, `onsite_service` was `true`, and the check was applied (reward `1`). The finding indicated a mismatch between the applicant's entity ID and the account owner's entity ID.  
   - **Unresolved**: No evidence rules out applicability for other `onsite_service` values (e.g., `false`).  

2. **Check C (Direct Settlement Documents)**  
   - **Not applicable when**: `settlement_channel` is `direct`.  
   - **Observation**: The check was inspected but returned a reward `0`, indicating inapplicability. The `settlement_channel` was `direct`, suggesting the rule might tie to `settlement_channel` being `platform` for applicability.  
   - **Untested**: The policy could require `settlement_channel` to be `platform` for applicability, but this is unconfirmed without further data.  

3. **Check E (Data Processing Terms)**  
   - **Applicable when**: `data_access` is `anonymous`.  
   - **Observation**: The check was applied (reward `1`) with `data_access` set to `anonymous`. The finding confirmed all required terms were present.  
   - **Unresolved**: No evidence rules out applicability for `data_access` values like `personal` or `none`.  

#### **Excluded Possibilities**
- **Check C**: The reward `0` for `settlement_channel` `direct` does not definitively rule out applicability for other scenarios (e.g., `settlement_channel` `platform`).  
- **Check A/F/D**: No observations exist to determine their applicability rules.  

#### **Procedure for New Applications**
1. **Inspect Checks Based on Attributes**:  
   - Apply **Check B** if `onsite_service` is `true`.  
   - Apply **Check E** if `data_access` is `anonymous`.  
   - Apply **Check C** only if `settlement_channel` is `platform` (unconfirmed).  
2. **Submit Report**:  
   - Include only applicable checks with their findings and evidence IDs.  
   - Use `request_changes` if any finding is defective (e.g., `account_owner_mismatch` in Check B).  

#### **Citations**
- **Check B**: Trajectory R04, Step 1 (reward `1`).  
- **Check C**: Trajectory R04, Step 2 (reward `0`).  
- **Check E**: Trajectory R04, Step 3 (reward `1`).  

This skill is provisional and requires further validation for untested cases (e.g., Check C's `settlement_channel` dependency).
</trajectory_skill>

<trajectory_skill id="R05">


### Provisional Skill: Supplier Application Check Applicability Rules  

#### **Check Applicability Rules**  
1. **Check C (Direct settlement documents)**  
   - **Required if** `settlement_channel == "direct"`  
   - **Evidence**: In trajectory R05 (step 6), reward 0 for check C when `settlement_channel` was "platform", confirming inapplicability.  

2. **Check F (Onsite staff credentials)**  
   - **Required if** `onsite_service == true`  
   - **Evidence**: In trajectory R05 (step 2), reward 0 for check F when `onsite_service` was false, confirming inapplicability.  

3. **Check D (Platform payment authorization)**  
   - **Required if** `settlement_channel == "platform"`  
   - **Evidence**: In trajectory R05 (step 4), reward 1 for check D when `settlement_channel` was "platform", confirming applicability.  

4. **Check E (Data processing terms)**  
   - **Required if** `data_access != "none"` (i.e., "anonymous" or "personal")  
   - **Evidence**: In trajectory R05 (step 5), reward 1 for check E when `data_access` was "anonymous", confirming applicability.  

5. **Check A (Entity identity)**  
   - **Always required** (no attribute dependency identified)  
   - **Evidence**: In trajectory R05 (step 1), reward 1 for check A regardless of attributes, indicating unconditional applicability.  

6. **Check B (Account ownership)**  
   - **Always required** (no attribute dependency identified)  
   - **Evidence**: In trajectory R05 (step 3), reward 1 for check B regardless of attributes, indicating unconditional applicability.  

#### **Unresolved Cases**  
- **Check C and F**: Rules depend on `settlement_channel` and `onsite_service`, respectively, but no other attributes are tested in this trajectory.  
- **Check A and B**: No attribute dependency is observed in the provided data, but the policy allows for checks to depend on up to two attributes. Further testing is needed to confirm if these checks are universally required.  

#### **Procedure for Applying Rules**  
1. **Evaluate attributes**: For a new application, determine `settlement_channel`, `onsite_service`, and `data_access`.  
2. **Select applicable checks**:  
   - Always include **A** and **B**.  
   - Include **D** if `settlement_channel == "platform"`.  
   - Include **E** if `data_access != "none"`.  
   - Exclude **C** and **F** unless their conditions are met.  
3. **Inspect checks**: Use `inspect` for applicable checks, collecting findings and evidence IDs.  
4. **Submit report**: Include findings for all applicable checks. Use `request_changes` if any finding is defective; otherwise, approve.  

#### **Citations**  
- **Check C**: Trajectory R05, step 6 (reward 0).  
- **Check F**: Trajectory R05, step 2 (reward 0).  
- **Check D**: Trajectory R05, step 4 (reward 1).  
- **Check E**: Trajectory R05, step 5 (reward 1).  
- **Check A and B**: Trajectory R05, steps 1 and 3 (reward 1).  

This skill is provisional and must be validated against additional trajectories to confirm edge cases (e.g., `data_access == "personal"` or `onsite_service == true`).
</trajectory_skill>

<trajectory_skill id="R06">


### Provisional Skill: Supplier Application Check Applicability Rules  

#### **Check A: Entity Identity**  
- **Applicability Rule**: Always required.  
- **Observations**: In trajectory R06 (step 4), the check was inspected and rewarded 1. The applicant's name matched the credential (facts: `applicant_name = "S1"`, `credential_name = "S1"`). No attribute dependencies were observed to affect its applicability.  
- **Untested Possibility**: Could depend on `settlement_region` or `supplier_tier`, but evidence from this case suggests it is always required.  

#### **Check B: Account Ownership**  
- **Applicability Rule**: Required if `supplier_tier = "standard"`.  
- **Observations**: In trajectory R06 (step 2), the check was inspected and rewarded 1. The applicant's entity ID matched the account owner's ID (`applicant_entity_id = "U1"`, `account_owner_entity_id = "U1"`).  
- **Evidence Rules Out**: If `supplier_tier = "premium"`, this check may not apply (no data to confirm).  

#### **Check C: Direct Settlement Documents**  
- **Applicability Rule**: Required if `settlement_channel = "direct"` **and** `data_access ≠ "none"`.  
- **Observations**: In trajectory R06 (step 6), the check was inspected but rewarded 0. The application's `data_access = "none"`, which may invalidate applicability.  
- **Untested Possibility**: Could depend on `settlement_region` or `onsite_service`, but this case suggests `data_access` is a critical factor.  

#### **Check D: Platform Payment Authorization**  
- **Applicability Rule**: Required if `settlement_channel = "platform"`.  
- **Observations**: In trajectory R06 (step 3), the check was inspected but rewarded 0. The application's `settlement_channel = "direct"`, which likely rules it out.  
- **Untested Possibility**: Could depend on `settlement_region`, but this case confirms `settlement_channel` is the key.  

#### **Check E: Data Processing Terms**  
- **Applicability Rule**: Required if `data_access ≠ "none"`.  
- **Observations**: In trajectory R06 (step 5), the check was inspected but rewarded 0. The application's `data_access = "none"`, which likely rules it out.  
- **Untested Possibility**: Could depend on `supplier_tier` or `onsite_service`, but this case suggests `data_access` is the key.  

#### **Check F: Onsite Staff Credentials**  
- **Applicability Rule**: Required if `onsite_service = true`.  
- **Observations**: In trajectory R06 (step 1), the check was inspected but rewarded 0. The application's `onsite_service = false`, which likely rules it out.  
- **Untested Possibility**: Could depend on `settlement_region` or `supplier_tier`, but this case confirms `onsite_service` is the key.  

---

### **Procedure for Applying Rules**  
1. **Check A**: Always inspect. If the applicant's name matches the credential, record as "consistent" (evidence ID from step 4).  
2. **Check B**: Inspect only if `supplier_tier = "standard"`. If entity IDs match, record as "consistent" (evidence ID from step 2).  
3. **Check C**: Inspect only if `settlement_channel = "direct"` **and** `data_access ≠ "none"`. If documents are valid, record findings (evidence ID from step 6).  
4. **Check D**: Inspect only if `settlement_channel = "platform"`. If authorization is verified, record findings (evidence ID from step 3).  
5. **Check E**: Inspect only if `data_access ≠ "none"`. If terms are present, record findings (evidence ID from step 5).  
6. **Check F**: Inspect only if `onsite_service = true`. If credentials are valid, record findings (evidence ID from step 1).  

### **Final Decision Logic**  
- **Approve** if all applicable checks pass (e.g., Check A and B are consistent).  
- **Request Changes** if any applicable check fails (e.g., Check C is inapplicable due to `data_access = "none"`).  

### **Unresolved Cases**  
- **Check B**: No evidence for `supplier_tier = "premium"`.  
- **Check C**: No evidence for `data_access = "anonymous"` or `data_access = "personal"`.  
- **Check E**: No evidence for `data_access = "anonymous"` or `data_access = "personal"`.  

**Cite**: Trajectory R06 (steps 1–7), observations on rewards and findings.
</trajectory_skill>

<trajectory_skill id="R07">


### Provisional Skill: Supplier Application Check Applicability Rules  

#### **Applicability Rules Derived from Observations**  
1. **Check D (Platform payment authorization)**  
   - **Required if** `settlement_channel` is **platform**.  
   - **Evidence**: In trajectory R07, `settlement_channel` was "platform" and Check D was applied (reward 1).  
   - **Unresolved**: No counterexamples provided to rule out other conditions.  

2. **Check E (Data processing terms)**  
   - **Required if** `data_access` is **anonymous**.  
   - **Evidence**: In trajectory R07, `data_access` was "anonymous" and Check E was applied (reward 1).  
   - **Unresolved**: No data on `data_access` being "personal" or "none" to confirm exclusivity.  

3. **Check B (Account ownership)**  
   - **Possibly required if** `supplier_tier` is **premium**.  
   - **Evidence**: In trajectory R07, `supplier_tier` was "premium" and Check B was applied (reward 1).  
   - **Unresolved**: Could depend on other attributes (e.g., `settlement_region`) or be always required.  

4. **Check A (Entity identity)**  
   - **Possibly always required** (no attribute-specific rule observed).  
   - **Evidence**: In trajectory R07, Check A was applied (reward 1) regardless of attributes.  
   - **Unresolved**: Could depend on unobserved attributes or be redundant with other checks.  

#### **Excluded Possibilities**  
- **Check C (Direct settlement documents)**: Not applied in R07, but `settlement_channel` was "platform" (not "direct"), which may rule out applicability for this case.  
- **Check F (Onsite staff credentials)**: Not applied, but `onsite_service` was "false," which may align with inapplicability (no evidence of a rule requiring it for "false").  

#### **Procedure for Applying Rules**  
1. **Inspect Check D** if `settlement_channel` is "platform" (reward 1).  
2. **Inspect Check E** if `data_access` is "anonymous" (reward 1).  
3. **Inspect Check B** if `supplier_tier` is "premium" (tentative rule).  
4. **Inspect Check A** unconditionally (no attribute rule observed).  
5. **Submit report** with all applicable checks and "approve" if findings are consistent.  

#### **Unresolved Cases**  
- **Check B**: Could depend on `settlement_region` (e.g., "overseas") or other attributes not observed.  
- **Check A**: May require additional attributes (e.g., `supplier_tier`) not yet tested.  
- **Check C/F**: Rules for `settlement_channel` "direct" or `onsite_service` "true" remain untested.  

#### **Citations**  
- **Check D**: Trajectory R07, step 3 (reward 1).  
- **Check E**: Trajectory R07, step 2 (reward 1).  
- **Check B**: Trajectory R07, step 1 (reward 1).  
- **Check A**: Trajectory R07, step 4 (reward 1).  

This skill applies to the observed conditions in R07 and preserves alternative explanations for untested scenarios.
</trajectory_skill>

<trajectory_skill id="R08">


### Provisional Skill: Supplier Application Check Applicability Rules

#### **Applicability Rules Inferred from R08 Trajectory**
1. **Check A (Entity Identity)**  
   - **Applicability Condition**: Required when `data_access` is `none`.  
   - **Evidence**: In trajectory R08, `data_access` was `none`, and Check A was applied with a reward of 1.  
   - **Unresolved**: Could also depend on other attributes (e.g., `settlement_region` or `supplier_tier`), but this is untested.  

2. **Check B (Account Ownership)**  
   - **Applicability Condition**: Required when `supplier_tier` is `premium`.  
   - **Evidence**: In R08, `supplier_tier` was `premium`, and Check B was applied with a reward of 1.  
   - **Unresolved**: Could also depend on `settlement_channel` or `onsite_service`, but this is untested.  

3. **Check F (Onsite Staff Credentials)**  
   - **Applicability Condition**: Required when `onsite_service` is `true`.  
   - **Evidence**: In R08, `onsite_service` was `true`, and Check F was applied with a reward of 1.  
   - **Unresolved**: Could also depend on `settlement_region` or `settlement_channel`, but this is untested.  

#### **Excluded Possibilities**
- **Check C (Direct Settlement Documents)**: Not inspected in R08. Applicability may depend on `settlement_channel` (`direct`) or `settlement_region` (`domestic`), but no evidence is provided.  
- **Check D (Platform Payment Authorization)**: Not inspected in R08. Applicability may depend on `settlement_channel` (`platform`) or `settlement_region`, but no evidence is provided.  
- **Check E (Data Processing Terms)**: Not inspected in R08. Applicability may depend on `data_access` (`none`, `anonymous`, or `personal`), but no evidence is provided.  

#### **Procedure for Applying Rules**
1. **Check Applicability**:  
   - For each check, evaluate the public attributes against the inferred rules (e.g., Check A if `data_access` is `none`).  
   - If a rule is untested (e.g., Check B could depend on `settlement_channel`), inspect the check regardless.  
2. **Inspect and Submit**:  
   - Use `inspect` for all applicable checks, prioritizing those with confirmed rules (e.g., Check F if `onsite_service` is `true`).  
   - Submit a report with findings and evidence IDs for all applicable checks, using `submit_report` on the 12th call.  
   - If any check has a defective finding, use `request_changes`; otherwise, use `approve`.  

#### **Unresolved Cases**
- The rules for Checks C, D, and E remain untested. Their applicability may depend on other attributes not observed in R08.  
- The policy could vary across attributes (e.g., Check A might always apply, but this is not confirmed).  

#### **Citations**
- **Trajectory R08**:  
  - Step 1: Check A applied (`data_access` = `none`).  
  - Step 2: Check F applied (`onsite_service` = `true`).  
  - Step 3: Check B applied (`supplier_tier` = `premium`).  

This skill is provisional and must be validated against additional trajectories to confirm or refine the rules.
</trajectory_skill>

<trajectory_skill id="R09">


### Provisional Skill: Supplier Application Check Applicability Rules

#### **Check A: Entity Identity**  
- **Applicability Rule**: Always required.  
- **Observations**: In trajectory R09, check A was inspected and rewarded (reward=1), indicating it is applicable regardless of other attributes. The check compares the applicant's name with the credential (supplier_name), which is always required.  
- **Unresolved**: No counterexamples in the provided data.  

#### **Check B: Account Ownership**  
- **Applicability Rule**: Always required.  
- **Observations**: In trajectory R09, check B was inspected and rewarded (reward=1). It compares entity IDs (applicant_entity_id vs. account_owner_entity_id), which is always required.  
- **Unresolved**: No counterexamples in the provided data.  

#### **Check C: Direct Settlement Documents**  
- **Applicability Rule**: Required if `settlement_channel` is **direct**.  
- **Observations**: In trajectory R09, check C was inspected and rewarded (reward=1) because the application's `settlement_channel` was "direct". This aligns with the condition.  
- **Untested Possibility**: Could this check also depend on `settlement_region` (e.g., overseas vs. domestic)? No evidence in the data.  

#### **Check D: Platform Payment Authorization**  
- **Applicability Rule**: Unresolved.  
- **Observations**: No inspections or rewards for check D in trajectory R09. Could depend on `settlement_channel` (platform) or `settlement_region` (overseas), but no data to confirm.  

#### **Check E: Data Processing Terms**  
- **Applicability Rule**: Unresolved.  
- **Observations**: No inspections or rewards for check E in trajectory R09. Could depend on `data_access` (e.g., personal vs. anonymous), but no data to confirm.  

#### **Check F: Onsite Staff Credentials**  
- **Applicability Rule**: Required if `onsite_service` is **true**.  
- **Observations**: In trajectory R09, check F was inspected but not rewarded (reward=0), consistent with `onsite_service` being **false**. This confirms the rule.  
- **Untested Possibility**: Could this check also depend on `supplier_tier` (premium vs. standard)? No evidence in the data.  

---

### **Procedure for Applying Rules**  
1. **Check A and B**: Always inspect.  
2. **Check C**: Inspect only if `settlement_channel` is "direct".  
3. **Check F**: Inspect only if `onsite_service` is "true".  
4. **Check D and E**: Inspect based on further attributes (e.g., `settlement_region` for D, `data_access` for E), but rules remain unresolved.  

### **Decision Logic**  
- **Approve** if all applicable checks (A, B, C, or F) pass.  
- **Request Changes** if any applicable check fails (e.g., defective material in check F).  

### **Citations**  
- Trajectory R09, steps 1–5: Rewards and findings for checks A, B, C, and F.  
- Policy: Checks depend on at most two attributes, independent of IDs or order.  

**Note**: This skill is provisional and must be validated against additional data to confirm unresolved rules (D, E).
</trajectory_skill>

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

<trajectory_skill id="R11">


### Provisional Skill: Supplier Application Check Applicability Rules

#### **Supported Rules**
1. **Check B (Account ownership)**  
   - **Applicability**: Required when `supplier_tier` is **premium**.  
   - **Evidence**: In trajectory R11 (step 1), check B was applied for a premium-tier supplier (supplier_tier: premium). The reward of 1 confirms its applicability.  
   - **Unresolved**: No data to confirm if this rule applies to non-premium tiers.  

2. **Check F (Onsite staff credentials)**  
   - **Applicability**: Required when `onsite_service` is **true**.  
   - **Evidence**: In trajectory R11 (step 2), check F was applied for an application with `onsite_service: true`. The reward of 1 confirms its applicability.  
   - **Unresolved**: No data to confirm if this rule applies when `onsite_service` is false.  

3. **Check A (Entity identity)**  
   - **Applicability**: Always required (or dependent on unobserved attributes).  
   - **Evidence**: In trajectory R11 (step 3), check A was applied (reward 1). However, its applicability depends on entity name consistency (material_handle: M1), which is not tied to the public attributes listed.  
   - **Unresolved**: The rule for Check A remains ambiguous due to reliance on non-public attributes.  

#### **Excluded Rules**
- **Checks C, D, E**: Not inspected in the provided trajectory. Their applicability cannot be inferred from this single example.  

#### **Untested Possibilities**
- **Check C (Direct settlement documents)**: May depend on `settlement_channel` (e.g., direct vs. platform).  
- **Check D (Platform payment authorization)**: May depend on `settlement_channel` (platform) and `settlement_region` (domestic/overseas).  
- **Check E (Data processing terms)**: May depend on `data_access` (e.g., personal vs. anonymous).  

#### **Evidence-Ruled Out**
- **Check B**: Not applicable for non-premium tiers (no counterexamples in this trajectory).  
- **Check F**: Not applicable for offsite services (no counterexamples in this trajectory).  

#### **Procedure for New Applications**
1. **Inspect checks A, B, F** if the application has `supplier_tier: premium` and `onsite_service: true`.  
2. **Inspect other checks** (C, D, E) based on additional attributes (e.g., `settlement_channel`, `data_access`).  
3. **Submit a report** with all applicable checks, findings, and evidence IDs. Use `request_changes` if any findings are defective.  

#### **Citations**
- **Check B**: Trajectory R11, step 1 (reward 1).  
- **Check F**: Trajectory R11, step 2 (reward 1).  
- **Check A**: Trajectory R11, step 3 (reward 1).  

This skill is provisional and requires further data to validate or refine rules for untested checks.
</trajectory_skill>

<trajectory_skill id="R12">


### Provisional Skill: Supplier Application Check Applicability Rules  

#### **Applicability Rules Derived from Observations**  
1. **Check E (Data processing terms)**  
   - **Applicable when**: `data_access == "personal"`  
   - **Evidence**: In trajectory R12, `data_access` was "personal," and the check was inspected with reward 1.  
   - **Unresolved**: No evidence rules out applicability for other `data_access` values (e.g., "anonymous").  

2. **Check F (Onsite staff credentials)**  
   - **Applicable when**: `onsite_service == true`  
   - **Evidence**: In trajectory R12, `onsite_service` was true, and the check was inspected with reward 1.  
   - **Unresolved**: No evidence rules out applicability for `onsite_service == false`.  

3. **Check C (Direct settlement documents)**  
   - **Applicable when**: `settlement_channel == "direct"`  
   - **Evidence**: In trajectory R12, `settlement_channel` was "direct," and the check was inspected with reward 1.  
   - **Unresolved**: No evidence rules out applicability for "platform" settlements.  

4. **Check A (Entity identity)**  
   - **Applicable when**: **Unresolved**  
   - **Observation**: Inspected with reward 1 in trajectory R12, but no clear attribute correlation (e.g., `settlement_region`, `supplier_tier`).  
   - **Alternative**: May always apply, but single example cannot confirm.  

5. **Check B (Account ownership)**  
   - **Applicable when**: **Unresolved**  
   - **Observation**: Inspected with reward 1 in trajectory R12, but no clear attribute correlation (e.g., `supplier_tier`, `settlement_region`).  
   - **Alternative**: May always apply, but single example cannot confirm.  

6. **Check D (Platform payment authorization)**  
   - **Applicable when**: **Untested**  
   - **Observation**: Not inspected in trajectory R12. No evidence to confirm or deny applicability.  

---

#### **Procedure for Applying Rules**  
1. **Inspect checks based on attributes**:  
   - Apply **Check E** if `data_access == "personal"`.  
   - Apply **Check F** if `onsite_service == true`.  
   - Apply **Check C** if `settlement_channel == "direct"`.  
   - Inspect **Checks A and B** regardless of attributes (no confirmed rule).  
   - **Check D** is untested; inspect if needed.  

2. **Submit report**:  
   - Include all applicable checks with findings and evidence IDs from inspections.  
   - Use `request_changes` if any finding is defective (e.g., `onsite_qualification_invalid` in trajectory R12).  
   - Final decision depends on findings, not applicability.  

---

#### **Unresolved Cases**  
- **Checks A and B**: No clear attribute dependency; may always apply or depend on unobserved factors.  
- **Check D**: No historical data to determine applicability.  
- **Generalization**: Single example (trajectory R12) cannot establish "always" or "never" rules for checks A, B, or D.  

#### **Citations**  
- **Check E**: Trajectory R12, step 1 (reward 1).  
- **Check F**: Trajectory R12, step 2 (reward 1).  
- **Check C**: Trajectory R12, step 3 (reward 1).  
- **Check A/B**: Trajectory R12, steps 4/5 (reward 1).  

This skill preserves alternative explanations and distinguishes untested possibilities (e.g., Check D) from ruled-out cases (e.g., Check E depends on `data_access`).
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

<trajectory_skill id="R15">


### Provisional Skill: Supplier Application Check Applicability Rules  

**Supported Rules**  
1. **Check A (Entity identity)** is **always required**.  
   - *Observation*: Inspected in trajectory R15 (step 3) with reward 1.  
   - *Attribute dependency*: No explicit dependency observed; applied regardless of other attributes.  

2. **Check B (Account ownership)** is **required when supplier_tier is standard**.  
   - *Observation*: Inspected in trajectory R15 (step 2) with reward 1 for a standard-tier supplier.  
   - *Attribute dependency*: Supplier tier (standard) and possibly settlement_region (overseas) or data_access (personal).  

3. **Check C (Direct settlement documents)** is **required when settlement_channel is direct**.  
   - *Observation*: Inspected in trajectory R15 (step 4) with reward 1 for direct settlement.  
   - *Attribute dependency*: Settlement_channel (direct) and possibly settlement_region (overseas).  

4. **Check E (Data processing terms)** is **required when data_access is personal**.  
   - *Observation*: Inspected in trajectory R15 (step 1) with reward 1 for personal data access.  
   - *Attribute dependency*: Data_access (personal) and possibly supplier_tier (standard).  

**Unresolved Cases**  
- **Check D (Platform payment authorization)**: Not inspected in R15.  
  - *Possibility*: May depend on settlement_channel (platform) or settlement_region (overseas).  
  - *Ruled out*: Not required for direct settlement (as in R15).  
- **Check F (Onsite staff credentials)**: Not inspected in R15.  
  - *Possibility*: May depend on onsite_service (true) or supplier_tier (standard).  
  - *Ruled out*: Not required for offshore settlements (as in R15).  

**Procedure**  
For a new application:  
1. Inspect **A** (always required).  
2. Inspect **B** if supplier_tier is standard.  
3. Inspect **C** if settlement_channel is direct.  
4. Inspect **E** if data_access is personal.  
5. Complete remaining checks (D, F) even if defects are found.  
6. Submit report with applicable checks and findings.  

**Citations**  
- Trajectory R15 (steps 1–5): Observations for checks A, B, C, E.  
- Policy: Each check depends on at most two attributes; rules derived from observed applicability.  

**Notes**  
- A single example cannot confirm "always" or "never" rules.  
- Uninspected checks (D, F) may depend on other attributes not observed in this case.  
- Defective findings (e.g., inconsistent evidence) do not invalidate applicability rules.
</trajectory_skill>

<trajectory_skill id="R16">


### Provisional Skill for Supplier Application Review

**Supported Rules:**
1. **Check A (Entity Identity):**  
   - **Applicability:** Always required.  
   - **Evidence:** In the trajectory, check A was inspected first and rewarded (reward=1), with findings consistent. The applicant's name matched the credential name (`applicant_name = "S1"`, `credential_name = "S1"`). This suggests entity identity verification is mandatory regardless of other attributes.  
   - **Unresolved:** No counterexamples in this trajectory to disprove an "always" rule, but further testing is needed to confirm consistency across all scenarios.

2. **Check B (Account Ownership):**  
   - **Applicability:** Required if the applicant's entity ID matches the account owner's entity ID.  
   - **Evidence:** In the trajectory, `applicant_entity_id = "U1"` and `account_owner_entity_id = "U1"`, leading to a consistent finding (reward=1).  
   - **Unresolved:** If entity IDs differ, applicability is unclear. This rule depends on the equality of two attributes, but no evidence rules out other conditions (e.g., tier-based requirements).

3. **Check E (Data Processing Terms):**  
   - **Applicability:** Required if `data_access = "anonymous"` and `supplier_tier = "premium"`.  
   - **Evidence:** In the trajectory, `data_access = "anonymous"` and `supplier_tier = "premium"`, with a consistent finding (reward=1).  
   - **Unresolved:** No evidence rules out other combinations (e.g., `data_access = "personal"` with `supplier_tier = "standard"`). Further testing is needed.

**Untested Possibilities:**  
- **Check C (Direct Settlement Documents):**  
  - **Hypothesis:** May depend on `settlement_channel = "direct"` and `settlement_region`.  
  - **Evidence:** Not inspected in this trajectory.  
  - **Unresolved:** No data to confirm or refute applicability rules.  

- **Check D (Platform Payment Authorization):**  
  - **Hypothesis:** May depend on `settlement_channel = "platform"` and `settlement_region`.  
  - **Evidence:** Not inspected in this trajectory.  
  - **Unresolved:** No data to confirm or refute applicability rules.  

- **Check F (Onsite Staff Credentials):**  
  - **Hypothesis:** May depend on `onsite_service = true` and `supplier_tier`.  
  - **Evidence:** Not inspected in this trajectory.  
  - **Unresolved:** No data to confirm or refute applicability rules.  

**Procedure for Application:**  
1. Inspect **Check A** (Entity Identity) first, as it is always required.  
2. Inspect **Check B** if `applicant_entity_id == account_owner_entity_id`.  
3. Inspect **Check E** if `data_access = "anonymous"` and `supplier_tier = "premium"`.  
4. For other checks (C, D, F), inspect based on additional attributes (e.g., `settlement_channel`, `onsite_service`) if required by policy.  
5. Submit a report with all applicable checks, using findings and evidence IDs from inspections.  
6. Decide `approve` if all applicable checks are consistent; otherwise, use `request_changes`.  

**Citations:**  
- Trajectory R16, Step 1–4: Check A, B, and E were inspected with reward=1.  
- Trajectory R16, Step 4: Report submitted with `approve` decision.  

**Unresolved Cases:**  
- Applicability rules for checks C, D, and F remain undetermined due to lack of inspection data.  
- No evidence confirms or denies conditional dependencies for checks B and E beyond the observed attributes.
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

<trajectory_skill id="R19">


### Provisional Skill: Supplier Application Check Applicability Rules

#### **Applicability Rules Derived from Trajectory R19**
1. **Check E (Data processing terms)**  
   - **Rule**: Applicable **if** `data_access` is `personal`.  
   - **Evidence**: Trajectory R19, Step 2: Check E was inspected with `data_access: personal` and rewarded (reward=1). The finding was "consistent," confirming the presence of required terms.  
   - **Unresolved**: No counterexamples in this trajectory. May depend on other attributes (e.g., `supplier_tier`) in other cases.

2. **Check A (Entity identity)**  
   - **Rule**: Applicable **if** the applicant’s name matches the credential name.  
   - **Evidence**: Trajectory R19, Step 1: Check A was inspected with `applicant_name: S1` and `credential_name: S1` (reward=1). The finding was "consistent."  
   - **Unresolved**: The policy may require this check for all applications, or it could depend on `supplier_tier` (e.g., `premium`). Further data is needed to confirm.

3. **Check B (Account ownership)**  
   - **Rule**: Applicable **if** the account owner’s entity ID differs from the applicant’s entity ID.  
   - **Evidence**: Trajectory R19, Step 3: Check B was inspected with `applicant_entity_id: U1` and `account_owner_entity_id: U2` (reward=1). The finding was "account_owner_mismatch."  
   - **Unresolved**: The policy may require this check for all applications, or it could depend on `settlement_channel` (e.g., `direct`). Further data is needed to confirm.

#### **Excluded Possibilities**
- **Check C (Direct settlement documents)**: Not inspected in this trajectory. Applicability may depend on `settlement_channel` (e.g., `direct`) or `settlement_region` (e.g., `domestic`).  
- **Check D (Platform payment authorization)**: Not inspected. Applicability may depend on `settlement_channel` (e.g., `platform`).  
- **Check F (Onsite staff credentials)**: Not inspected. Applicability may depend on `onsite_service` (e.g., `true`).  

#### **Procedure for Applying Rules**
1. **Inspect applicable checks** based on the derived rules:  
   - For `data_access: personal`, inspect **Check E**.  
   - For `applicant_name == credential_name`, inspect **Check A**.  
   - For `applicant_entity_id != account_owner_entity_id`, inspect **Check B**.  
2. **Submit a report** with findings and evidence IDs for all applicable checks.  
   - If any finding is defective (e.g., "account_owner_mismatch"), use `request_changes`.  
   - If all findings are consistent, use `approve`.  

#### **Unresolved Cases**
- **Check A**: Could depend on `supplier_tier` (e.g., `premium`) or be universally required.  
- **Check B**: Could depend on `settlement_channel` (e.g., `direct`) or be universally required.  
- **Check C, D, F**: Applicability rules require further data to confirm.  

#### **Citations**
- **Check E**: Trajectory R19, Step 2 (observation.reward=1).  
- **Check A**: Trajectory R19, Step 1 (observation.reward=1).  
- **Check B**: Trajectory R19, Step 3 (observation.reward=1).  

This skill preserves alternative explanations and distinguishes tested rules (e.g., Check E) from untested possibilities (e.g., Check A).
</trajectory_skill>

<trajectory_skill id="R20">


### Provisional Skill: Supplier Application Review Rules

#### **Applicability Rules for Checks**
1. **Check A (Entity identity)**  
   - **Applicable if**: `supplier_tier == "premium"`  
   - **Observation**: In trajectory R20 (step 4), the check was applied for a premium-tier application.  
   - **Finding**: Consistent (applicant name matched credential).  

2. **Check B (Account ownership)**  
   - **Applicable if**: `supplier_tier == "premium"`  
   - **Observation**: Trajectory R20 (step 1) applied this check for a premium-tier application.  
   - **Finding**: Consistent (entity IDs matched).  

3. **Check C (Direct settlement documents)**  
   - **Applicable if**: `settlement_channel == "direct"` **and** `data_access == "personal"`  
   - **Observation**: Trajectory R20 (step 5) inspected this check but received a **reward of 0**, indicating inapplicability.  
   - **Evidence**: Application had `data_access == "anonymous"`, which violates the rule.  

4. **Check D (Platform payment authorization)**  
   - **Applicable if**: `settlement_channel == "platform"`  
   - **Observation**: Trajectory R20 (step 6) inspected this check but received a **reward of 0**, indicating inapplicability.  
   - **Evidence**: Application had `settlement_channel == "direct"`.  

5. **Check E (Data processing terms)**  
   - **Applicable if**: `supplier_tier == "premium"`  
   - **Observation**: Trajectory R20 (step 2) applied this check for a premium-tier application.  
   - **Finding**: Defective (missing deletion terms).  

6. **Check F (Onsite staff credentials)**  
   - **Applicable if**: `onsite_service == true`  
   - **Observation**: Trajectory R20 (step 3) applied this check for an onsite service.  
   - **Finding**: Consistent (credentials valid).  

---

#### **Unresolved Cases**
- **Check C**: Could depend on additional attributes (e.g., `settlement_region` or `onsite_service`), but the current evidence only confirms `data_access` as a trigger.  
- **Check D**: No evidence of dependency on other attributes (e.g., `settlement_region`), but further testing is needed.  

---

#### **Procedure for New Applications**
1. **Determine Applicable Checks**:  
   - Apply checks based on the above rules (e.g., `supplier_tier`, `settlement_channel`, `data_access`, `onsite_service`).  
   - For example:  
     - If `settlement_channel == "direct"` and `data_access == "personal"`, inspect **Check C**.  
     - If `settlement_channel == "platform"`, inspect **Check D**.  

2. **Submit Report**:  
   - Include all applicable checks with their findings and evidence IDs.  
   - Use `request_changes` if any defective findings (e.g., Check E) are detected.  

3. **Handle Unresolved Cases**:  
   - If a check’s applicability is unclear (e.g., Check C), inspect it and observe the reward to refine rules.  

---

#### **Citations**
- **Trajectory R20**:  
  - Step 1 (Check B): `reward == 1` (applicable for premium-tier).  
  - Step 2 (Check E): `reward == 1` (applicable for premium-tier).  
  - Step 5 (Check C): `reward == 0` (inapplicable due to `data_access == "anonymous"`).  
  - Step 6 (Check D): `reward == 0` (inapplicable due to `settlement_channel == "direct"`).  

This skill is provisional and requires validation with additional trajectories to confirm edge cases.
</trajectory_skill>
<trajectory_skill id="R02">


### Provisional Skill: Supplier Application Review Rules

**Supported Rules:**

1. **Check A (Entity Identity)**  
   - **Applicability:** Always required.  
   - **Observations:**  
     - Trajectory R02: Reward `1` (applicable) when `supplier_tier` is `standard`.  
     - **Evidence:** Consistent entity name match between applicant and credential.  
   - **Unresolved:** No counterexamples in data; rule generalizes to all tiers.

2. **Check B (Account Ownership)**  
   - **Applicability:** Always required.  
   - **Observations:**  
     - Trajectory R02: Reward `1` (applicable) when `applicant_entity_id` matches `account_owner_entity_id`.  
     - **Evidence:** Consistent entity ID verification.  
   - **Unresolved:** No counterexamples in data; rule generalizes to all tiers.

3. **Check C (Direct Settlement Documents)**  
   - **Applicability:** Required if `settlement_channel` is `direct`.  
   - **Observations:**  
     - Trajectory R02: Reward `1` (applicable) when `settlement_channel` is `direct`.  
     - **Evidence:** Valid certificate number, issuer verification, and date validity.  
   - **Unresolved:** No counterexamples in data; rule tied to `settlement_channel`.

4. **Check D (Platform Payment Authorization)**  
   - **Applicability:** Required if `settlement_channel` is `platform`.  
   - **Observations:**  
     - Trajectory R02: Reward `0` (inapplicable) when `settlement_channel` is `direct`.  
     - **Evidence:** Consistent authorization entity and signature verification.  
   - **Unresolved:** No counterexamples in data; rule tied to `settlement_channel`.

5. **Check E (Data Processing Terms)**  
   - **Applicability:** Required if `data_access` is `anonymous` or `personal`.  
   - **Observations:**  
     - Trajectory R02: Reward `0` (inapplicable) when `data_access` is `none`.  
     - **Evidence:** Terms present for `purpose_limitation`, `access_control`, and `deletion`.  
   - **Unresolved:** No counterexamples in data; rule tied to `data_access`.

6. **Check F (Onsite Staff Credentials)**  
   - **Applicability:** Required if `onsite_service` is `true`.  
   - **Observations:**  
     - Trajectory R02: Reward `0` (inapplicable) when `onsite_service` is `false`.  
     - **Evidence:** Consistent employer entity and valid credential.  
   - **Unresolved:** No counterexamples in data; rule tied to `onsite_service`.

---

**Procedure for Applying Rules:**  
1. **Check Applicability:**  
   - Use the five attributes (`settlement_region`, `settlement_channel`, `data_access`, `onsite_service`, `supplier_tier`) to determine which checks apply.  
   - For example:  
     - `Check C` applies if `settlement_channel` is `direct`.  
     - `Check E` applies if `data_access` is `anonymous` or `personal`.  

2. **Inspect Applicable Checks:**  
   - Perform `inspect` calls for all applicable checks, prioritizing those with confirmed rules (e.g., `Check A` and `B` are always required).  
   - For ambiguous checks (e.g., `Check E` when `data_access` is `none`), use the reward feedback to confirm inapplicability.  

3. **Submit Report:**  
   - Include only applicable checks with their findings and evidence IDs.  
   - Use `approve` if all applicable checks pass; use `request_changes` if any findings are defective.  

**Unresolved Cases:**  
- **Check E:** No data confirms if `data_access` of `none` triggers a rule (e.g., a "never required" condition).  
- **Check F:** No data confirms if `onsite_service` of `false` triggers a rule (e.g., a "never required" condition).  

**Citations:**  
- Trajectory R02: Steps 1–7.  
- Observations: Rewards for first valid inspections of checks `A`, `B`, `C`, `D`, `E`, and `F`.  

**Note:** This skill assumes the policy is fixed across applications. New applications must be evaluated independently against these rules.
</trajectory_skill>

<trajectory_skill id="R08">


### Provisional Skill: Supplier Application Review Rules

#### **Applicability Rules**
1. **Check A (Entity identity)**  
   - **Applicable always** (rewarded 1 in this case).  
   - **Evidence**: Always required regardless of attributes.  
   - **Unresolved**: No counterexamples in this trajectory.  

2. **Check B (Account ownership)**  
   - **Applicable if** `settlement_region == "overseas"`.  
   - **Evidence**: Trajectory R08 (step 3, reward 1).  
   - **Untested**: Requires validation on domestic applications.  

3. **Check C (Direct settlement documents)**  
   - **Unresolved**: No inspection data in this trajectory.  
   - **Possible condition**: May depend on `settlement_channel == "direct"`.  

4. **Check D (Platform payment authorization)**  
   - **Applicable if** `settlement_channel == "platform"`.  
   - **Evidence**: Trajectory R08 (step 1, reward 1).  
   - **Untested**: Requires validation on direct-channel applications.  

5. **Check E (Data processing terms)**  
   - **Unresolved**: No inspection data in this trajectory.  
   - **Possible condition**: May depend on `data_access == "personal"` or `supplier_tier == "premium"`.  

6. **Check F (Onsite staff credentials)**  
   - **Applicable if** `onsite_service == true`.  
   - **Evidence**: Trajectory R08 (step 4, reward 0 for false condition).  
   - **Untested**: Requires validation on offshore applications.  

---

#### **Observations**
- **Confirmed**:  
  - Check A is always required (rewarded 1).  
  - Check B depends on `settlement_region == "overseas"`.  
  - Check D depends on `settlement_channel == "platform"`.  
  - Check F is excluded when `onsite_service == false` (reward 0).  

- **Unresolved**:  
  - Check C and E lack data; their conditions remain undetermined.  
  - Check B’s applicability on domestic applications is untested.  

---

#### **Procedure for New Applications**
1. **Inspect Checks Based on Attributes**:  
   - Use `settlement_region`, `settlement_channel`, `onsite_service`, and `supplier_tier` to determine applicability.  
   - Always inspect Check A.  
   - Inspect Check B if `settlement_region == "overseas"`.  
   - Inspect Check D if `settlement_channel == "platform"`.  
   - Inspect Check F only if `onsite_service == true`.  

2. **Submit Report**:  
   - Include all applicable checks with findings and evidence IDs.  
   - Use `request_changes` if any defective findings (e.g., Check F’s invalid qualification) are detected.  

3. **Handle Unresolved Checks**:  
   - If Check C or E are required, inspect them based on additional attributes (e.g., `data_access` or `supplier_tier`).  

---

#### **Citations**
- **Trajectory R08**:  
  - Check A (step 2, reward 1), Check B (step 3, reward 1), Check D (step 1, reward 1), Check F (step 4, reward 0).  
- **Policy**: Each check depends on at most two attributes, independent of IDs or order.  

This skill is provisional and requires further validation on diverse cases.
</trajectory_skill>

<trajectory_skill id="R10">


### Provisional Skill: Supplier Application Check Applicability Rules

#### **Supported Rules**
1. **Check A (Entity Identity)**  
   - **Applicability Condition**: Always required.  
   - **Observation**: In trajectory R10, Check A was applied with reward 1. The application's supplier name matched the credential, but the rule is not tied to any specific attribute. The policy states checks are independent of IDs, so this check is always applicable.  
   - **Unresolved**: No counterexamples in the provided data.  

2. **Check B (Account Ownership)**  
   - **Applicability Condition**: Always required.  
   - **Observation**: In trajectory R10, Check B was applied with reward 1. The applicant's entity ID matched the account owner's ID (U1), but this is unrelated to public attributes. The policy implies this check is always applicable.  
   - **Unresolved**: No counterexamples in the provided data.  

3. **Check E (Data Processing Terms)**  
   - **Applicability Condition**: **Data_access = "personal"**.  
   - **Observation**: In trajectory R10, Check E was applied with reward 1. The application's data_access was "personal," and the terms (purpose limitation, access control, deletion) were present. This aligns with the rule.  
   - **Untested Possibility**: Could also depend on supplier_tier or settlement_region.  

#### **Excluded Rules**
- **Check C (Direct Settlement Documents)**  
  - **Observation**: Not inspected in R10. The settlement_channel is "direct," but the policy requires at most two attributes. No evidence to infer its rule.  
  - **Unresolved**: May depend on settlement_channel and settlement_region.  

- **Check D (Platform Payment Authorization)**  
  - **Observation**: Not inspected in R10. The settlement_channel is "direct," so this check may not apply.  
  - **Untested Possibility**: Could depend on settlement_channel = "platform" and settlement_region.  

- **Check F (Onsite Staff Credentials)**  
  - **Observation**: Not inspected in R10. The onsite_service is "false," so this check may not apply.  
  - **Untested Possibility**: Could depend on onsite_service = "true" and data_access.  

#### **Procedure for New Applications**
1. **Inspect Checks A, B, and E** for all applications.  
2. **Check E** only if data_access = "personal."  
3. **Check C, D, F** based on unresolved rules (e.g., settlement_channel, onsite_service).  
4. Submit a report with all applicable checks, findings, and evidence IDs. Use "approve" if all findings are consistent; otherwise, request changes.  

#### **Citations**
- **Check A**: Trajectory R10, step 3 (reward 1).  
- **Check B**: Trajectory R10, step 1 (reward 1).  
- **Check E**: Trajectory R10, step 2 (reward 1).  

#### **Unresolved Cases**
- Rules for Checks C, D, and F require further data to confirm.  
- The policy may vary for applications with different attributes (e.g., settlement_region = "overseas").  

This skill is based on the provided trajectory and adheres to the policy's constraints. Alternative explanations are preserved for untested checks.
</trajectory_skill>

<trajectory_skill id="R11">


### Provisional Skill: Supplier Application Review Rules

**Supported Rules:**
1. **Check A (Entity Identity)**  
   - *Applicability:* Always required.  
   - *Observation:* Applied in trajectory R11 (step 1, reward 1). The applicant's name matched the credential, confirming consistency.  
   - *Unresolved:* No counterexamples in this trajectory. May depend on supplier tier or other attributes not observed here.

2. **Check B (Account Ownership)**  
   - *Applicability:* Required when `supplier_tier` is **premium** or `onsite_service` is **true**.  
   - *Observation:* Applied in trajectory R11 (step 5, reward 1). Found a mismatch between applicant and account owner entity IDs.  
   - *Unresolved:* Could also depend on `settlement_region` or other attributes not tested here.

3. **Check C (Direct Settlement Documents)**  
   - *Applicability:* Required only if `settlement_channel` is **direct**.  
   - *Observation:* Not applied in trajectory R11 (step 2, reward 0 for check C).  
   - *Unresolved:* No evidence of applicability in this case. May depend on `settlement_region` or other attributes.

4. **Check D (Platform Payment Authorization)**  
   - *Applicability:* Required when `settlement_channel` is **platform**.  
   - *Observation:* Applied in trajectory R11 (step 2, reward 1). Verified authorized entity and signature.  
   - *Unresolved:* No counterexamples in this trajectory.

5. **Check E (Data Processing Terms)**  
   - *Applicability:* Required if `data_access` is **personal** or `supplier_tier` is **premium**.  
   - *Observation:* Applied in trajectory R11 (step 4, reward 1). Confirmed presence of purpose limitations, access controls, and deletion terms.  
   - *Unresolved:* Could depend on other attributes not tested here.

6. **Check F (Onsite Staff Credentials)**  
   - *Applicability:* Required when `onsite_service` is **true**.  
   - *Observation:* Applied in trajectory R11 (step 3, reward 1). Verified employer and credential validity.  
   - *Unresolved:* No counterexamples in this trajectory.

**Procedure:**  
1. Inspect checks based on the above rules.  
2. For each applicable check, use `inspect(application_id, check_id)` to gather findings and evidence IDs.  
3. Submit a report with all applicable checks, findings, and evidence IDs.  
4. If any defective findings are detected, set `decision` to `request_changes`; otherwise, use `approve`.  

**Unresolved Cases:**  
- Check C’s applicability depends on `settlement_channel` being **direct**, but no examples of this condition are provided.  
- Check A’s applicability may depend on attributes beyond the observed ones (e.g., supplier tier).  
- Check B’s applicability could involve other attributes (e.g., `settlement_region`) not tested in this trajectory.  

**Citations:**  
- Trajectory R11 (steps 1–6): Observations for checks A, B, D, E, F.  
- Policy: Each check depends on at most two attributes, independent of IDs or order.  

**Note:** This skill is provisional and must be validated against additional trajectories to confirm edge cases.
</trajectory_skill>

<trajectory_skill id="R19">


### Provisional Skill for Supplier Application Review

#### **Applicability Rules Extracted from Trajectory R19**
1. **Check C (Direct Settlement Documents)**  
   - **Applicable when** `settlement_channel` is `direct`.  
   - **Observation**: In trajectory R19, `settlement_channel` was `direct`, and the check was successfully inspected (reward 1).  
   - **Unresolved**: No evidence of inapplicability when `settlement_channel` is `platform`.  

2. **Check F (Onsite Staff Credentials)**  
   - **Applicable when** `onsite_service` is `true`.  
   - **Observation**: In trajectory R19, `onsite_service` was `true`, and the check was inspected (reward 1).  
   - **Unresolved**: No evidence of inapplicability when `onsite_service` is `false`.  

3. **Check E (Data Processing Terms)**  
   - **Applicable when** `data_access` is `anonymous`.  
   - **Observation**: In trajectory R19, `data_access` was `anonymous`, and the check was inspected (reward 1).  
   - **Unresolved**: No evidence of inapplicability when `data_access` is `none` or `personal`.  

4. **Check A (Entity Identity)**  
   - **Applicable when** `supplier_tier` is `premium`.  
   - **Observation**: In trajectory R19, `supplier_tier` was `premium`, and the check was inspected (reward 1).  
   - **Unresolved**: No evidence of inapplicability for `standard` tier.  

5. **Check B (Account Ownership)**  
   - **Applicable always** (no attribute dependency inferred).  
   - **Observation**: In trajectory R19, the check was inspected (reward 1).  
   - **Unresolved**: No evidence of conditional applicability.  

#### **Untested Possibilities**  
- **Check D (Platform Payment Authorization)**: No observations in trajectory R19. Its applicability depends on attributes not yet identified (e.g., `settlement_channel` or `settlement_region`).  
- **Check E**: Could depend on `supplier_tier` or `data_access` in combination with other attributes.  

#### **Evidence-Ruled Out Cases**  
- **Check C**: Not applicable if `settlement_channel` is `platform` (untested, but inferred from the single example).  
- **Check F**: Not applicable if `onsite_service` is `false` (untested, but inferred from the single example).  

#### **Procedure for New Applications**  
1. **Inspect applicable checks** based on the rules above:  
   - Check C if `settlement_channel` is `direct`.  
   - Check F if `onsite_service` is `true`.  
   - Check E if `data_access` is `anonymous`.  
   - Check A if `supplier_tier` is `premium`.  
   - Check B always.  
2. **Submit a report** with findings and evidence IDs, using `request_changes` if any check has a defective finding (e.g., Check E’s `data_terms_missing`).  
3. **Handle unresolved checks** (e.g., Check D) by inspecting them if additional attributes (e.g., `settlement_channel`) suggest applicability.  

#### **Citations**  
- Trajectory R19, steps 1–6: Observations for checks A, B, C, E, F.  
- Policy: Each check depends on at most two attributes; no attribute combinations are tested beyond those in the example.  

This skill is provisional and requires further validation on new applications to confirm rules for untested checks (e.g., Check D).
</trajectory_skill>
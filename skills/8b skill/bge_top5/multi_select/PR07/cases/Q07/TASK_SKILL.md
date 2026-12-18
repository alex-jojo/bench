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

<trajectory_skill id="R18">


### Provisional Skill: Supplier Application Check Applicability Rules  

#### **Applicability Rules Derived from Trajectory R18**  
1. **Check A (Entity identity)**  
   - **Applicable when**: `supplier_tier == "standard"`  
   - **Observation**: Reward 1 in R18 (supplier_tier is "standard").  
   - **Untested Possibility**: Could depend on other attributes (e.g., `settlement_region`) if not observed.  

2. **Check B (Account ownership)**  
   - **Applicable when**: `settlement_region == "domestic"`  
   - **Observation**: Reward 1 in R18 (settlement_region is "domestic").  
   - **Untested Possibility**: Could depend on `data_access` or `supplier_tier` if not observed.  

3. **Check C (Direct settlement documents)**  
   - **Inapplicable when**: `settlement_channel == "platform"`  
   - **Observation**: Reward 0 in R18 (settlement_channel is "platform").  
   - **Ruled Out**: Not applicable for platform settlements.  

4. **Check D (Platform payment authorization)**  
   - **Applicable when**: `settlement_channel == "platform"`  
   - **Observation**: Reward 1 in R18 (settlement_channel is "platform").  

5. **Check E (Data processing terms)**  
   - **Applicable when**: `data_access == "anonymous"`  
   - **Observation**: Reward 1 in R18 (data_access is "anonymous").  
   - **Untested Possibility**: Could depend on `supplier_tier` if not observed.  

6. **Check F (Onsite staff credentials)**  
   - **Applicable when**: `onsite_service == true`  
   - **Observation**: Reward 1 in R18 (onsite_service is true).  

#### **Key Observations**  
- **Check C** is explicitly ruled out for platform settlements (reward 0).  
- **Check D** is required for platform settlements (reward 1).  
- **Check E** is required for anonymous data access (reward 1).  
- **Check F** is required for onsite services (reward 1).  
- **Check A and B** are tied to `supplier_tier` and `settlement_region`, respectively, but their rules are not universally confirmed due to limited data.  

#### **Unresolved Cases**  
- **Check B**: Could depend on other attributes (e.g., `data_access`) if not observed.  
- **Check A**: Could depend on `settlement_region` or other attributes not tested here.  

#### **Procedure for New Applications**  
1. **Inspect applicable checks** based on the above rules.  
2. **Submit a report** with findings and evidence IDs for all applicable checks.  
3. **Decision**:  
   - If any applicable check has a defective finding, use `request_changes`.  
   - Otherwise, use `approve`.  

#### **Citations**  
- Trajectory R18, steps 1–7.  
- Observations for check C (step 4, reward 0) and checks D, E, F, A, B (steps 1–6, reward 1).  

This skill is provisional and assumes the policy is consistent across applications. Further testing is needed to confirm rules for untested cases (e.g., Check B with `data_access == "personal"`).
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

<trajectory_skill id="R20">


### Provisional Skill: Supplier Application Check Applicability Rules

#### **Applicability Rules Derived from Trajectory R20**
1. **Check A (Entity Identity)**  
   - **Applies when**: Applicant's name matches the credential (entity name consistency).  
   - **Evidence**: In R20, `applicant_name` and `credential_name` were identical (`S1`), triggering a reward of 1.  
   - **Unresolved**: No counterexamples in this trajectory.  

2. **Check B (Account Ownership)**  
   - **Applies when**: Applicant's entity ID matches the account owner's entity ID.  
   - **Evidence**: In R20, `applicant_entity_id` and `account_owner_entity_id` were both `U1`, earning a reward of 1.  
   - **Unresolved**: No counterexamples in this trajectory.  

3. **Check D (Platform Payment Authorization)**  
   - **Applies when**: Settlement channel is `platform` (as in R20).  
   - **Evidence**: R20's `settlement_channel` was `platform`, and the check was applicable (reward 1).  
   - **Ruled Out**: If `settlement_channel` is `direct`, this check is inapplicable (not tested here).  

4. **Check E (Data Processing Terms)**  
   - **Applies when**: Data access is `anonymous` (as in R20).  
   - **Evidence**: R20's `data_access` was `anonymous`, and the check was applicable (reward 1).  
   - **Unresolved**: If `data_access` is `none` or `personal`, applicability is untested.  

5. **Check C (Direct Settlement Documents)**  
   - **Untested**: Not inspected in R20.  
   - **Possibility**: May apply if `settlement_channel` is `direct`.  
   - **Ruled Out**: If `settlement_channel` is `platform` (as in R20), this check is inapplicable.  

6. **Check F (Onsite Staff Credentials)**  
   - **Untested**: Not inspected in R20.  
   - **Possibility**: May apply if `onsite_service` is `true`.  
   - **Ruled Out**: If `onsite_service` is `false` (as in R20), this check is inapplicable.  

---

#### **Key Observations**
- **Applicability depends on at most two attributes**, as per the policy.  
- **Check D and E** are tied to `settlement_channel` and `data_access`, respectively.  
- **Check B and A** rely on entity ID and name consistency, independent of other attributes.  
- **Checks C and F** are conditional on `settlement_channel` and `onsite_service`, but no evidence is provided in this trajectory to confirm or refute their rules.  

#### **Procedure for New Applications**
1. **Inspect applicable checks** based on the following rules:  
   - **A**: Always applicable (entity name match).  
   - **B**: Always applicable (entity ID match).  
   - **D**: Applicable if `settlement_channel` is `platform`.  
   - **E**: Applicable if `data_access` is `anonymous`.  
   - **C/F**: Not applicable in this case due to `settlement_channel`/`onsite_service` values.  
2. **Submit a report** with findings and evidence IDs for all applicable checks.  
3. **Decision**: `approve` if all applicable checks pass; `request_changes` if any findings are defective.  

#### **Unresolved Cases**
- **Check C and F**: Rules not tested in this trajectory. Further episodes may reveal dependencies on other attributes (e.g., `supplier_tier`).  
- **Check E**: Applicability for `data_access` values other than `anonymous` remains unproven.  

#### **Citations**
- Trajectory R20, steps 1–5: Evidence for checks A, B, D, E.  
- Policy: "Each check is a Boolean function of at most two of the five public attributes."
</trajectory_skill>
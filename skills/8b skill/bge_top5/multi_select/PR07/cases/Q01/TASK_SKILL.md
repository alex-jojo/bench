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

<trajectory_skill id="R09">


### Provisional Skill: Supplier Application Check Applicability Rules

#### **Applicability Rules Derived from Trajectory R09**
1. **Check C (Direct settlement documents)**  
   - **Applicable if**: `settlement_channel == "direct"`  
   - **Ruled out in this case**: The application's `settlement_channel` is "platform", so this check was **not applicable** (reward 0).  
   - **Untested possibility**: Could depend on other attributes (e.g., `supplier_tier`), but evidence from this case confirms it is **not required** for "platform" settlements.

2. **Check D (Platform payment authorization)**  
   - **Applicable if**: `settlement_channel == "platform"`  
   - **Established in this case**: The application's `settlement_channel` is "platform", so this check was **required** (reward 1).  
   - **Untested possibility**: Could also depend on `settlement_region`, but this case confirms it is **required for platform settlements**.

3. **Check E (Data processing terms)**  
   - **Applicable if**: `data_access != "none"` (i.e., "anonymous" or "personal")  
   - **Established in this case**: The application's `data_access` is "anonymous", so this check was **required** (reward 1).  
   - **Untested possibility**: Could also depend on `supplier_tier`, but this case confirms it is **required for non-"none" data access**.

4. **Check F (Onsite staff credentials)**  
   - **Applicable if**: `onsite_service == true`  
   - **Ruled out in this case**: The application's `onsite_service` is `false`, so this check was **not applicable** (reward 0).  
   - **Untested possibility**: Could depend on `supplier_tier`, but this case confirms it is **not required for off-site services**.

5. **Check A (Entity identity)**  
   - **Applicable in this case**: The applicant's name matched the credential (reward 1).  
   - **Unresolved condition**: No evidence rules out its applicability. It may depend on attributes like `supplier_tier` or `settlement_region`, but this single example **cannot establish a general rule**.  
   - **Untested possibility**: Could be always required or conditional on `supplier_tier` (e.g., "standard" tier).

6. **Check B (Account ownership)**  
   - **Applicable in this case**: The applicant's entity ID matched the account owner's (reward 1).  
   - **Unresolved condition**: No evidence rules out its applicability. It may depend on attributes like `supplier_tier` or `settlement_region`, but this single example **cannot establish a general rule**.  
   - **Untested possibility**: Could be always required or conditional on `supplier_tier` (e.g., "standard" tier).

---

#### **Procedure for Applying Rules**  
1. **Check Applicability**:  
   - Use the rules above to determine which checks are required based on the application's attributes.  
   - For unresolved checks (A and B), inspect them regardless of their apparent applicability, as this case does not provide sufficient evidence to rule out their conditions.  

2. **Inspect Checks**:  
   - For applicable checks (C, D, E, F), inspect them in any order.  
   - For unresolved checks (A, B), inspect them even if their applicability is uncertain.  

3. **Submit Report**:  
   - Include only applicable checks (based on the rules) with their findings and evidence IDs.  
   - Use `approve` if all applicable checks are consistent; otherwise, use `request_changes`.  

---

#### **Unresolved Cases**  
- **Checks A and B**:  
  - This case does not provide enough evidence to determine their conditions. They may depend on attributes not observed (e.g., `supplier_tier`), but this single example **cannot establish a general rule**.  
  - Future cases with varying attributes (e.g., `supplier_tier == "premium"`) may clarify their applicability.  

---

#### **Citations**  
- **Check C**: Trajectory R09, step 6 (reward 0 for "platform" channel).  
- **Check D**: Trajectory R09, step 4 (reward 1 for "platform" channel).  
- **Check E**: Trajectory R09, step 2 (reward 1 for "anonymous" data access).  
- **Check F**: Trajectory R09, step 3 (reward 0 for `onsite_service == false`).  
- **Checks A and B**: Trajectory R09, steps 1 and 5 (reward 1 for name/ID matches).  

This skill is provisional and requires further validation with additional trajectories to confirm rules for unresolved checks.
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
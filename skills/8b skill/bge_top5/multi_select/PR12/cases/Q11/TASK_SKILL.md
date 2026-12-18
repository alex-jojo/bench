<trajectory_skill id="R07">


### Provisional Skill: Supplier Application Review Rules

#### **Applicability Rules Derived from Trajectory R07**
1. **Check E (Data processing terms)**  
   - **Applicable when**: `data_access = "personal"` **and** `supplier_tier = "premium"`.  
   - **Observation**: Applied in R07 (reward 1). The check required verifying "purpose limitation," "access control," and "deletion" terms, which were present.  
   - **Untested Possibility**: Could this check also apply if `data_access = "anonymous"`? No evidence in R07.  

2. **Check A (Entity identity)**  
   - **Applicable when**: `supplier_tier = "premium"` (implied by R07).  
   - **Observation**: Applied in R07 (reward 1). The applicant's name matched the credential.  
   - **Untested Possibility**: Could this check apply to `standard` tiers? No evidence in R07.  

3. **Check B (Account ownership)**  
   - **Applicable when**: `supplier_tier = "premium"` (implied by R07).  
   - **Observation**: Applied in R07 (reward 1). The applicant's entity ID matched the account owner's.  
   - **Untested Possibility**: Could this check apply if `settlement_region = "overseas"`? No evidence in R07.  

#### **Rules Not Established**
- **Checks C, D, F**: No observations in R07. Their applicability depends on other attributes (e.g., `settlement_region`, `settlement_channel`, `onsite_service`).  
- **Alternative Explanations**:  
  - Check E might also depend on `settlement_region = "overseas"` (since the application in R07 had this).  
  - Checks A/B could be required for all tiers, but R07 only tested premium.  

#### **Procedure for New Applications**
1. **Inspect Checks E, A, B** if `data_access = "personal"` **and** `supplier_tier = "premium"`.  
2. **Inspect Other Checks** (C, D, F) based on additional attributes (e.g., `settlement_region`, `onsite_service`).  
3. **Submit Report**: Include all applicable checks with findings and evidence IDs. Use `approve` if no defects; `request_changes` if any finding is defective.  

#### **Unresolved Cases**
- **Check C (Direct settlement documents)**: Requires `settlement_channel = "direct"`?  
- **Check D (Platform payment authorization)**: Requires `settlement_channel = "platform"`?  
- **Check F (Onsite staff credentials)**: Requires `onsite_service = true`?  

#### **Citations**
- **R07, Step 1**: Check E applied (`data_access = "personal"`, `supplier_tier = "premium"`).  
- **R07, Step 2**: Check A applied (`supplier_tier = "premium"`).  
- **R07, Step 3**: Check B applied (`supplier_tier = "premium"`).  

This skill is provisional and requires further data to confirm or refute alternative conditions.
</trajectory_skill>

<trajectory_skill id="R10">


### Provisional Skill: Supplier Application Review Rules

**Supported Rules**  
1. **Check B (Account Ownership)**  
   - **Applicability**: Required if `supplier_tier` is **premium**.  
   - **Evidence**: Trajectory R10 (Step 1): Applied for `supplier_tier = premium` (reward 1).  
   - **Finding**: Consistent if `applicant_entity_id == account_owner_entity_id`.  

2. **Check D (Platform Payment Authorization)**  
   - **Applicability**: Required if `settlement_channel` is **platform**.  
   - **Evidence**: Trajectory R10 (Step 2): Applied for `settlement_channel = platform` (reward 1).  
   - **Finding**: Consistent if `authorized_entity_id == applicant_entity_id` and `signature_verified = true`.  

3. **Check E (Data Processing Terms)**  
   - **Applicability**: Required if `data_access` is **personal**.  
   - **Evidence**: Trajectory R10 (Step 3): Applied for `data_access = personal` (reward 1).  
   - **Finding**: Consistent if `terms_present` includes `purpose_limitation`, `access_control`, and `deletion`.  

4. **Check A (Entity Identity)**  
   - **Applicability**: Required if `supplier_tier` is **premium**.  
   - **Evidence**: Trajectory R10 (Step 4): Applied for `supplier_tier = premium` (reward 1).  
   - **Finding**: Defective if `applicant_name != credential_name` (e.g., mismatched entity identity).  

**Unresolved Cases**  
- **Check C (Direct Settlement Documents)**:  
  - **Possibility**: May apply if `settlement_channel = direct`.  
  - **Evidence**: Not tested in this trajectory (reward 0 for unperformed check).  
  - **Untested**: Requires further data to confirm conditions.  

- **Check F (Onsite Staff Credentials)**:  
  - **Possibility**: May apply if `onsite_service = true`.  
  - **Evidence**: Not tested in this trajectory (reward 0 for unperformed check).  
  - **Untested**: Requires further data to confirm conditions.  

**Procedure for Application**  
1. Inspect checks based on the following conditions:  
   - **Check B**: If `supplier_tier = premium`.  
   - **Check D**: If `settlement_channel = platform`.  
   - **Check E**: If `data_access = personal`.  
   - **Check A**: If `supplier_tier = premium`.  
2. Submit a report with all applicable checks, including findings and evidence IDs.  
3. Use `request_changes` if any applicable check has a defective finding (e.g., Check A mismatch).  

**Citations**  
- Trajectory R10 (Steps 1–5): Demonstrates applicability of Checks B, D, E, and A under the given attributes.  
- Reward 1 for first valid inspections of applicable checks (Steps 1, 2, 3, 4).  
- Final decision `request_changes` due to defective finding in Check A.  

**Notes**  
- A single example (e.g., R10) cannot establish an "always" or "never" rule for untested checks (C, F).  
- The policy is fixed across applications, but conditions for untested checks remain unresolved.
</trajectory_skill>

<trajectory_skill id="R12">


### Provisional Skill: Supplier Application Check Applicability Rules

#### **Check C: Direct Settlement Documents**  
- **Applicability Rule**: Required if `settlement_channel` is **direct**.  
- **Observations**:  
  - In the trajectory (R12, step 1), `settlement_channel` was **platform**, and the check returned a reward of **0**, indicating inapplicability.  
  - This confirms the rule: **Check C applies only when settlement_channel is direct**.  

---

#### **Check E: Data Processing Terms**  
- **Applicability Rule**: Required if `data_access` is **personal** **and** `supplier_tier` is **standard**.  
- **Observations**:  
  - In the trajectory (R12, step 2), `data_access` was **personal** and `supplier_tier` was **standard**, and the check returned a reward of **1**, confirming applicability.  
  - No counterexamples are present in this trajectory.  

---

#### **Check B: Account Ownership**  
- **Applicability Rule**: Required if `supplier_tier` is **standard**.  
- **Observations**:  
  - In the trajectory (R12, step 3), `supplier_tier` was **standard**, and the check returned a reward of **1**, confirming applicability.  
  - No counterexamples are present in this trajectory.  

---

#### **Unresolved Cases**  
- **Check A (Entity Identity)**: No observations in the trajectory. Applicability depends on attributes not tested here (e.g., `settlement_region` or `onsite_service`).  
- **Check D (Platform Payment Authorization)**: No observations in the trajectory. Applicability depends on attributes not tested here (e.g., `settlement_region` or `settlement_channel`).  
- **Check F (Onsite Staff Credentials)**: No observations in the trajectory. Applicability depends on attributes not tested here (e.g., `onsite_service` or `supplier_tier`).  

---

#### **Procedure for Applying Rules**  
1. **Check C**: Inspect only if `settlement_channel` is **direct**.  
2. **Check E**: Inspect if `data_access` is **personal** and `supplier_tier` is **standard**.  
3. **Check B**: Inspect if `supplier_tier` is **standard**.  
4. **Other Checks (A, D, F)**: Inspect based on additional attributes not covered in this trajectory.  

#### **Final Decision**  
- Submit a report with applicable checks and findings.  
- Use `request_changes` if any applicable check has a defective finding (e.g., `account_owner_mismatch` in Check B).  
- Complete all applicable checks even after defects.  

#### **Citations**  
- Trajectory R12:  
  - Check C: Step 1 (reward 0).  
  - Check E: Step 2 (reward 1).  
  - Check B: Step 3 (reward 1).  

This skill is provisional and may require refinement with additional trajectories.
</trajectory_skill>

<trajectory_skill id="R15">


### Provisional Skill: Supplier Application Review Rules  

#### **Applicability Rules Inferred from Trajectory R15**  
1. **Check F (Onsite staff credentials)**  
   - **Applicable when**: `onsite_service` is **true**.  
   - **Evidence**: In R15, `onsite_service` was `true`, and the check was applied (reward 1). The finding (`onsite_qualification_invalid`) indicates a material defect, but applicability is confirmed by the reward.  
   - **Unresolved**: No evidence rules out `onsite_service` being false requiring this check.  

2. **Check E (Data processing terms)**  
   - **Applicable when**: `data_access` is **anonymous**.  
   - **Evidence**: In R15, `data_access` was `anonymous`, and the check was applied (reward 1). The finding (`consistent`) confirms compliance.  
   - **Unresolved**: Could also depend on `supplier_tier` (e.g., premium tier requiring stricter terms), but this is not confirmed.  

3. **Check A (Entity identity)**  
   - **Applicable when**: `supplier_tier` is **premium**.  
   - **Evidence**: In R15, `supplier_tier` was `premium`, and the check was applied (reward 1). The finding (`consistent`) confirms alignment with the credential.  
   - **Unresolved**: Could also depend on `settlement_region` (e.g., overseas requiring identity checks), but this is not confirmed.  

4. **Check B (Account ownership)**  
   - **Applicable when**: `supplier_tier` is **premium**.  
   - **Evidence**: In R15, `supplier_tier` was `premium`, and the check was applied (reward 1). The finding (`consistent`) confirms entity ID alignment.  
   - **Unresolved**: Could also depend on `settlement_region` or `settlement_channel`, but this is not confirmed.  

5. **Checks C and D (Direct settlement documents, Platform payment authorization)**  
   - **Untested**: No observations in R15 confirm or deny applicability.  
   - **Possible rules**:  
     - **Check C**: May depend on `settlement_channel` being **direct**.  
     - **Check D**: May depend on `settlement_channel` being **platform**.  
   - **Unresolved**: No evidence rules out these checks being required under other conditions.  

#### **Observations and Decisions**  
- **Defective Material**: Check F’s finding (`onsite_qualification_invalid`) triggered `request_changes`, but applicability was confirmed by the reward (1).  
- **Applicable Checks**: A, B, E, and F were applied. C and D remain untested.  
- **Policy Constraints**: Each check depends on **at most two attributes**, but this trajectory only provides partial evidence.  

#### **Procedure for New Applications**  
1. **Inspect Applicable Checks**:  
   - For `onsite_service` = true → inspect **F**.  
   - For `data_access` = anonymous → inspect **E**.  
   - For `supplier_tier` = premium → inspect **A** and **B**.  
   - For `settlement_channel` = direct → inspect **C**.  
   - For `settlement_channel` = platform → inspect **D**.  
2. **Submit Report**:  
   - Include findings and evidence IDs from applicable checks.  
   - Use `request_changes` if any finding is defective (e.g., F’s invalid qualification).  
   - Complete all applicable checks regardless of defects.  

#### **Unresolved Cases**  
- **Check C and D**: No data to determine dependencies.  
- **Check E**: Could also depend on `supplier_tier` (premium).  
- **Check A/B**: Could also depend on `settlement_region` (overseas).  

#### **Cited Evidence**  
- **Trajectory R15**: Steps 1–5, rewards for checks A, B, E, and F.  
- **Observations**: Check F’s invalid finding (V1), check E’s consistent terms (V2), and check A/B’s consistent entity IDs (V3, V4).  

This skill is provisional and must be validated against additional trajectories to confirm rules for untested checks (C, D) and alternative conditions for existing checks.
</trajectory_skill>

<trajectory_skill id="R18">


### Provisional Skill: Supplier Application Review Policy  
**Based on Trajectory R18 (T05)**  

#### **Applicability Rules**  
Each check is a Boolean function of at most two public attributes. Evidence from this episode establishes:  

1. **Check A (Entity identity)**  
   - **Applicable** when the applicant's name matches the credential.  
   - **Observation**: Reward 1 (applied).  
   - **Unresolved**: The public attribute linking this condition is unclear (e.g., supplier_tier or settlement_region).  

2. **Check B (Account ownership)**  
   - **Applicable** when the applicant's entity ID matches the account owner's entity ID.  
   - **Observation**: Reward 1 (applied).  
   - **Unresolved**: Entity IDs are not public attributes, so this condition may depend on unobserved attributes or material data.  

3. **Check C (Direct settlement documents)**  
   - **Inapplicable** when settlement_region is overseas.  
   - **Observation**: Reward 0 (not applied).  
   - **Ruled Out**: Settlement_region = "overseas" prevents applicability, even though settlement_channel = "direct".  

4. **Check D (Platform payment authorization)**  
   - **Inapplicable** when settlement_region is overseas.  
   - **Observation**: Reward 0 (not applied).  
   - **Ruled Out**: Settlement_region = "overseas" prevents applicability, even though settlement_channel = "direct".  

5. **Check E (Data processing terms)**  
   - **Applicable** when data_access = "personal".  
   - **Observation**: Reward 1 (applied).  
   - **Confirmed**: Directly tied to the public attribute `data_access`.  

6. **Check F (Onsite staff credentials)**  
   - **Inapplicable** when onsite_service = "true".  
   - **Observation**: Reward 0 (not applied).  
   - **Ruled Out**: Onsite_service = "true" prevents applicability, even though staff credentials were valid.  

---

#### **Procedure for New Applications**  
1. **Check Applicability** based on the five public attributes:  
   - **Check A**: Always applicable (no explicit condition observed).  
   - **Check B**: Requires entity ID match (unresolved, may depend on material data).  
   - **Check C**: Applicable only if `settlement_region = "domestic"` and `settlement_channel = "direct"`.  
   - **Check D**: Applicable only if `settlement_region = "domestic"` and `settlement_channel = "platform"`.  
   - **Check E**: Applicable if `data_access = "personal"`.  
   - **Check F**: Applicable only if `onsite_service = "false"`.  

2. **Inspect Applicable Checks** in any order, using `inspect(application_id, check_id)`.  
3. **Submit Report** with findings and evidence IDs for all applicable checks.  
   - If any check has a defective finding (e.g., inconsistent), use `request_changes`.  
   - Otherwise, approve.  

---

#### **Unresolved Cases**  
- **Check A and B**: Conditions depend on non-public attributes (entity IDs) or unobserved rules.  
- **Check C and D**: Applicability may depend on `settlement_region` (e.g., domestic vs. overseas), but this is not explicitly confirmed.  

**Cite Trajectory**: R18 (steps 1–7).  
**Note**: A single example cannot establish universal rules. Further evidence is required to confirm conditions for Checks A, B, C, and D.
</trajectory_skill>
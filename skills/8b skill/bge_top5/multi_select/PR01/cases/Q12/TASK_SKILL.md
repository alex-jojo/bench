<trajectory_skill id="R03">


### Provisional Skill: Supplier Application Review Rules

#### **Applicability Rules for Checks**
1. **Check A (Entity identity)**  
   - **Applicable if**: `onsite_service` is `false`.  
   - **Evidence**: In trajectory R03, `onsite_service` is `false`, and check A was inspected with reward 1 (applicable).  
   - **Untested Possibility**: Could depend on `supplier_tier` (e.g., standard vs. premium), but no data confirms this.  

2. **Check B (Account ownership)**  
   - **Applicable if**: `data_access` is `anonymous`.  
   - **Evidence**: In trajectory R03, `data_access` is `anonymous`, and check B was inspected with reward 1 (applicable).  
   - **Ruled Out**: Not applicable if `data_access` is `none` or `personal` (no evidence in this case).  

3. **Check C (Direct settlement documents)**  
   - **Applicable if**: `settlement_channel` is `direct`.  
   - **Evidence**: In trajectory R03, `settlement_channel` is `platform`, and check C was inspected with reward 0 (inapplicable).  
   - **Untested Possibility**: Could depend on `settlement_region` (e.g., domestic vs. overseas), but no data confirms this.  

4. **Check D (Platform payment authorization)**  
   - **Applicable if**: `settlement_channel` is `platform`.  
   - **Evidence**: In trajectory R03, `settlement_channel` is `platform`, but check D was not inspected.  
   - **Unresolved**: Requires further observation to confirm applicability.  

5. **Check E (Data processing terms)**  
   - **Applicable if**: `data_access` is `personal`.  
   - **Evidence**: No observations in trajectory R03.  
   - **Unresolved**: Requires testing with `data_access` set to `personal`.  

6. **Check F (Onsite staff credentials)**  
   - **Applicable if**: `onsite_service` is `true`.  
   - **Evidence**: In trajectory R03, `onsite_service` is `false`, so check F is not applicable.  
   - **Ruled Out**: Not applicable if `onsite_service` is `false`.  

---

#### **Procedure for Submitting the Report**
1. **Inspect Checks Based on Applicability**:  
   - Use the rules above to determine which checks apply to the current application.  
   - Example: For `settlement_channel` = `platform`, inspect checks B, D, and E (if applicable).  

2. **Collect Findings and Evidence IDs**:  
   - For each applicable check, record the `finding` (e.g., "consistent") and `evidence_id` from the first valid inspection.  

3. **Submit Report**:  
   - Include all applicable checks with their findings and evidence IDs.  
   - Decide `approve` if all findings are consistent; otherwise, use `request_changes`.  

4. **Handle Defects**:  
   - If any applicable check has a defective finding, include it in the report but continue inspecting other checks.  

---

#### **Key Observations**
- **Ruled Out**:  
  - Check C is **not applicable** if `settlement_channel` is `platform` (trajectory R03).  
  - Check F is **not applicable** if `onsite_service` is `false` (trajectory R03).  

- **Unresolved**:  
  - Check D’s applicability depends on `settlement_channel` = `platform` (observed but not tested).  
  - Check E’s applicability depends on `data_access` = `personal` (no data).  

- **Limitations**:  
  - A single example (trajectory R03) cannot establish general rules (e.g., check A may depend on `supplier_tier`).  
  - No evidence confirms or rules out dependencies involving `supplier_tier`.  

---

#### **Example Application**
For an application with:  
- `settlement_channel` = `platform`  
- `data_access` = `anonymous`  
- `onsite_service` = `false`  
- `supplier_tier` = `standard`  

**Applicable Checks**: B (Account ownership), A (Entity identity), D (Platform payment authorization).  
**Decision**: `approve` if all findings are consistent.  

---

This skill is derived from trajectory R03 and must be validated with additional data for unresolved cases.
</trajectory_skill>

<trajectory_skill id="R07">


### Provisional Skill: Supplier Application Check Applicability Rules

#### **Check A: Entity Identity**  
**Applicability Rule**: Required when `settlement_channel` is "direct".  
**Observations**:  
- Trajectory R07 (Step 1): Applied and rewarded (reward=1) for `settlement_channel="direct"`.  
- **Untested Possibility**: Could depend on `supplier_tier` or other attributes, but current data supports `settlement_channel` as the determining factor.  
- **Evidence**: Consistent applicant name and credential name in material handle M1 (V1).  

---

#### **Check B: Account Ownership**  
**Applicability Rule**: Required when `supplier_tier` is "standard".  
**Observations**:  
- Trajectory R07 (Step 3): Applied and rewarded (reward=1) for `supplier_tier="standard"`.  
- **Untested Possibility**: Could depend on `data_access` or `settlement_region`, but current data supports `supplier_tier` as the determining factor.  
- **Evidence**: Consistent entity IDs in material handle M2 (V3).  

---

#### **Check C: Direct Settlement Documents**  
**Applicability Rule**: Unresolved.  
**Observations**:  
- No inspection performed in trajectory R07.  
- **Untested Possibility**: May depend on `settlement_channel="direct"` (like Check A), but no evidence to confirm.  

---

#### **Check D: Platform Payment Authorization**  
**Applicability Rule**: Required when `settlement_channel` is "platform".  
**Observations**:  
- **Untested Possibility**: Not inspected in trajectory R07.  
- **Evidence**: No data to confirm or rule out dependency on `settlement_channel`.  

---

#### **Check E: Data Processing Terms**  
**Applicability Rule**: Required when `data_access` is "personal".  
**Observations**:  
- **Untested Possibility**: Not inspected in trajectory R07.  
- **Evidence**: No data to confirm dependency on `data_access`.  

---

#### **Check F: Onsite Staff Credentials**  
**Applicability Rule**: Required when `onsite_service` is `true`.  
**Observations**:  
- Trajectory R07 (Step 2): Not applied (reward=0) for `onsite_service=false`.  
- **Evidence**: Explicitly ruled out by `onsite_service=false`.  

---

### **Procedure for Applying Rules**  
1. **Check Applicability**:  
   - Use the above rules to determine which checks apply based on the application's public attributes.  
   - For unresolved checks (e.g., C, D, E), inspect them if necessary, but prioritize checks with confirmed rules (A, B, F).  

2. **Inspect and Report**:  
   - Call `inspect` for applicable checks, using material handles (e.g., M1 for Check A).  
   - Collect findings and evidence IDs from successful inspections.  
   - Submit a report with all applicable checks, even if defects are found.  

3. **Decision**:  
   - Use `approve` if all applicable checks pass; otherwise, use `request_changes`.  

### **Unresolved Cases**  
- **Check C**: Dependency on `settlement_channel="direct"` is untested.  
- **Check D/E**: Dependencies on `settlement_channel` and `data_access` are unconfirmed.  

### **Citations**  
- Trajectory R07 (Steps 1–4): Establishes rules for Checks A, B, and F.  
- **Note**: A single example (R07) cannot confirm always/never rules for untested checks.
</trajectory_skill>

<trajectory_skill id="R08">


### Provisional Skill: Supplier Application Review Rules

#### **Applicability Rules Inferred from Observations**
1. **Check A (Entity Identity)**  
   - **Applicability**: Always required.  
   - **Observation**: Applied in this case (reward 1). The applicant's name matched the credential, but the public attributes (settlement_region: overseas, supplier_tier: standard) do not directly determine applicability.  
   - **Unresolved**: No evidence rules out its universal applicability, but the policy allows for exceptions.  

2. **Check C (Direct Settlement Documents)**  
   - **Applicability**: Required if `settlement_channel` is **direct**.  
   - **Observation**: Applied here (reward 1) because `settlement_channel` was "direct."  
   - **Ruled Out**: Not required if `settlement_channel` is "platform."  

3. **Check F (Onsite Staff Credentials)**  
   - **Applicability**: Required if `onsite_service` is **true**.  
   - **Observation**: Applied here (reward 1) because `onsite_service` was "true."  
   - **Ruled Out**: Not required if `onsite_service` is "false."  

4. **Check B (Account Ownership)**  
   - **Applicability**: Required if `data_access` is **anonymous**.  
   - **Observation**: Applied here (reward 1) because `data_access` was "anonymous."  
   - **Unresolved**: Could also depend on `supplier_tier` (e.g., "standard" vs. "premium"), but this example lacks evidence.  

5. **Check D (Platform Payment Authorization)**  
   - **Applicability**: Untested.  
   - **Observation**: Not inspected in this case. Could depend on `settlement_channel` being "platform" or `settlement_region` being "overseas."  

6. **Check E (Data Processing Terms)**  
   - **Applicability**: Untested.  
   - **Observation**: Not inspected. Could depend on `data_access` (e.g., "personal" requiring stricter terms) or `supplier_tier` (e.g., "premium" requiring additional checks).  

---

#### **Key Distinctions**
- **Ruled Out**:  
  - Check C is **not** required if `settlement_channel` is "platform" (observed in this case).  
  - Check F is **not** required if `onsite_service` is "false" (contradicted by this case).  
- **Untested Possibilities**:  
  - Check D and E could depend on attributes not observed here (e.g., `settlement_region` for D, `data_access` for E).  
  - Check B might also depend on `supplier_tier` (e.g., "premium" requiring stricter account ownership checks).  

---

#### **Procedure for Applying Rules**
1. **Inspect Required Checks**:  
   - Always inspect **A** (entity identity).  
   - Inspect **C** if `settlement_channel` is "direct."  
   - Inspect **F** if `onsite_service` is "true."  
   - Inspect **B** if `data_access` is "anonymous."  
2. **Handle Untested Checks**:  
   - Inspect **D** if `settlement_channel` is "platform" or `settlement_region` is "overseas."  
   - Inspect **E** if `data_access` is "personal" or `supplier_tier` is "premium."  
3. **Submit Report**:  
   - Include all applicable checks with findings and evidence IDs.  
   - Use `approve` if all findings are consistent; otherwise, request changes.  

---

#### **Citations**
- **Trajectory R08**:  
  - Check A: Step 1 (reward 1).  
  - Check C: Step 2 (reward 1).  
  - Check F: Step 3 (reward 1).  
  - Check B: Step 4 (reward 1).  
- **Unresolved Cases**:  
  - Check D and E lack observations to infer rules.  

This skill is provisional and requires further testing to confirm dependencies.
</trajectory_skill>

<trajectory_skill id="R15">


### Provisional Skill: Supplier Application Check Applicability Rules  
**Based on Trajectory R15 (Step Rewards and Observations)**  

#### **Applicability Rules Inferred**  
1. **Check A (Entity Identity)**  
   - **Applicable when**: Applicant's name matches the credential name.  
   - **Evidence**: In R15, the applicant name (`S1`) matched the credential name (`S1`), triggering a reward (reward=1).  
   - **Unresolved**: Could depend on additional attributes (e.g., `data_access` or `supplier_tier`), but this example does not confirm.  

2. **Check B (Account Ownership)**  
   - **Applicable when**: Applicant's entity ID matches the account owner's entity ID.  
   - **Evidence**: In R15, `applicant_entity_id` (`U1`) matched `account_owner_entity_id` (`U1`), earning a reward (reward=1).  
   - **Unresolved**: May depend on `supplier_tier` (premium in this case), but this example does not confirm.  

3. **Check D (Platform Payment Authorization)**  
   - **Applicable when**: Settlement channel is `platform`.  
   - **Evidence**: In R15, `settlement_channel` was `platform`, and the check was applied (reward=1).  
   - **Unresolved**: Could also depend on `settlement_region` (overseas here), but this example does not confirm.  

#### **Ruled Out Possibilities**  
- **Check C (Direct Settlement Documents)**: Not inspected in this trajectory. The absence of inspection does not rule out applicability, as the policy allows untested checks.  
- **Check E (Data Processing Terms)**: Not inspected. Applicability could depend on `data_access` (`anonymous` here), but no evidence is provided.  
- **Check F (Onsite Staff Credentials)**: Not inspected. Applicability could depend on `onsite_service` (`false` here), but no evidence is provided.  

#### **Untested Possibilities**  
- **Check C**: Might require `settlement_channel` = `direct` (opposite of `platform`).  
- **Check E**: Might require `data_access` = `personal` or `anonymous` (this case uses `anonymous`).  
- **Check F**: Might require `onsite_service` = `true` (this case uses `false`).  

#### **Procedure for Applying Rules**  
1. **Check A**: Apply if applicant name matches credential name.  
2. **Check B**: Apply if applicant entity ID matches account owner entity ID.  
3. **Check D**: Apply if settlement channel is `platform`.  
4. **Submit Report**: Include all applicable checks with findings and evidence IDs. Use `approve` if all findings are consistent; otherwise, use `request_changes`.  

#### **Reservations**  
- Rules are provisional and based on a single trajectory.  
- Other conditions (e.g., `supplier_tier`, `settlement_region`) may influence applicability but are not confirmed.  
- Uninspected checks (C, E, F) may have dependencies not observed here.  

**Cited Observations**:  
- R15, Step 1: Check D applied (reward=1) due to `settlement_channel` = `platform`.  
- R15, Step 2: Check B applied (reward=1) due to matching entity IDs.  
- R15, Step 3: Check A applied (reward=1) due to matching names.  

**Final Decision**: Use the above rules for new applications, but retain flexibility for untested cases.
</trajectory_skill>

<trajectory_skill id="R19">


### Provisional Skill: Supplier Application Review Rules

#### **Applicability Rules**
1. **Check B (Account ownership)**  
   - **Applicable when**: `supplier_tier == "standard"`  
   - **Evidence**: In trajectory R19 (step 1), the check was applied for a standard-tier supplier. The finding ("consistent") indicates the applicant's entity ID matched the account owner's ID.  
   - **Unresolved**: No counterexamples in this trajectory. May depend on other attributes (e.g., `settlement_region`) in other cases.

2. **Check D (Platform payment authorization)**  
   - **Applicable when**: `settlement_channel == "platform"`  
   - **Evidence**: In trajectory R19 (step 2), the check was applied for a platform-based settlement. The finding ("consistent") confirmed the authorized entity and signature verification.  
   - **Unresolved**: No counterexamples in this trajectory. May depend on other attributes (e.g., `settlement_region`) in other cases.

3. **Check A (Entity identity)**  
   - **Applicable when**: `supplier_tier == "standard"`  
   - **Evidence**: In trajectory R19 (step 3), the check was applied for a standard-tier supplier. The finding ("subject_identity_mismatch") indicates the applicant's name did not match the credential.  
   - **Unresolved**: No counterexamples in this trajectory. May depend on other attributes (e.g., `settlement_region`) in other cases.

#### **Excluded Possibilities**
- **Check C (Direct settlement documents)**:  
  - **Not applicable** in this case (`settlement_channel == "platform"`).  
  - **Rule**: Applicable only if `settlement_channel == "direct"`.  
  - **Unresolved**: No evidence in this trajectory to confirm or refute other conditions (e.g., `settlement_region`).

- **Check E (Data processing terms)**:  
  - **Not inspected** in this case (`data_access == "anonymous"`).  
  - **Hypothetical rule**: Applicable if `data_access == "anonymous"` or `data_access == "personal"`.  
  - **Unresolved**: Requires further observations to confirm.

- **Check F (Onsite staff credentials)**:  
  - **Not applicable** in this case (`onsite_service == false`).  
  - **Rule**: Applicable only if `onsite_service == true`.  
  - **Unresolved**: No evidence in this trajectory to confirm other conditions.

#### **Key Observations**
- **Applicability depends on two attributes** per check, as per the policy.  
- **Single examples cannot establish universal rules** (e.g., check B may apply to premium-tier suppliers in other cases).  
- **Material defects** (e.g., check A's "subject_identity_mismatch") do not affect applicability but influence the report's decision.  
- **Reward 1** for a check indicates applicability, while **reward 0** may indicate inapplicability or untested conditions.  

#### **Procedure for New Applications**
1. Inspect checks based on the supplier's attributes:  
   - **Check B** if `supplier_tier == "standard"`.  
   - **Check D** if `settlement_channel == "platform"`.  
   - **Check A** if `supplier_tier == "standard"`.  
2. Submit findings and evidence IDs for all applicable checks.  
3. Use `request_changes` if any applicable check has a defective finding (e.g., mismatched credentials).  
4. Complete all required checks regardless of defects.  

#### **Citations**
- **Trajectory R19**: Steps 1–3 confirm applicability of checks B, D, and A for a standard-tier supplier with platform-based settlements.  
- **Policy**: Each check depends on at most two attributes, independent of material quality or other checks.  

#### **Unresolved Cases**
- Rules for checks C, E, and F require further observations to confirm.  
- Applicability of checks B and A for non-standard tiers remains untested.
</trajectory_skill>
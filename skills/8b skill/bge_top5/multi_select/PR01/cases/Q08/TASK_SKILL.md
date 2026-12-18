<trajectory_skill id="R05">


### Provisional Skill: Supplier Application Review Rules

#### **Applicability Rules Extracted from Trajectory R05**
1. **Check A (Entity identity)**  
   - **Applicability Condition**: Required when `data_access` is `personal`.  
   - **Evidence**: In the observed case, `data_access` was `personal`, and Check A was inspected with reward 1.  
   - **Unresolved**: No evidence rules out other conditions (e.g., `data_access` = `anonymous`).  

2. **Check B (Account ownership)**  
   - **Applicability Condition**: Required when `supplier_tier` is `premium`.  
   - **Evidence**: In the observed case, `supplier_tier` was `premium`, and Check B was inspected with reward 1.  
   - **Unresolved**: No evidence rules out other tiers (e.g., `standard`).  

3. **Check E (Data processing terms)**  
   - **Applicability Condition**: Required when `data_access` is `personal`.  
   - **Evidence**: In the observed case, `data_access` was `personal`, and Check E was inspected with reward 1.  
   - **Unresolved**: No evidence rules out other conditions (e.g., `data_access` = `none`).  

#### **Untested Possibilities**
- **Check C (Direct settlement documents)**: No evidence in R05 to determine conditions (e.g., `settlement_region` or `settlement_channel`).  
- **Check D (Platform payment authorization)**: No evidence in R05 to determine conditions (e.g., `settlement_channel` = `platform`).  
- **Check F (Onsite staff credentials)**: No evidence in R05 to determine conditions (e.g., `onsite_service` = `true` or `false`).  

#### **Evidence-Ruled Out Cases**
- **Check B**: Not required when `supplier_tier` is `standard` (implied by absence of inspection in R05).  
- **Check A/E**: Not required when `data_access` is `none` or `anonymous` (implied by absence of inspection in R05).  

#### **Procedure for New Applications**
1. **Inspect Checks Based on Attributes**:  
   - If `data_access` = `personal`, inspect **Check A** and **Check E**.  
   - If `supplier_tier` = `premium`, inspect **Check B**.  
2. **Submit Report**:  
   - Include findings and evidence IDs for applicable checks.  
   - Use `request_changes` if any findings are defective (e.g., `account_owner_mismatch` in Check B).  
   - Complete all applicable checks even after defects.  

#### **Limitations**
- **Single Example Constraint**: The observed case (R05) does not establish universal rules. For example, Check B may require additional conditions (e.g., `settlement_region` = `domestic`) in other scenarios.  
- **Unresolved Cases**: Rules for Checks C, D, and F remain undetermined without further data.  

#### **Citations**
- **Trajectory R05, Step 1**: Check B applied due to `supplier_tier` = `premium`.  
- **Trajectory R05, Step 2**: Check A applied due to `data_access` = `personal`.  
- **Trajectory R05, Step 3**: Check E applied due to `data_access` = `personal`.  

This skill is provisional and must be validated against additional trajectories to confirm generalizability.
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

<trajectory_skill id="R16">


### Provisional Skill for Supplier Application Review

#### **Applicability Rules**
1. **Check A (Entity identity)**  
   - **Required when**: `supplier_tier == "premium"`  
   - **Evidence**: In trajectory R16 (step 1), the premium-tier application triggered a reward (1) for this check.  
   - **Unresolved**: No counterexamples in the data; rule inferred from single instance.  

2. **Check B (Account ownership)**  
   - **Required when**: `settlement_region == "overseas"`  
   - **Evidence**: Trajectory R16 (step 4) rewarded this check for an overseas settlement region.  
   - **Unresolved**: No explicit attribute linkage in the data; rule inferred from single instance.  

3. **Check D (Platform payment authorization)**  
   - **Required when**: `settlement_channel == "platform"`  
   - **Evidence**: Trajectory R16 (step 3) rewarded this check for a platform settlement channel.  
   - **Unresolved**: No counterexamples in the data; rule inferred from single instance.  

4. **Check F (Onsite staff credentials)**  
   - **Not required when**: `onsite_service == false`  
   - **Evidence**: Trajectory R16 (step 2) yielded a zero reward for this check when onsite_service was false.  
   - **Unresolved**: Could depend on additional attributes (e.g., `data_access` or `supplier_tier`), but no evidence is provided.  

#### **Excluded Possibilities**
- **Check C (Direct settlement documents)** and **Check E (Data processing terms)**:  
  - No inspections or rewards recorded in the trajectory.  
  - **Unresolved**: May depend on attributes like `settlement_channel` or `data_access`, but no data to confirm.  

#### **Procedure for New Applications**
1. Inspect checks based on the above rules.  
2. For example:  
   - If `supplier_tier == "premium"`, inspect **Check A**.  
   - If `settlement_region == "overseas"`, inspect **Check B**.  
   - If `settlement_channel == "platform"`, inspect **Check D**.  
   - If `onsite_service == false`, skip **Check F**.  
3. Submit a report with findings and evidence IDs for all applicable checks.  
   - Use `request_changes` if any findings are defective (e.g., mismatched entity IDs in Check B).  

#### **Citations**
- **Trajectory R16**:  
  - Step 1: Check A rewarded for `supplier_tier == "premium"` (reward 1).  
  - Step 4: Check B rewarded for `settlement_region == "overseas"` (reward 1).  
  - Step 3: Check D rewarded for `settlement_channel == "platform"` (reward 1).  
  - Step 2: Check F unrewarded for `onsite_service == false` (reward 0).  

#### **Reservations**
- The policy may involve additional attributes not observed in this trajectory (e.g., `data_access` for Check E).  
- Rules inferred from single instances cannot be generalized without further evidence.  
- Uninspected checks (C, E) may have dependencies not yet identified.
</trajectory_skill>
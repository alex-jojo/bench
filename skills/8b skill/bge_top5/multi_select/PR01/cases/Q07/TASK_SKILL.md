<trajectory_skill id="R01">


### Provisional Skill: Supplier Application Check Applicability Rules

#### **Supported Rules**
1. **Check A (Entity Identity)**  
   - **Applicability**: Always required.  
   - **Attributes**: No explicit dependency identified (rewarded in all observed cases).  
   - **Evidence**: Trajectory R01 (step 3, reward 1).  

2. **Check B (Account Ownership)**  
   - **Applicability**: Required when `supplier_tier` is *standard*.  
   - **Attributes**: `supplier_tier` (standard) and `data_access` (personal).  
   - **Evidence**: Trajectory R01 (step 4, reward 1).  

3. **Check C (Direct Settlement Documents)**  
   - **Applicability**: Required when `settlement_channel` is *direct*.  
   - **Attributes**: `settlement_channel` (direct).  
   - **Evidence**: Trajectory R01 (step 2, reward 1).  

4. **Check D (Platform Payment Authorization)**  
   - **Applicability**: Never required when `settlement_channel` is *direct*.  
   - **Attributes**: `settlement_channel` (direct) excludes applicability.  
   - **Evidence**: Trajectory R01 (step 6, reward 0).  

5. **Check E (Data Processing Terms)**  
   - **Applicability**: Required when `data_access` is *personal*.  
   - **Attributes**: `data_access` (personal).  
   - **Evidence**: Trajectory R01 (step 5, reward 1).  

6. **Check F (Onsite Staff Credentials)**  
   - **Applicability**: Required when `onsite_service` is *true*.  
   - **Attributes**: `onsite_service` (true).  
   - **Evidence**: Trajectory R01 (step 1, reward 1).  

---

#### **Unresolved Cases**
- **Check D**: The zero reward in R01 (step 6) may reflect a policy exclusion for `settlement_channel` = *direct*, but this is not universally confirmed. A single example cannot establish a definitive "never" rule.  
- **Check B**: The dependency on `supplier_tier` = *standard* is inferred but untested for other tiers (e.g., *premium*).  

---

#### **Procedure for New Applications**
1. **Inspect Checks**:  
   - Always inspect **A**, **C**, **E**, and **F**.  
   - Inspect **B** if `supplier_tier` is *standard*.  
   - Skip **D** if `settlement_channel` is *direct*.  

2. **Submit Report**:  
   - Include findings for all applicable checks.  
   - Use `approve` if all findings are consistent; otherwise, use `request_changes`.  

---

#### **Citations**
- **Check D Exclusion**: Trajectory R01 (step 6, reward 0).  
- **Check B Dependency**: Trajectory R01 (step 4, reward 1).  
- **Check C Dependency**: Trajectory R01 (step 2, reward 1).  

This skill is provisional and should be validated against additional trajectories to confirm edge cases.
</trajectory_skill>

<trajectory_skill id="R02">


### Provisional Skill: Supplier Application Check Applicability Rules

#### **Supported Rules**
1. **Check C (Direct settlement documents)**  
   - **Applicability**: Required **only if** `settlement_channel` is `direct`.  
   - **Evidence**: Trajectory R02, Step 3. The application has `settlement_channel: platform`, leading to a reward of `0` (inapplicable).  
   - **Rule**: If `settlement_channel == "direct"`, inspect Check C.  

2. **Check E (Data processing terms)**  
   - **Applicability**: Required **only if** `data_access` is not `none`.  
   - **Evidence**: Trajectory R02, Step 4. The application has `data_access: none`, leading to a reward of `0` (inapplicable).  
   - **Rule**: If `data_access != "none"`, inspect Check E.  

3. **Check D (Platform payment authorization)**  
   - **Applicability**: Required **only if** `settlement_channel` is `platform`.  
   - **Evidence**: Trajectory R02, Step 5. The application has `settlement_channel: platform`, leading to a reward of `1` (applicable).  
   - **Rule**: If `settlement_channel == "platform"`, inspect Check D.  

4. **Check F (Onsite staff credentials)**  
   - **Applicability**: Required **only if** `onsite_service` is `true`.  
   - **Evidence**: Trajectory R02, Step 6. The application has `onsite_service: true`, leading to a reward of `1` (applicable).  
   - **Rule**: If `onsite_service == true`, inspect Check F.  

5. **Check A (Entity identity)**  
   - **Observation**: Reward `1` in Trajectory R02 (Step 1), but **no attribute dependency** is explicitly observed.  
   - **Unresolved**: May be **always required** or dependent on unobserved attributes (e.g., `supplier_name` and `credential_name` matching).  
   - **Rule**: **Unconfirmed**; requires further data.  

6. **Check B (Account ownership)**  
   - **Observation**: Reward `1` in Trajectory R02 (Step 2), but **no attribute dependency** is explicitly observed.  
   - **Unresolved**: May be **always required** or dependent on unobserved attributes (e.g., `applicant_entity_id` and `account_owner_entity_id` matching).  
   - **Rule**: **Unconfirmed**; requires further data.  

---

#### **Distinguished Possibilities**
- **Ruled Out**:  
  - Check C is **not applicable** when `settlement_channel == "platform"` (Trajectory R02, Step 3).  
  - Check E is **not applicable** when `data_access == "none"` (Trajectory R02, Step 4).  

- **Untested**:  
  - Check A and B may depend on attributes not directly tied to the public profile (e.g., entity IDs).  
  - No evidence confirms or denies their dependency on `supplier_tier` or other attributes.  

---

#### **Procedure for New Applications**
1. **Inspect Checks Based on Rules**:  
   - Use the above rules to determine which checks apply (e.g., Check D for `platform` settlements).  
   - Always inspect Check A and B, as their applicability remains unresolved.  

2. **Submit Report**:  
   - Include **only applicable checks** with findings and evidence IDs from inspections.  
   - Use `approve` if all applicable checks pass; otherwise, use `request_changes`.  

3. **Handle Defects**:  
   - Continue inspecting all applicable checks even if defects are found (e.g., Check C’s invalid material).  

---

#### **Citations**
- **Check C**: Trajectory R02, Step 3 (reward `0`).  
- **Check E**: Trajectory R02, Step 4 (reward `0`).  
- **Check D**: Trajectory R02, Step 5 (reward `1`).  
- **Check F**: Trajectory R02, Step 6 (reward `1`).  

**Note**: This skill is provisional and requires validation with additional data to confirm rules for Check A and B.
</trajectory_skill>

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
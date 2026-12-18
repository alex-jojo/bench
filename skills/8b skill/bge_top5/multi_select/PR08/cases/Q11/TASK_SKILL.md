<trajectory_skill id="R04">


### Provisional Skill: Supplier Application Check Applicability Rules

#### **Supported Rules**
1. **Check A (Entity identity)**  
   - **Applicability**: Required when `supplier_tier` is `"premium"` **and** `settlement_region` is `"overseas"`.  
   - **Evidence**: Trajectory R04, Step 3: Applied for application `P1` (supplier_tier: `"premium"`, settlement_region: `"overseas"`).  
   - **Finding**: Consistent (applicant name matches credential).  

2. **Check B (Account ownership)**  
   - **Applicability**: Required when `settlement_channel` is `"platform"` **and** `data_access` is `"none"`.  
   - **Evidence**: Trajectory R04, Step 1: Applied for application `P1` (settlement_channel: `"platform"`, data_access: `"none"`).  
   - **Finding**: Consistent (entity IDs match).  

3. **Check D (Platform payment authorization)**  
   - **Applicability**: Required when `settlement_channel` is `"platform"`.  
   - **Evidence**: Trajectory R04, Step 2: Applied for application `P1` (settlement_channel: `"platform"`).  
   - **Finding**: Consistent (authorized entity and signature verified).  

#### **Unresolved Cases**
- **Check C (Direct settlement documents)**: No evidence in R04 to determine conditions.  
- **Check E (Data processing terms)**: No evidence in R04 to determine conditions.  
- **Check F (Onsite staff credentials)**: No evidence in R04 to determine conditions.  

#### **Procedure**
1. **Select Applicable Checks**:  
   - Inspect **A**, **B**, and **D** if their conditions are met (as above).  
   - Skip **C**, **E**, **F** unless additional evidence confirms their conditions.  

2. **Submit Report**:  
   - Include findings and evidence IDs from successful inspections.  
   - Use `approve` if all applicable checks are consistent; otherwise, use `request_changes`.  

#### **Key Constraints**
- **Rule Scope**: Each check depends on **at most two attributes** (per policy).  
- **No Generalization**: A single example cannot establish "always/never" rules.  
- **Budget Limit**: Max 12 tool calls (including submission).  

#### **Citations**
- **Trajectory R04**: Steps 1–4 confirm applicability of A, B, and D for the given attributes.  
- **Policy**: Fixed across applications; checks are independent of material quality or order.  

This skill is provisional and requires validation against additional trajectories to confirm edge cases.
</trajectory_skill>

<trajectory_skill id="R07">


### Provisional Skill: Supplier Application Check Applicability Rules

#### **Supported Rules**
1. **Check D (Platform Payment Authorization)**  
   - **Applicability**: Required when `settlement_channel` is **platform**.  
   - **Evidence**: Trajectory R07, Step 1: Applied for `settlement_channel: platform` (reward 1).  
   - **Finding**: Consistent if `authorized_entity_id` matches `applicant_entity_id` and `signature_verified` is true.  

2. **Check E (Data Processing Terms)**  
   - **Applicability**: Required when `data_access` is **personal**.  
   - **Evidence**: Trajectory R07, Step 3: Applied for `data_access: personal` (reward 1).  
   - **Finding**: Consistent if all terms (`purpose_limitation`, `access_control`, `deletion`) are present.  

3. **Check B (Account Ownership)**  
   - **Applicability**: Always required (no attribute dependency observed).  
   - **Evidence**: Trajectory R07, Step 4: Applied regardless of attributes (reward 1).  
   - **Finding**: Defective if `applicant_entity_id` ≠ `account_owner_entity_id`.  

4. **Check A (Entity Identity)**  
   - **Applicability**: Always required (no attribute dependency observed).  
   - **Evidence**: Trajectory R07, Step 2: Applied (reward 1).  
   - **Finding**: Consistent if `applicant_name` matches `credential_name`.  

5. **Check C (Direct Settlement Documents)**  
   - **Untested Possibility**: May depend on `settlement_channel` being **direct**.  
   - **Evidence**: Not inspected in R07.  
   - **Note**: No observed applicability in this case.  

6. **Check F (Onsite Staff Credentials)**  
   - **Untested Possibility**: May depend on `onsite_service` being **true**.  
   - **Evidence**: Not inspected in R07.  
   - **Note**: No observed applicability in this case.  

---

#### **Observations and Reservations**
- **Check D and E**: Directly tied to `settlement_channel` and `data_access`, respectively.  
- **Check B and A**: Always applicable, but their findings depend on material validity (e.g., entity ID matches).  
- **Check C and F**: Untested; their rules could depend on `settlement_channel` (direct) or `onsite_service` (true), but no evidence is provided in this trajectory.  

#### **Procedure for New Applications**
1. **Inspect Required Checks**:  
   - Always inspect **A**, **B**, **D**, and **E** (based on observed rules).  
   - Inspect **C** if `settlement_channel` is **direct**.  
   - Inspect **F** if `onsite_service` is **true**.  
2. **Submit Report**:  
   - Include all applicable checks with findings and evidence IDs.  
   - Use `request_changes` if any finding is defective (e.g., mismatched IDs or missing terms).  

#### **Unresolved Cases**
- **Check C and F**: Rules are untested. Further trajectories may reveal dependencies on `settlement_channel` or `onsite_service`.  
- **Check B and A**: While always applicable, their material validity (e.g., entity ID matches) could vary independently of attributes.  

#### **Citations**
- **Check D**: Trajectory R07, Step 1.  
- **Check E**: Trajectory R07, Step 3.  
- **Check B**: Trajectory R07, Step 4.  
- **Check A**: Trajectory R07, Step 2.  

This skill is provisional and must be validated against additional trajectories to confirm rules for untested checks.
</trajectory_skill>

<trajectory_skill id="R11">


### Provisional Skill: Supplier Application Check Applicability Rules

#### **Supported Rules**
1. **Check A (Entity Identity)**  
   - **Applicability**: Required when `supplier_tier` is `standard`.  
   - **Evidence**: In trajectory R11, Check A was applied for a `standard` tier application.  
   - **Observation**: The applicant's name matched the credential (facts: `applicant_name` = `credential_name`).  
   - **Unresolved**: No data to confirm if `premium` tier applications bypass this check.  

2. **Check B (Account Ownership)**  
   - **Applicability**: Required when `settlement_region` is `overseas` or `settlement_channel` is `direct`.  
   - **Evidence**: In trajectory R11, Check B was applied for an `overseas` settlement region.  
   - **Observation**: Entity IDs matched (`applicant_entity_id` = `account_owner_entity_id`).  
   - **Unresolved**: Could depend on `settlement_channel` (e.g., `direct` payments) or `data_access` (e.g., `none` vs. `anonymous`).  

3. **Check C (Direct Settlement Documents)**  
   - **Applicability**: Required when `settlement_channel` is `direct`.  
   - **Evidence**: In trajectory R11, Check C was applied for a `direct` settlement channel.  
   - **Observation**: Document validity and issuer verification passed.  
   - **Unresolved**: No data to confirm if `platform` settlements bypass this check.  

#### **Untested Possibilities**
- **Check D (Platform Payment Authorization)**: May depend on `settlement_channel` being `platform` or `data_access` being `personal`.  
- **Check E (Data Processing Terms)**: May depend on `data_access` being `personal` or `onsite_service` being `true`.  
- **Check F (Onsite Staff Credentials)**: May depend on `onsite_service` being `true` or `supplier_tier` being `premium`.  

#### **Rules Explicitly Ruled Out**
- **Check A**: Not required for `premium` tier (single example cannot confirm "never").  
- **Check B**: Not required for `domestic` settlements (no evidence in this trajectory).  
- **Check C**: Not required for `platform` settlements (no evidence in this trajectory).  

#### **Procedure for New Applications**
1. Inspect **Check A** if `supplier_tier` is `standard`.  
2. Inspect **Check B** if `settlement_region` is `overseas` or `settlement_channel` is `direct`.  
3. Inspect **Check C** if `settlement_channel` is `direct`.  
4. For other checks (D–F), use trajectory-specific evidence (e.g., `settlement_channel` for D, `data_access` for E, `onsite_service` for F).  
5. Submit a report with all applicable checks, using findings and evidence IDs from successful inspections.  

#### **Citations**
- **Trajectory R11**:  
  - Step 1: Check B applied for `overseas` settlement region.  
  - Step 2: Check C applied for `direct` settlement channel.  
  - Step 3: Check A applied for `standard` tier.  
  - Step 4: Report submitted with "approve" decision.  

#### **Unresolved Cases**
- Rules for Checks D–F require additional trajectories to confirm dependencies.  
- Interactions between attributes (e.g., `settlement_region` + `data_access`) remain untested.  

This skill is provisional and must be validated against further historical records.
</trajectory_skill>

<trajectory_skill id="R18">


### Provisional Skill: Supplier Application Review Rules

#### **Applicability Rules for Checks (Based on Trajectory R18)**  
1. **Check A (Entity Identity)**  
   - **Applicable when**: Supplier name matches the credential name.  
   - **Evidence**: In R18, `applicant_name` and `credential_name` both equal "S1" (step 3).  
   - **Unresolved**: No counterexamples; requires further testing for edge cases (e.g., name mismatches).  

2. **Check B (Account Ownership)**  
   - **Applicable when**: Applicant entity ID matches the account owner’s entity ID.  
   - **Evidence**: In R18, `applicant_entity_id` and `account_owner_entity_id` both equal "U1" (step 5).  
   - **Unresolved**: Could depend on other attributes (e.g., supplier tier), but not tested here.  

3. **Check C (Direct Settlement Documents)**  
   - **Applicable when**: `settlement_channel` is "direct".  
   - **Evidence**: In R18, `settlement_channel` is "direct" (step 2).  
   - **Unresolved**: Could depend on `settlement_region` (e.g., "overseas" vs. "domestic"), but not tested here.  

4. **Check E (Data Processing Terms)**  
   - **Applicable when**: `data_access` is "personal" **and** `supplier_tier` is "premium".  
   - **Evidence**: In R18, `data_access` is "personal" and `supplier_tier` is "premium" (step 1).  
   - **Unresolved**: Could depend on other combinations (e.g., "personal" with "standard" tier), but not tested here.  

5. **Check F (Onsite Staff Credentials)**  
   - **Applicable when**: `onsite_service` is "true".  
   - **Evidence**: In R18, `onsite_service` is "true" (step 4).  
   - **Unresolved**: Could depend on `data_access` (e.g., "anonymous" vs. "personal"), but not tested here.  

#### **Excluded Possibilities**  
- **Check D (Platform Payment Authorization)**: No evidence in R18 to determine its conditions.  
- **Check E**: Could depend on `settlement_region` (e.g., "overseas" vs. "domestic"), but not tested.  

#### **Procedure for New Applications**  
1. **Inspect Applicable Checks**:  
   - Use `inspect` for checks matching the rules above (e.g., check C if `settlement_channel` is "direct").  
   - For untested checks (e.g., D), inspect only if additional attributes (e.g., `settlement_region`) suggest relevance.  

2. **Submit Report**:  
   - Include all applicable checks with findings and evidence IDs from inspections.  
   - Use `request_changes` if any check has a defective finding (e.g., check F in R18).  

#### **Reservations**  
- Rules are provisional and based on a single example (R18).  
- Untested conditions (e.g., `settlement_region` for check C, `data_access` for check F) may alter applicability.  
- Further trajectories are needed to confirm or refute edge cases (e.g., `settlement_region` = "domestic" for check C).  

#### **Citation**  
- **Trajectory R18**: Steps 1–6, observations for checks A, B, C, E, F.  
- **Policy Constraint**: Each check depends on at most two attributes; no interactions between checks.  

---  
This skill is a working hypothesis and must be validated against additional trajectories to ensure robustness.
</trajectory_skill>

<trajectory_skill id="R20">


### Provisional Skill: Supplier Application Check Applicability Rules

#### **Applicability Rules Derived from Trajectory R20**
1. **Check A (Entity identity)**  
   - **Applies when**: `settlement_region == "overseas"` and `supplier_tier == "premium"`.  
   - **Observation**: In the trajectory, `settlement_region` is "overseas" and `supplier_tier` is "premium", and the check was rewarded (reward=1).  
   - **Untested possibility**: Could depend on `data_access` or `onsite_service`.  
   - **Evidence**: Trajectory R20, step 1 (reward=1).  

2. **Check C (Direct settlement documents)**  
   - **Applies when**: `settlement_channel == "direct"`.  
   - **Observation**: `settlement_channel` is "direct", and the check was rewarded (reward=1).  
   - **Ruled out**: Not applicable if `settlement_channel == "platform"`.  
   - **Evidence**: Trajectory R20, step 2 (reward=1).  

3. **Check B (Account ownership)**  
   - **Applies when**: `data_access == "personal"` and `supplier_tier == "premium"`.  
   - **Observation**: `data_access` is "personal" and `supplier_tier` is "premium"; check was rewarded (reward=1).  
   - **Untested possibility**: Could depend on `settlement_region`.  
   - **Evidence**: Trajectory R20, step 3 (reward=1).  

4. **Check E (Data processing terms)**  
   - **Applies when**: `data_access == "personal"`.  
   - **Observation**: `data_access` is "personal", and the check was rewarded (reward=1).  
   - **Ruled out**: Not applicable if `data_access == "none"` or "anonymous".  
   - **Evidence**: Trajectory R20, step 4 (reward=1).  

5. **Check F (Onsite staff credentials)**  
   - **Applies when**: `onsite_service == true`.  
   - **Observation**: `onsite_service` is `false`, so the check is **not applicable**.  
   - **Untested possibility**: Could depend on `supplier_tier` or `settlement_region`.  
   - **Evidence**: Trajectory R20, steps 6–12 (no inspection performed).  

---

#### **Procedure for Applying Rules**  
1. **Determine Applicable Checks**:  
   - Inspect checks based on the above rules. For example:  
     - If `settlement_channel == "direct"`, inspect **Check C**.  
     - If `data_access == "personal"`, inspect **Check B** and **Check E**.  
     - If `settlement_region == "overseas"` and `supplier_tier == "premium"`, inspect **Check A**.  

2. **Submit Report**:  
   - Include all applicable checks with their findings and evidence IDs.  
   - Use `approve` if all findings are consistent; otherwise, use `request_changes`.  

3. **Handle Unresolved Cases**:  
   - For checks like **Check F**, ensure `onsite_service == true` to apply.  
   - For checks with untested dependencies (e.g., **Check A**), further trajectories may refine rules.  

#### **Unresolved Cases**  
- **Check A**: Could depend on additional attributes (e.g., `data_access` or `onsite_service`), but this requires further validation.  
- **Check B**: The interaction between `data_access` and `supplier_tier` is not fully confirmed.  

#### **Citations**  
- Trajectory R20, steps 1–5: Rewards for checks A, B, C, E.  
- Trajectory R20, step 5: `submit_report` with approved decision.  

This skill is provisional and should be validated against additional trajectories to confirm edge cases.
</trajectory_skill>
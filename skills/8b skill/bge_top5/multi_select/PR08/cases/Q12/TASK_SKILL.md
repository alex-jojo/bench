<trajectory_skill id="R02">


### Provisional Skill: Supplier Application Check Applicability Rules

#### **Supported Rules**
1. **Check C (Direct settlement documents)**  
   - **Applicability**: `settlement_channel == "direct"`  
   - **Evidence**: In the trajectory, `settlement_channel` was "platform", and the first inspection of check C returned a reward of **0**, indicating inapplicability.  
   - **Unresolved**: No explicit rule for when `settlement_channel` is "direct" was tested in this trajectory.

2. **Check D (Platform payment authorization)**  
   - **Applicability**: `settlement_channel == "platform"`  
   - **Evidence**: The first inspection of check D (reward **1**) confirmed applicability when `settlement_channel` was "platform".  
   - **Unresolved**: No test case exists for `settlement_channel` other than "platform" in this trajectory.

3. **Check E (Data processing terms)**  
   - **Applicability**: `data_access == "anonymous"` or `data_access == "personal"`  
   - **Evidence**: The first inspection of check E (reward **1**) succeeded when `data_access` was "anonymous".  
   - **Unresolved**: No test case for `data_access == "none"` was observed.

4. **Check F (Onsite staff credentials)**  
   - **Applicability**: `onsite_service == true`  
   - **Evidence**: The first inspection of check F (reward **0**) failed when `onsite_service` was `false`, ruling out applicability.  
   - **Unresolved**: No test case for `onsite_service == true` was observed.

5. **Check A (Entity identity)**  
   - **Applicability**: **Unresolved**  
   - **Evidence**: The first inspection of check A (reward **1**) succeeded, but no attribute dependencies were observed.  
   - **Untested Possibility**: May depend on attributes not recorded in this trajectory (e.g., credential type, supplier tier).

6. **Check B (Account ownership)**  
   - **Applicability**: **Unresolved**  
   - **Evidence**: The first inspection of check B (reward **1**) succeeded, but the finding (`account_owner_mismatch`) suggests it depends on entity IDs not explicitly tied to the public attributes.  
   - **Untested Possibility**: May depend on `supplier_tier` or unrecorded attributes.

---

#### **Key Observations**
- **Eliminated Possibilities**:  
  - Check C is **not applicable** when `settlement_channel` is "platform".  
  - Check F is **not applicable** when `onsite_service` is `false`.  
- **Unresolved Cases**:  
  - Checks A and B lack sufficient evidence to determine their applicability rules.  
  - No test cases for `settlement_channel == "direct"` or `data_access == "none"` were observed.  

#### **Procedure for New Applications**
1. **Inspect Applicable Checks**:  
   - Use `settlement_channel` to determine checks C (direct) and D (platform).  
   - Use `data_access` to determine check E (anonymous/personal).  
   - Use `onsite_service` to determine check F (true).  
2. **Handle Uncertain Checks**:  
   - Always inspect checks A and B, as their applicability may depend on unrecorded attributes.  
3. **Submit Report**:  
   - Include only checks with confirmed applicability (C, D, E, F) or unresolved checks (A, B).  
   - Use `request_changes` if any findings are defective (e.g., check B's mismatch).  

#### **Citations**
- **Trajectory R02**:  
  - Check C: Step 4 (reward **0**), Step 1 (reward **1** for check D).  
  - Check F: Step 2 (reward **0**).  
  - Check E: Step 3 (reward **1**).  
  - Check B: Step 6 (reward **1**).  

This skill is provisional and requires further testing to resolve unresolved cases.
</trajectory_skill>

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

<trajectory_skill id="R09">


### Provisional Skill: Supplier Application Review Rules

#### **Applicability Rules Derived from Trajectory R09**
1. **Check D (Platform Payment Authorization)**  
   - **Applicable when**: `settlement_channel == "platform"`  
   - **Evidence**: Trajectory R09 (Step 1) applied Check D for `settlement_channel="platform"`, yielding reward 1.  
   - **Untested Possibility**: Could also depend on `settlement_region`, but no evidence rules this out.  

2. **Check B (Account Ownership)**  
   - **Applicable when**: `supplier_tier == "premium"`  
   - **Evidence**: Trajectory R09 (Step 2) applied Check B for `supplier_tier="premium"`, yielding reward 1.  
   - **Untested Possibility**: Could also depend on `settlement_region` or other attributes, but no evidence rules this out.  

3. **Check F (Onsite Staff Credentials)**  
   - **Applicable when**: `onsite_service == true`  
   - **Evidence**: Trajectory R09 (Step 3) applied Check F for `onsite_service=true`, yielding reward 1.  
   - **Untested Possibility**: Could also depend on `data_access`, but no evidence rules this out.  

4. **Check A (Entity Identity)**  
   - **Applicable when**: `data_access == "none"`  
   - **Evidence**: Trajectory R09 (Step 4) applied Check A for `data_access="none"`, yielding reward 1.  
   - **Untested Possibility**: Could also depend on `settlement_region`, but no evidence rules this out.  

#### **Excluded Checks**
- **Check C (Direct Settlement Documents)**  
  - **Evidence Rules Out**: Not applicable in this case (`settlement_channel="platform"`), but could apply for `settlement_channel="direct"` (untested).  
- **Check E (Data Processing Terms)**  
  - **Evidence Rules Out**: Not applicable here (`data_access="none"`), but could apply for `data_access="personal"` or `data_access="anonymous"` (untested).  

#### **Procedure for New Applications**
1. **Inspect Checks Based on Attributes**:  
   - Apply Check D if `settlement_channel == "platform"`.  
   - Apply Check B if `supplier_tier == "premium"`.  
   - Apply Check F if `onsite_service == true`.  
   - Apply Check A if `data_access == "none"`.  
2. **Submit Report**:  
   - Include all applicable checks with findings and evidence IDs from inspections.  
   - Use `approve` if all findings are consistent; otherwise, use `request_changes`.  
3. **Unresolved Cases**:  
   - Check C and E may apply under different conditions (e.g., `settlement_channel="direct"` or `data_access!="none"`), but no evidence confirms this.  

#### **Key Constraints**
- **No Single Rule**: A single example cannot confirm an "always" or "never" rule.  
- **Preserve Alternatives**: Untested conditions (e.g., `settlement_region` for Check D) remain possible.  
- **Fixed Policy**: Rules apply consistently across all applications, independent of IDs or material quality.  

#### **Citations**
- **Trajectory R09**: Steps 1–5 confirm applicability of Checks D, B, F, and A for the given attributes.  
- **Unresolved**: No evidence addresses Check C or E applicability in this case.  

This skill is provisional and should be validated against additional trajectories to refine rules for untested conditions.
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
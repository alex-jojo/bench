<trajectory_skill id="R07">


### Provisional Skill: Supplier Application Review Policy

#### **Applicability Rules for Checks**
1. **Check A (Entity Identity):**  
   - **Applies if** `supplier_tier` is **premium**.  
   - **Evidence:** In trajectory R07, `supplier_tier` is `premium`, and check A was rewarded (reward=1).  
   - **Untested Possibility:** Could depend on `settlement_region` or `data_access` (e.g., domestic or personal), but evidence rules out this in this case.  

2. **Check B (Account Ownership):**  
   - **Applies if** `settlement_region` is **domestic**.  
   - **Evidence:** In trajectory R07, `settlement_region` is `domestic`, and check B was rewarded (reward=1).  
   - **Untested Possibility:** Could depend on `settlement_channel` (e.g., direct), but evidence rules out this in this case.  

3. **Check C (Direct Settlement Documents):**  
   - **Applies if** `settlement_channel` is **platform**.  
   - **Evidence:** In trajectory R07, `settlement_channel` is `direct` (reward=0), indicating inapplicability.  
   - **Untested Possibility:** Could depend on `data_access` (e.g., personal), but evidence rules out this in this case.  

4. **Check D (Platform Payment Authorization):**  
   - **Applies if** `settlement_channel` is **platform**.  
   - **Evidence:** In trajectory R07, `settlement_channel` is `direct` (reward=0), indicating inapplicability.  
   - **Untested Possibility:** Could depend on `settlement_region`, but evidence rules out this in this case.  

5. **Check E (Data Processing Terms):**  
   - **Applies if** `data_access` is **personal**.  
   - **Evidence:** In trajectory R07, `data_access` is `personal`, and check E was rewarded (reward=1).  
   - **Untested Possibility:** Could depend on `onsite_service` (e.g., true), but evidence rules out this in this case.  

6. **Check F (Onsite Staff Credentials):**  
   - **Applies if** `onsite_service` is **true**.  
   - **Evidence:** In trajectory R07, `onsite_service` is `false` (reward=0), indicating inapplicability.  
   - **Untested Possibility:** Could depend on `supplier_tier`, but evidence rules out this in this case.  

---

#### **Procedure for Applying the Rules**
1. **Inspect Checks Based on Applicability Rules:**  
   - For the current application, evaluate each check against the rules above. For example:  
     - If `supplier_tier` is `premium`, inspect Check A.  
     - If `settlement_region` is `domestic`, inspect Check B.  
     - If `settlement_channel` is `platform`, inspect Checks C and D.  
     - If `data_access` is `personal`, inspect Check E.  
     - If `onsite_service` is `true`, inspect Check F.  

2. **Submit Report:**  
   - Include **all applicable checks** with their findings and evidence IDs.  
   - Use `submit_report` only after inspecting all applicable checks.  
   - If any applicable check has a **defective finding** (e.g., Check E in trajectory R07), use `request_changes`.  

3. **Handle Unresolved Cases:**  
   - If a check’s applicability depends on attributes not fully observed (e.g., `entity_id`), defer to the policy’s fixed rules.  

---

#### **Key Observations**
- **Check E** was applicable (reward=1) despite a defective finding, confirming its dependency on `data_access` being `personal`.  
- **Checks C and D** were ruled out due to `settlement_channel` being `direct`, not `platform`.  
- **Check F** was ruled out due to `onsite_service` being `false`.  
- **Trajectory R07** failed because the report omitted Check E (applicable but unreported), highlighting the need to include all applicable checks.  

#### **Unresolved Cases**
- The role of `settlement_region` in Check B and `supplier_tier` in Check A remains consistent with the observed data, but further testing is required to confirm if other combinations (e.g., `settlement_region=overseas` or `supplier_tier=standard`) affect applicability.  

--- 

**Citation:** Trajectory R07 (steps 1–7), step_reward_guide, and fact definitions.
</trajectory_skill>

<trajectory_skill id="R09">


### Provisional Skill: Supplier Application Review Rules  
**Applicability Rules for Checks (Based on Trajectory R09):**  

1. **Check A (Entity identity):**  
   - **Applicability:** Always required.  
   - **Evidence:** In R09, Check A was inspected first and rewarded (reward=1), indicating it applies regardless of other attributes.  
   - **Observation:** The applicant's name matched the credential (attribute: `supplier_name` vs. `credential_name`).  

2. **Check B (Account ownership):**  
   - **Applicability:** Required if `settlement_channel` is **platform** and `data_access` is **personal**.  
   - **Evidence:** In R09, the application had `settlement_channel: platform` and `data_access: personal`, and Check B was inspected (reward=1). The finding revealed a mismatch between `applicant_entity_id` and `account_owner_entity_id`.  
   - **Untested Possibility:** Could this check also apply to `settlement_region: overseas`? No evidence in R09.  

3. **Check D (Platform payment authorization):**  
   - **Applicability:** Required if `settlement_channel` is **platform**.  
   - **Evidence:** In R09, Check D was inspected (reward=1) due to `settlement_channel: platform`. The authorization entity and signature verification were valid.  

4. **Check E (Data processing terms):**  
   - **Applicability:** Required if `data_access` is **personal**.  
   - **Evidence:** In R09, `data_access: personal` triggered Check E (reward=1). The terms included `purpose_limitation`, `access_control`, and `deletion`.  

5. **Check F (Onsite staff credentials):**  
   - **Applicability:** Required if `onsite_service` is **true**.  
   - **Evidence:** In R09, `onsite_service: true` necessitated Check F (reward=1). The staff’s employer and credential validity were confirmed.  

**Unresolved Cases:**  
- **Check C (Direct settlement documents):** Not inspected in R09. Applicability depends on `settlement_channel: direct`, but no evidence here.  
- **Check B Alternative:** Could `settlement_region: overseas` also trigger Check B? No data to confirm.  

**Procedure for New Applications:**  
1. Inspect **A** (always required).  
2. Inspect **B** if `settlement_channel: platform` and `data_access: personal`.  
3. Inspect **D** if `settlement_channel: platform`.  
4. Inspect **E** if `data_access: personal`.  
5. Inspect **F** if `onsite_service: true`.  
6. Submit a report with findings and decision (`approve` or `request_changes`).  

**Citations:**  
- Trajectory R09, steps 1–6.  
- Observations for Check B (step 4), Check D (step 3), Check E (step 5), and Check F (step 1).  

**Notes:**  
- A single example (R09) cannot establish universal rules.  
- Defective findings (e.g., Check B’s mismatch) do not invalidate applicability.  
- Repeated inspections or zero rewards in other trajectories may refine rules.
</trajectory_skill>

<trajectory_skill id="R12">


### Provisional Skill: Supplier Application Review Rules  

#### **Applicability Rules Inferred from Observations**  
Based on the single trajectory (R12) and its observations, the following rules are provisional and subject to further validation:  

1. **Check A (Entity identity)**  
   - **Applicability**: Always required.  
   - **Observation**: Applied in R12 (reward 1), with a finding of "subject_identity_mismatch" due to a mismatch between the applicant's name and credential.  
   - **Unresolved**: No evidence rules out dependency on attributes like `supplier_tier` or `settlement_region`.  

2. **Check B (Account ownership)**  
   - **Applicability**: Required when `settlement_channel` is **platform**.  
   - **Observation**: Applied in R12 (reward 1), confirming `applicant_entity_id` matches `account_owner_entity_id`.  
   - **Unresolved**: Could depend on `supplier_tier` (standard in R12) or other attributes.  

3. **Check D (Platform payment authorization)**  
   - **Applicability**: Required when `settlement_channel` is **platform**.  
   - **Observation**: Applied in R12 (reward 1), confirming `authorized_entity_id` matches `applicant_entity_id` and signature verification.  
   - **Unresolved**: Could depend on `settlement_region` (overseas in R12) or `data_access` (anonymous in R12).  

#### **Excluded Possibilities**  
- **Check C (Direct settlement documents)**: Not inspected in R12. No evidence rules out dependency on `settlement_channel` (direct vs. platform).  
- **Check E (Data processing terms)**: Not inspected in R12. No evidence rules out dependency on `data_access` (anonymous vs. personal).  
- **Check F (Onsite staff credentials)**: Not inspected in R12. No evidence rules out dependency on `onsite_service` (true vs. false).  

#### **Decision Logic**  
- **Report Submission**: Include all applicable checks (A, B, D) with findings and evidence IDs.  
- **Decision**: Use `request_changes` if any applicable check has a defective finding (e.g., Check A in R12).  
- **Unresolved**: The policy may require additional checks based on unobserved attributes (e.g., `supplier_tier` or `settlement_region`).  

#### **Citations**  
- **Trajectory R12**:  
  - Step 1: `check_id="D"` applied (reward 1).  
  - Step 2: `check_id="B"` applied (reward 1).  
  - Step 3: `check_id="A"` applied (reward 1).  
  - Step 4: Report submitted with `request_changes` due to Check A's defect.  

**Note**: This skill is provisional and requires validation with additional trajectories to confirm dependencies on attributes like `supplier_tier` or `settlement_region`.
</trajectory_skill>

<trajectory_skill id="R13">


### Provisional Skill: Supplier Application Check Applicability Rules

#### **Applicability Rules Inferred from Trajectory R13**
1. **Check D (Platform Payment Authorization)**  
   - **Applicable When**: `settlement_channel == "platform"`  
   - **Evidence**: In trajectory R13, check D was applied to an application with `settlement_channel: "platform"`. The inspection confirmed consistent findings (authorized_entity_id matched applicant_entity_id, signature_verified = true).  
   - **Untested Possibility**: Could this check also apply to `settlement_region: "overseas"`? The example does not clarify.  

2. **Check E (Data Processing Terms)**  
   - **Applicable When**: `data_access == "personal"`  
   - **Evidence**: In trajectory R13, check E was applied to an application with `data_access: "personal"`. The inspection confirmed terms_present included "purpose_limitation", "access_control", and "deletion".  
   - **Untested Possibility**: Could this check also apply to `supplier_tier: "premium"`? The example does not clarify.  

3. **Check A (Entity Identity)**  
   - **Applicable When**: **Unresolved**  
   - **Evidence**: Check A was applied in trajectory R13, but its applicability depends on attributes not explicitly tied to the example (e.g., `supplier_tier` or `settlement_region`). The example shows a "consistent" finding, but no attribute linkage is provided.  
   - **Untested Possibility**: Could this check depend on `settlement_region` or `onsite_service`?  

4. **Check B (Account Ownership)**  
   - **Applicable When**: **Unresolved**  
   - **Evidence**: Check B was applied in trajectory R13, but its applicability depends on attributes not explicitly tied to the example (e.g., `supplier_tier` or `settlement_region`). The example shows a "consistent" finding, but no attribute linkage is provided.  
   - **Untested Possibility**: Could this check depend on `settlement_region` or `data_access`?  

5. **Check C (Direct Settlement Documents)**  
   - **Applicable When**: **Untested**  
   - **Evidence**: Not inspected in trajectory R13. No observations to infer conditions.  

6. **Check F (Onsite Staff Credentials)**  
   - **Applicable When**: **Untested**  
   - **Evidence**: Not inspected in trajectory R13. No observations to infer conditions.  

---

#### **Observations and Rulings**
- **Confirmed Rules**:  
  - Check D is **required when** `settlement_channel == "platform"` (trajectory R13, step 1).  
  - Check E is **required when** `data_access == "personal"` (trajectory R13, step 4).  

- **Ruled Out**:  
  - No evidence in trajectory R13 supports Check C or F being required for any attributes.  
  - No evidence supports Check A or B depending on `settlement_region` or `data_access`.  

- **Unresolved**:  
  - Checks A, B, C, and F require further testing to determine their conditions.  
  - The example does not confirm whether checks A and B are always required or depend on other attributes (e.g., `supplier_tier`).  

---

#### **Procedure for Applying Rules**
1. **Check Applicability**:  
   - For **Check D**, inspect if `settlement_channel == "platform"`.  
   - For **Check E**, inspect if `data_access == "personal"`.  
   - For other checks (A, B, C, F), inspect based on additional attributes (e.g., `supplier_tier`, `settlement_region`) if evidence arises.  

2. **Submit Report**:  
   - Include only applicable checks with findings and evidence IDs from inspections.  
   - Use `approve` if all applicable checks are consistent; otherwise, use `request_changes`.  

3. **Reserve One Call for Submission**:  
   - Ensure the final call is `submit_report` to complete the episode.  

---

#### **Citations**
- **Trajectory R13**:  
  - Step 1: Check D applied for `settlement_channel: "platform"` (reward 1).  
  - Step 4: Check E applied for `data_access: "personal"` (reward 1).  
  - Steps 2 and 3: Checks A and B applied, but no attribute linkage confirmed.  

**Note**: This skill is provisional and requires further testing to resolve ambiguities in Checks A, B, C, and F.
</trajectory_skill>

<trajectory_skill id="R17">


### Provisional Skill: Supplier Review Check Applicability Rules

#### **Supported Rules**
1. **Check D (Platform Payment Authorization)**  
   - **Applicability**: Required when `settlement_channel` is **platform**.  
   - **Evidence**: Trajectory R17 (Step 1) applied Check D for `settlement_channel: platform`.  
   - **Unresolved**: No evidence for other `settlement_channel` values (e.g., direct).  

2. **Check A (Entity Identity)**  
   - **Applicability**: Always required (untested possibility).  
   - **Evidence**: Trajectory R17 (Step 2) applied Check A regardless of attributes.  
   - **Unresolved**: Single example cannot confirm "always" or "never" rules.  

3. **Check F (Onsite Staff Credentials)**  
   - **Applicability**: Required when `onsite_service` is **true**.  
   - **Evidence**: Trajectory R17 (Step 3) applied Check F for `onsite_service: true`.  
   - **Unresolved**: No evidence for `onsite_service: false`.  

4. **Check B (Account Ownership)**  
   - **Applicability**: Required when `supplier_tier` is **premium**.  
   - **Evidence**: Trajectory R17 (Step 4) applied Check B for `supplier_tier: premium`.  
   - **Unresolved**: No evidence for `supplier_tier: standard`.  

5. **Check C (Direct Settlement Documents)**  
   - **Applicability**: Untested.  
   - **Unresolved**: No observations in R17; may depend on `settlement_region` or `settlement_channel`.  

6. **Check E (Data Processing Terms)**  
   - **Applicability**: Untested.  
   - **Unresolved**: No observations in R17; may depend on `data_access` (e.g., `none` or `personal`).  

---

#### **Procedure for Applying Rules**
1. **Check Applicability**:  
   - Use the rules above to determine which checks apply based on the application's attributes.  
   - Example: If `settlement_channel` is **platform**, inspect Check D. If `onsite_service` is **true**, inspect Check F.  

2. **Inspect Checks**:  
   - Call `inspect(application_id, check_id)` for applicable checks.  
   - Collect findings and evidence IDs from valid inspections (reward 1).  

3. **Submit Report**:  
   - Include all applicable checks with their findings and evidence IDs.  
   - Use `submit_report` with `decision: approve` if all findings are consistent; otherwise, use `request_changes`.  

---

#### **Unresolved Cases**
- **Check C and E**: No data from R17 to infer conditions. May depend on untested attributes (e.g., `settlement_region`, `data_access`).  
- **Check A and B**: Single example cannot confirm "always" or "never" rules. Further testing required.  

#### **Citations**
- Trajectory R17 (Steps 1–5): Observations for Check D, A, F, B.  
- Policy: Checks depend on at most two attributes, independent of IDs or material quality.  

This skill is provisional and requires validation with additional trajectories to confirm or refine conditions.
</trajectory_skill>
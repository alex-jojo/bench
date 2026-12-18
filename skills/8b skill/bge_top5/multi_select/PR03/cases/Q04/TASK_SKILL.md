<trajectory_skill id="R05">


### Provisional Skill: Supplier Application Review Rules  

#### **Applicability Rules Derived from Trajectory R05**  
1. **Check D (Platform Payment Authorization)**  
   - **Applicable when** `settlement_channel` is **platform**.  
   - **Evidence**: Trajectory R05 (Step 4): `settlement_channel` is "platform," and the check was rewarded (reward=1).  
   - **Unresolved**: No counterexamples in this trajectory.  

2. **Check F (Onsite Staff Credentials)**  
   - **Applicable when** `onsite_service` is **true** **and** `data_access` is **personal**.  
   - **Evidence**: Trajectory R05 (Step 3): `onsite_service` is "true" and `data_access` is "personal," with reward=1.  
   - **Unresolved**: No counterexamples in this trajectory.  

3. **Check B (Account Ownership)**  
   - **Applicable when** `supplier_tier` is **premium**.  
   - **Evidence**: Trajectory R05 (Step 2): `supplier_tier` is "premium," and the check was rewarded (reward=1).  
   - **Unresolved**: No counterexamples in this trajectory.  

4. **Check E (Data Processing Terms)**  
   - **Applicable when** `data_access` is **personal** **and** `supplier_tier` is **premium**.  
   - **Evidence**: Trajectory R05 (Step 1): `data_access` is "personal" and `supplier_tier` is "premium," with reward=1.  
   - **Unresolved**: No counterexamples in this trajectory.  

5. **Check A (Entity Identity)**  
   - **Applicable always** (no explicit dependency on attributes).  
   - **Evidence**: Trajectory R05 (Step 5): Check was rewarded (reward=1) regardless of attributes.  
   - **Unresolved**: Could depend on other attributes not observed here.  

6. **Check C (Direct Settlement Documents)**  
   - **Unresolved**: No observations in this trajectory. Could depend on `settlement_region` (e.g., "domestic") or `settlement_channel` (e.g., "direct").  

---

#### **Observations and Exclusions**  
- **Check D** is **required when** `settlement_channel` is "platform" (confirmed by reward=1).  
- **Check B** is **required when** `supplier_tier` is "premium" (confirmed by reward=1).  
- **Check F** is **required when** `onsite_service` is "true" **and** `data_access` is "personal" (confirmed by reward=1).  
- **Check E** is **required when** `data_access` is "personal" **and** `supplier_tier` is "premium" (confirmed by reward=1).  
- **Check A** is **always applicable** (no attribute dependency observed).  
- **Check C** is **untested**; its conditions are unresolved.  

---

#### **Procedure for New Applications**  
1. **Inspect applicable checks** based on the above rules (e.g., check D if `settlement_channel` is "platform").  
2. **Submit findings** with evidence IDs from successful inspections.  
3. **Decision**:  
   - **Approve** if all applicable checks are consistent.  
   - **Request changes** if any check has a defective finding (e.g., check B's "account_owner_mismatch").  
4. **Note**: If `settlement_channel` is "direct" or `settlement_region` is "domestic," additional checks (e.g., C) may apply.  

#### **Citations**  
- Trajectory R05 (Steps 1–6): Rewards and findings for checks A, B, D, E, F.  
- Policy: Checks depend on **at most two attributes**, independent of IDs or order.  

#### **Unresolved Cases**  
- Check C's conditions are unknown.  
- Check A's dependency (if any) is not observed in this trajectory.
</trajectory_skill>

<trajectory_skill id="R12">


### Provisional Skill: Supplier Application Review Rules

#### **Applicability Rules**
1. **Check E (Data processing terms)**  
   - **Applicable when** `data_access == "personal"` (observed in trajectory R12).  
   - **Evidence**: Inspected first (step 1), reward 1, and material facts confirmed "purpose_limitation," "access_control," and "deletion" terms.  
   - **Unresolved**: No counterexamples in this trajectory; depends on `data_access` and possibly `supplier_tier` (since `supplier_tier == "standard"` in the case).  

2. **Check A (Entity identity)**  
   - **Applicable always** (observed in trajectory R12).  
   - **Evidence**: Inspected (step 2), reward 1, and facts confirmed applicant name matched credential.  
   - **Unresolved**: No attribute dependency explicitly tied to this check in the data. May depend on attributes not recorded (e.g., supplier name).  

3. **Check B (Account ownership)**  
   - **Applicable always** (observed in trajectory R12).  
   - **Evidence**: Inspected (step 3), reward 1, and facts confirmed entity IDs matched.  
   - **Unresolved**: No attribute dependency explicitly tied to this check in the data. May depend on attributes not recorded (e.g., entity ID logic).  

#### **Excluded Checks**
- **Checks C, D, F**: Not inspected in trajectory R12. No evidence to infer applicability rules.  
- **Untested Possibilities**:  
  - Check C (Direct settlement documents) may depend on `settlement_channel == "direct"` or `settlement_region`.  
  - Check D (Platform payment authorization) may depend on `settlement_channel == "platform"`.  
  - Check F (Onsite staff credentials) may depend on `onsite_service == true`.  

#### **Procedure for New Applications**
1. **Inspect Checks A, B, E** first, as they were applicable in this case.  
2. **Conditionally inspect** C, D, F based on attributes:  
   - C: If `settlement_channel == "direct"`.  
   - D: If `settlement_channel == "platform"`.  
   - F: If `onsite_service == true`.  
3. **Submit report** with all applicable checks, using findings and evidence IDs from inspections.  
4. **Decision**:  
   - `approve` if all applicable checks are consistent.  
   - `request_changes` if any check has a defective finding (e.g., missing terms in E).  

#### **Reservations**
- Rules for checks C, D, F remain unresolved due to lack of historical data.  
- Check A and B may have hidden attribute dependencies not captured in this trajectory.  
- No evidence rules out checks C, D, F; they may apply in other scenarios.  

**Cited Trajectory**: R12 (steps 1–4), where checks A, B, and E were applicable with reward 1.
</trajectory_skill>

<trajectory_skill id="R14">


### Provisional Skill for Supplier Application Review

#### **Applicability Rules Inferred from Trajectory R14**
1. **Check A (Entity identity)**  
   - **Applicable when**: `settlement_channel == "direct"`  
   - **Evidence**: In trajectory R14, the application had `settlement_channel: "direct"` and check A was rewarded (reward=1).  
   - **Unresolved**: No counterexamples in this trajectory. May depend on other attributes (e.g., `settlement_region`) in other cases.  

2. **Check B (Account ownership)**  
   - **Applicable when**: `supplier_tier == "standard"`  
   - **Evidence**: Trajectory R14 used `supplier_tier: "standard"` and check B was rewarded (reward=1).  
   - **Unresolved**: Could also depend on `data_access` (e.g., `data_access == "none"` in this case).  

3. **Check F (Onsite staff credentials)**  
   - **Applicable when**: `onsite_service == true`  
   - **Evidence**: Trajectory R14 had `onsite_service: true` and check F was rewarded (reward=1).  
   - **Unresolved**: May interact with `data_access` or `settlement_region` in other scenarios.  

#### **Excluded Possibilities**
- **Check C (Direct settlement documents)**: Not inspected in R14. Applicability may depend on `settlement_region` or `settlement_channel`, but no evidence.  
- **Check D (Platform payment authorization)**: Not inspected. Applicability likely tied to `settlement_channel` (e.g., "platform") or `settlement_region`, but untested.  
- **Check E (Data processing terms)**: Not inspected. May depend on `data_access` (e.g., "personal" or "anonymous") or `supplier_tier`, but untested.  

#### **Procedure for New Applications**
1. **Check Applicability**:  
   - For `settlement_channel == "direct"`, inspect **Check A**.  
   - For `supplier_tier == "standard"`, inspect **Check B**.  
   - For `onsite_service == true`, inspect **Check F**.  
2. **Submit Report**:  
   - Include all applicable checks with findings and evidence IDs from inspections.  
   - Use `approve` if all applicable checks are valid; otherwise, use `request_changes`.  

#### **Reservations**
- Rules are provisional and based on a single trajectory.  
- Other attribute combinations (e.g., `settlement_region == "overseas"` with `data_access == "none"`) may trigger different checks.  
- No evidence rules out dependencies on more than two attributes, though the policy restricts checks to at most two.  

#### **Citations**
- **Trajectory R14**: Steps 1–3 show checks A, B, and F as applicable under `settlement_channel: "direct"`, `supplier_tier: "standard"`, and `onsite_service: true`.
</trajectory_skill>

<trajectory_skill id="R18">


### Provisional Skill: Supplier Application Check Applicability Rules

#### **Applicability Rules Derived from Observations**
1. **Check A (Entity Identity)**  
   - **Applicable when**: `supplier_tier == "premium"`  
   - **Observation**: Applied in this case (reward 1).  
   - **Untested Possibility**: May also apply to `standard` tiers if data is insufficient.  

2. **Check B (Account Ownership)**  
   - **Applicable when**: `settlement_region == "overseas"`  
   - **Observation**: Applied in this case (reward 1).  
   - **Untested Possibility**: May also apply to `domestic` regions if other attributes (e.g., `data_access`) influence it.  

3. **Check C (Direct Settlement Documents)**  
   - **Applicable when**: `settlement_channel == "direct"`  
   - **Observation**: Applied in this case (reward 1).  
   - **Untested Possibility**: May also apply to `platform` channels if other conditions (e.g., `settlement_region`) interact.  

4. **Check D (Platform Payment Authorization)**  
   - **Applicable when**: `settlement_channel == "platform"`  
   - **Observation**: Not applicable in this case (reward 0).  
   - **Evidence Rules Out**: Direct settlement channels (`settlement_channel == "direct"`) do not trigger this check.  

5. **Check E (Data Processing Terms)**  
   - **Applicable when**: `data_access != "none"` (i.e., `anonymous` or `personal`)  
   - **Observation**: Applied in this case (reward 1).  
   - **Untested Possibility**: May also apply to `none` if additional attributes (e.g., `onsite_service`) override.  

6. **Check F (Onsite Staff Credentials)**  
   - **Applicable when**: `onsite_service == true`  
   - **Observation**: Not applicable in this case (not inspected).  
   - **Untested Possibility**: May also apply to `false` if `supplier_tier` is `premium` (as in this case).  

---

#### **Observations for Recorded Conditions**
- **Applicable Checks**: A, B, C, E.  
- **Inapplicable Checks**: D (due to `settlement_channel == "direct"`), F (due to `onsite_service == false`).  
- **Material Validity**: All inspected checks returned consistent findings (e.g., `signature_verified: true`, `terms_present: ["purpose_limitation", "access_control", "deletion"]`).  

---

#### **Distinguished Possibilities**
- **Rules Out**:  
  - Check D is **not applicable** when `settlement_channel == "direct"` (observed in this case).  
  - Check F is **not applicable** when `onsite_service == false` (observed here).  
- **Unresolved Cases**:  
  - Check A’s applicability to `standard` tiers.  
  - Check B’s applicability to `domestic` regions.  
  - Check E’s behavior when `data_access == "none"`.  

---

#### **Procedure for New Applications**
1. **Inspect Checks Based on Attributes**:  
   - Use `supplier_tier`, `settlement_region`, `settlement_channel`, `data_access`, and `onsite_service` to determine applicable checks.  
   - Example: If `settlement_channel == "platform"`, inspect Check D.  
2. **Submit Report**:  
   - Include only applicable checks with their findings and evidence IDs.  
   - Use `approve` if all findings are consistent; otherwise, use `request_changes`.  

#### **Citations**
- **Trajectory R18, Step 1–6**: Rewards and findings for checks A–E.  
- **Check D**: Reward 0 confirms inapplicability for `settlement_channel == "direct"`.  
- **Check F**: Not inspected, but `onsite_service == false` suggests inapplicability.  

This skill preserves alternative explanations and adheres to the policy of using at most two attributes per check.
</trajectory_skill>

<trajectory_skill id="R19">


### Provisional Skill: Supplier Application Review Rules

#### **Applicability Rules for Checks**
1. **Check A (Entity Identity)**  
   - **Applicable Always**: The check is always required.  
   - **Evidence**: Trajectory R19, Step 4 (reward 1). The applicant's name matched the credential, confirming consistency.  
   - **Public Attributes**: No direct dependency on attributes (e.g., supplier_tier or settlement_region).  

2. **Check B (Account Ownership)**  
   - **Applicable When Account Owner Mismatch Exists**: Requires verification of entity IDs.  
   - **Evidence**: Trajectory R19, Step 3 (reward 1). The applicant's entity ID (`U1`) did not match the account owner's (`U2`).  
   - **Public Attributes**: Not directly tied to listed attributes (e.g., supplier_tier). May depend on hidden entity ID comparisons.  

3. **Check C (Direct Settlement Documents)**  
   - **Inapplicable When Settlement Channel is Direct**: The check is not required for direct payments.  
   - **Evidence**: Trajectory R19, Step 5 (reward 0). Despite consistent findings, the reward indicates inapplicability.  
   - **Public Attributes**: Settlement_channel (`direct`) rules out applicability.  

4. **Check D (Platform Payment Authorization)**  
   - **Inapplicable When Settlement Channel is Direct**: The check is not required for direct payments.  
   - **Evidence**: Trajectory R19, Step 6 (reward 0). The reward confirms inapplicability despite consistent findings.  
   - **Public Attributes**: Settlement_channel (`direct`) rules out applicability.  

5. **Check E (Data Processing Terms)**  
   - **Applicable When Data Access is Personal**: Required for personal data handling.  
   - **Evidence**: Trajectory R19, Step 2 (reward 1). Terms like `purpose_limitation` and `access_control` were present.  
   - **Public Attributes**: Data_access (`personal`) triggers applicability.  

6. **Check F (Onsite Staff Credentials)**  
   - **Inapplicable When Onsite Service is False**: The check is not required for offsite services.  
   - **Evidence**: Trajectory R19, Step 1 (reward 0). The reward indicates inapplicability despite consistent findings.  
   - **Public Attributes**: Onsite_service (`false`) rules out applicability.  

---

#### **Unresolved Cases**
- **Check B**: The applicability depends on entity ID comparisons not explicitly tied to public attributes (e.g., supplier_tier or settlement_region). Further data is needed to generalize.  
- **Check C/D**: The rule for direct settlement channels (inapplicability) is confirmed, but no evidence exists for other channels (e.g., platform).  
- **Check F**: The rule for onsite_service (`false`) is confirmed, but no evidence exists for `true`.  

---

#### **Procedure for Future Applications**
1. **Inspect Checks Based on Attributes**:  
   - Always inspect **Check A**.  
   - Inspect **Check B** if entity ID mismatches are suspected (e.g., based on material handles).  
   - Skip **Check C/D** if settlement_channel is `direct`.  
   - Inspect **Check E** if data_access is `personal`.  
   - Skip **Check F** if onsite_service is `false`.  

2. **Submit Report**:  
   - Include only applicable checks with their findings and evidence IDs.  
   - Use `approve` if all applicable checks are consistent; otherwise, use `request_changes`.  

3. **Handle Defects**:  
   - Continue inspecting other checks even if a defect is found.  
   - Finalize the report on the 12th call (or earlier if submission is triggered).  

---

#### **Citations**
- **Check C/D**: Trajectory R19, Steps 5 and 6 (reward 0).  
- **Check E**: Trajectory R19, Step 2 (reward 1).  
- **Check F**: Trajectory R19, Step 1 (reward 0).  

This skill is provisional and must be validated against additional trajectories to confirm edge cases.
</trajectory_skill>
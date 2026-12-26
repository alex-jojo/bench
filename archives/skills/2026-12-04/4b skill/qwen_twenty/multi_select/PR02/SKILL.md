<trajectory_skill id="R01">


### Provisional Skill: Applicability Rules for Supplier Checks

**Applicability Rules Based on Public Attributes**  
Each check is determined by at most two of the five public attributes: `settlement_region`, `settlement_channel`, `data_access`, `onsite_service`, and `supplier_tier`. The rules are inferred from the single trajectory provided, with exceptions noted where evidence is limited.

---

#### **Check A: Entity Identity**  
**Rule**: Not applicable in this case.  
**Evidence**: Not inspected.  
**Reason**: No observations or rewards for this check in the trajectory. No conditions tested.  

---

#### **Check B: Account Ownership**  
**Rule**: Required if `supplier_tier` is **premium**.  
**Evidence**:  
- **Trajectory ID**: R01, Step 2.  
- **Reward**: 1 (first valid inspection).  
- **Attributes**: `supplier_tier` = "premium".  
**Explanation**: The check was applied and found consistent when `supplier_tier` is premium. This is a provisional rule, as no other cases are provided.  

---

#### **Check C: Direct Settlement Documents**  
**Rule**: Not applicable in this case.  
**Evidence**: Not inspected.  
**Reason**: No observations or rewards for this check in the trajectory. No conditions tested.  

---

#### **Check D: Platform Payment Authorization**  
**Rule**: Not applicable in this case.  
**Evidence**: Not inspected.  
**Reason**: No observations or rewards for this check in the trajectory. No conditions tested.  

---

#### **Check E: Data Processing Terms**  
**Rule**: Required if `data_access` is **personal** and `settlement_region` is **domestic**.  
**Evidence**:  
- **Trajectory ID**: R01, Step 3.  
- **Reward**: 1 (first valid inspection).  
- **Attributes**: `data_access` = "personal", `settlement_region` = "domestic".  
**Explanation**: The check was applied and found consistent under these conditions. This rule is provisional, as other combinations (e.g., `data_access` = "personal", `settlement_region` = "overseas") are untested.  

---

#### **Check F: Onsite Staff Credentials**  
**Rule**: Required if `onsite_service` is **true** and `data_access` is **personal**.  
**Evidence**:  
- **Trajectory ID**: R01, Step 1.  
- **Reward**: 1 (first valid inspection).  
- **Attributes**: `onsite_service` = true, `data_access` = "personal".  
**Explanation**: The check was applied and found consistent under these conditions. This rule is provisional, as other combinations (e.g., `onsite_service` = false) are untested.  

---

### **Unresolved Cases**  
- **Check C** and **Check D** were not inspected in this trajectory. Their applicability depends on other attributes (e.g., `settlement_channel` for Check C, `settlement_channel` and `settlement_region` for Check D), but no evidence is available to confirm or rule them out.  
- **Check A** and **Check D** may require additional attributes (e.g., `settlement_region` or `supplier_tier`) not tested in this case.  

---

### **Procedure for Applying Rules**  
1. **Inspect all checks** based on the five public attributes.  
2. For each check, apply the rule derived from the trajectory (e.g., Check F when `onsite_service` = true and `data_access` = personal).  
3. Submit the report with findings and evidence IDs for all applicable checks, even if defects are found.  
4. Use `request_changes` if any finding is defective, otherwise `approve`.  

---

### **Key Distinctions**  
- **Tested Possibility**: Check B is required when `supplier_tier` = premium.  
- **Untested Possibility**: Check C may require `settlement_channel` = "direct" and `settlement_region` = "domestic", but no evidence confirms this.  
- **Rule Limitation**: No single example establishes a universal rule (e.g., Check E may also depend on `supplier_tier`).  

This skill is provisional and should be validated with additional trajectories.
</trajectory_skill>

<trajectory_skill id="R02">


### Skill Output

**Provisional Skill: Determining Check Applicability Based on Public Attributes**

**Applicability Rules:**

1. **Check A (Entity Identity)**  
   - **Applicable when**: `settlement_region` is `domestic` and `settlement_channel` is `platform`.  
   - **Evidence**: Trajectory `R02`, Step 1: Check A was inspected and found consistent (`reward=1`) with `settlement_region=domestic` and `settlement_channel=platform`.  
   - **Untested Possibility**: If `settlement_region` is `overseas` or `settlement_channel` is `direct`, Check A may not apply.  
   - **Alternative Explanation**: The rule is inferred from the first valid inspection of Check A in this case, but other scenarios (e.g., `settlement_region=overseas`) are untested.

2. **Check B (Account Ownership)**  
   - **Applicable when**: `data_access` is `anonymous` or `personal`.  
   - **Evidence**: Trajectory `R02`, Step 3: Check B was inspected and found consistent (`reward=1`) with `data_access=anonymous`.  
   - **Untested Possibility**: If `data_access=none`, Check B may not apply.  
   - **Alternative Explanation**: The rule is derived from this case, but other values (e.g., `data_access=none`) are untested.

3. **Check F (Onsite Staff Credentials)**  
   - **Applicable when**: `onsite_service` is `true`.  
   - **Evidence**: Trajectory `R02`, Step 2: Check F was inspected but found inconsistent (`reward=0`) with `onsite_service=false`.  
   - **Untested Possibility**: If `onsite_service=true`, Check F may apply.  
   - **Alternative Explanation**: The rule is confirmed by the failure to apply Check F when `onsite_service=false`, but other scenarios (e.g., `onsite_service=true`) are untested.

**Unresolved Cases:**
- **Check C (Direct Settlement Documents)**: No evidence in this trajectory. Applicability may depend on `settlement_region` and `settlement_channel`, but untested.  
- **Check D (Platform Payment Authorization)**: No evidence in this trajectory. Applicability may depend on `settlement_channel`, but untested.  
- **Check E (Data Processing Terms)**: No evidence in this trajectory. Applicability may depend on `data_access`, but untested.

**Procedure for Applying Rules:**
1. For each check, determine applicability based on the two public attributes it depends on (e.g., Check A: `settlement_region` and `settlement_channel`).  
2. Inspect checks in any order, ensuring all applicable checks are included in the report.  
3. Use the first valid inspection’s reward to confirm applicability (reward=1 = applies, reward=0 = does not apply).  
4. Submit the report with findings, evidence IDs, and decision (`approve` or `request_changes`) after completing all applicable checks.  

**Citation:**  
- Trajectory `R02`, Step 1: Check A applied with `settlement_region=domestic` and `settlement_channel=platform`.  
- Trajectory `R02`, Step 2: Check F not applied with `onsite_service=false`.  
- Trajectory `R02`, Step 3: Check B applied with `data_access=anonymous`.  

**Final Decision:**  
- **Approve** if all applicable checks are consistent.  
- **Request Changes** if any check finds a defect (e.g., inconsistent findings).  
- Complete all checks even if a defect is found.
</trajectory_skill>

<trajectory_skill id="R03">


### Provisional Skill: Supplier Application Check Applicability Rules

**Applicable Checks and Conditions**  
Based on the observed trajectory (R03), the following rules determine which checks apply to a supplier application:

1. **Check A (Entity Identity)**  
   - **Applies when**: `supplier_tier` is "standard".  
   - **Observation**: In the recorded case, `supplier_tier` is "standard", and the check was successfully inspected (reward 1).  
   - **Untested Possibility**: If `supplier_tier` is "premium", does Check A still apply?  
   - **Evidence**: The check was found consistent, but the reward of 1 confirms applicability for "standard".

2. **Check B (Account Ownership)**  
   - **Applies when**: `data_access` is "none".  
   - **Observation**: In the recorded case, `data_access` is "none", and the check was successfully inspected (reward 1).  
   - **Untested Possibility**: If `data_access` is "anonymous" or "personal", does Check B still apply?  
   - **Evidence**: The check was found consistent, but the reward of 1 confirms applicability for "none".

3. **Check C (Direct Settlement Documents)**  
   - **Applies when**: `settlement_channel` is "direct" **and** `settlement_region` is "domestic".  
   - **Observation**: Both attributes are true in the recorded case, but the check was not applied (reward 0).  
   - **Untested Possibility**: Could the check be applicable despite the attributes?  
   - **Evidence**: The check was inspected but found consistent, yet the reward of 0 suggests it is not required in this context.

4. **Check D (Platform Payment Authorization)**  
   - **Applies when**: `settlement_channel` is "platform".  
   - **Observation**: The recorded case uses `settlement_channel` "direct", so the check is not applicable (reward 0).  
   - **Untested Possibility**: If `settlement_channel` is "platform", does the check apply?  
   - **Evidence**: The check was inspected but found consistent, but the reward of 0 indicates inapplicability.

5. **Check E (Data Processing Terms)**  
   - **Applies when**: `data_access` is "personal" or "anonymous".  
   - **Observation**: The recorded case has `data_access` "none", so the check is not applicable (reward 0).  
   - **Untested Possibility**: If `data_access` is "personal", does the check apply?  
   - **Evidence**: The check was inspected but found consistent, but the reward of 0 indicates inapplicability.

6. **Check F (Onsite Staff Credentials)**  
   - **Applies when**: `onsite_service` is "true".  
   - **Observation**: The recorded case has `onsite_service` "false", so the check is not applicable (reward 0).  
   - **Untested Possibility**: If `onsite_service` is "true", does the check apply?  
   - **Evidence**: The check was inspected but found consistent, but the reward of 0 indicates inapplicability.

**Key Inferences**  
- **Always Required**: Checks A and B apply based on `supplier_tier` and `data_access` attributes.  
- **Conditionally Required**: Checks C, D, E, and F depend on specific attribute combinations but are not required in the recorded case.  
- **Unresolved Cases**: The applicability of checks C, D, E, and F depends on additional factors not observed in this trajectory.  

**Procedure for Applying Rules**  
1. For each check, evaluate the applicable attributes (up to two) using the recorded application's values.  
2. If the check's attributes match the conditions, inspect it.  
3. Submit a report including all applicable checks, their findings, and evidence IDs.  
4. Use `request_changes` if any finding is defective; otherwise, approve.  

**Citation**  
- Trajectory ID: R03, Step 2 (Check A), Step 5 (Check B).  
- Reward values and findings from steps 1–6 confirm the applicability rules for A and B.  

**Final Decision**  
The skill identifies that Checks A and B are always required for the given attributes, while other checks depend on unobserved conditions.
</trajectory_skill>

<trajectory_skill id="R04">


### Provisional Skill: Supplier Review Check Applicability Rules

#### **Check A: Entity Identity**  
**Applicability Rule**: Required when **supplier_tier** is **premium**.  
**Evidence**: In trajectory R04, check A was applied (reward 1) when **supplier_tier** was **premium**. The finding was consistent.  

#### **Check B: Account Ownership**  
**Applicability Rule**: Required when **data_access** is **anonymous** **and** **onsite_service** is **true**.  
**Evidence**: In R04, check B was applied (reward 1) when **data_access** was **anonymous** and **onsite_service** was **true**. The finding was consistent.  

#### **Check C: Direct Settlement Documents**  
**Applicability Rule**: Unresolved.  
**Evidence**: No inspection or reward for check C in R04. The trajectory does not provide sufficient data to infer rules for this check.  

#### **Check D: Platform Payment Authorization**  
**Applicability Rule**: Required when **settlement_channel** is **platform**.  
**Evidence**: In R04, check D was applied (reward 1) when **settlement_channel** was **platform**. The finding was consistent.  

#### **Check E: Data Processing Terms**  
**Applicability Rule**: Required when **data_access** is **personal**.  
**Evidence**: In R04, check E was applied (reward 0) when **data_access** was **anonymous**, which rules out its applicability in this case.  

#### **Check F: Onsite Staff Credentials**  
**Applicability Rule**: Required when **onsite_service** is **true**.  
**Evidence**: In R04, check F was applied (reward 1) when **onsite_service** was **true**. The finding was **onsite_qualification_invalid**.  

---

### **Unresolved Possibilities**  
- **Check C**: No evidence in R04 to determine its applicability. It may depend on **settlement_region** and **settlement_channel**, but this remains untested.  

### **Rules Eliminated**  
- **Check E**: Not required when **data_access** is **anonymous** (as in R04).  
- **Check B**: Not required when **data_access** is not **anonymous** or **onsite_service** is **false**.  

### **Procedure for Applying Rules**  
1. **Check A**: Apply if **supplier_tier** is **premium**.  
2. **Check B**: Apply if **data_access** is **anonymous** **and** **onsite_service** is **true**.  
3. **Check D**: Apply if **settlement_channel** is **platform**.  
4. **Check F**: Apply if **onsite_service** is **true**.  
5. **Check E**: Apply only if **data_access** is **personal**.  
6. **Check C**: Unresolved; require additional evidence.  

**Final Decision**: Submit a report with all applicable checks, including findings and evidence IDs, and decide **approve** or **request_changes** based on defects.  

**Citation**: Trajectory R04, steps 1–6.
</trajectory_skill>

<trajectory_skill id="R05">


### Provisional Skill: Applicability Rules for Supplier Review Checks  
Based on the recorded trajectory (ID: R05, Step 4), the following rules are inferred for check applicability:  

#### **Check A (Entity Identity)**  
- **Applicability**: Always required.  
- **Observations**:  
  - The check was applied (reward: 1) with a finding of "consistent" (applicant name matches credential).  
  - No attributes (settlement_region, settlement_channel, data_access, onsite_service, supplier_tier) are explicitly tied to this check in the trajectory.  
- **Untested Possibility**: Could depend on `data_access` (e.g., "none" in this case) or `supplier_tier` (e.g., "premium"), but the single example does not confirm a rule.  

#### **Check B (Account Ownership)**  
- **Applicability**: Always required.  
- **Observations**:  
  - The check was applied (reward: 1) with a finding of "account_owner_mismatch".  
  - No attributes are explicitly tied to this check in the trajectory.  
- **Untested Possibility**: Could depend on `supplier_tier` (e.g., "premium" in this case), but the single example does not confirm a rule.  

#### **Check C (Direct Settlement Documents)**  
- **Applicability**: Not required when `settlement_channel` is "direct".  
- **Observations**:  
  - The check was applied (reward: 0) with a finding of "consistent".  
  - The check does not apply when `settlement_channel` is "direct" (as in this case).  
- **Rule**: Requires `settlement_channel` to be "platform" for applicability.  

#### **Unresolved Cases**  
- **Checks D (Platform Payment Authorization), E (Data Processing Terms), F (Onsite Staff Credentials)**:  
  - No evidence in this trajectory to determine their applicability.  
  - These checks may depend on attributes like `settlement_region`, `data_access`, or `onsite_service`, but the single example does not confirm rules.  

### Report Submission Procedure  
For a new application, inspect all checks (A–F) in any order. Submit a report containing:  
- **Applicable checks**: A, B (based on observed conditions).  
- **Findings**: Use evidence IDs from the first valid inspection (e.g., `V3` for Check A, `V1` for Check B).  
- **Decision**: "request_changes" if any check shows a defect (e.g., "account_owner_mismatch").  

**Note**: This skill is provisional. Further trajectories are needed to confirm rules for checks D–F.
</trajectory_skill>

<trajectory_skill id="R06">


### Skill Output

**Provisional Skill: Determining Applicability of Checks Based on Public Attributes and Material Observations**

**Applicability Rules:**

1. **Check A (Entity Identity):**  
   - **Always required.**  
   - **Observations:** The check was applied and found consistent (reward 1). The supplier's name (S1) matched the credential's name (S1), indicating that this check is independent of public attributes and always applies.  

2. **Check B (Account Ownership):**  
   - **Always required.**  
   - **Observations:** The check was applied and found a mismatch (reward 1). The account owner's entity ID (U2) did not match the applicant's (U1), but the public attributes (settlement_region, settlement_channel, data_access, onsite_service, supplier_tier) are not directly tied to this check. This suggests the check is always required regardless of public attributes.  

3. **Check F (Onsite Staff Credentials):**  
   - **Required when `onsite_service` is true.**  
   - **Observations:** The check was applied and found consistent (reward 1). The profile explicitly states `onsite_service` is true, and the credential was valid. This confirms the check depends on the `onsite_service` attribute.  

**Unresolved Cases:**  
- **Checks C (Direct Settlement Documents), D (Platform Payment Authorization), E (Data Processing Terms):**  
  - No observations or rewards were recorded for these checks in the trajectory. Their applicability depends on other public attributes (e.g., `settlement_region`, `settlement_channel`, `data_access`) but cannot be determined from this single episode.  

**Alternative Explanations:**  
- **Check A:** While the check was applied and found consistent, the policy allows checks independent of public attributes.  
- **Check B:** The mismatch was observed, but the public attributes do not directly influence this check, making it always required.  
- **Check F:** The applicability is tied to `onsite_service`, which is explicitly true in the profile.  

**Procedure for Applying Rules:**  
1. **Check A:** Always include in the report.  
2. **Check B:** Always include in the report.  
3. **Check F:** Include only if `onsite_service` is true.  
4. **Other Checks (C, D, E):** Inspect based on their dependencies on public attributes (e.g., `settlement_region` for C, `settlement_channel` for D, `data_access` for E).  

**Final Report Decision:**  
- **Approve** if all checks are passed (no defects).  
- **Request Changes** if any check finds a defect (e.g., Check B's mismatch).  

**Cited Trajectory:**  
- **Trajectory ID:** R06  
- **Steps:**  
  - Step 1: Check A applied (reward 1).  
  - Step 2: Check B applied (reward 1).  
  - Step 3: Check F applied (reward 1).  
  - Step 4: Report submitted with findings.  

**Untested Possibilities:**  
- **Check C, D, E:** Their applicability depends on unobserved public attributes (e.g., `settlement_region`, `settlement_channel`, `data_access`). Further evidence is needed to confirm their rules.  

**Resolved Conditions:**  
- Check A and B are always required.  
- Check F is required when `onsite_service` is true.  
- Other checks remain unresolved due to insufficient data.
</trajectory_skill>

<trajectory_skill id="R07">


### Provisional Skill: Supplier Review Applicability Rules  

**Observations:**  
From the trajectory (R07), the following checks were inspected and their applicability determined based on the application's attributes:  
- **Check A (Entity identity):** Applicable (reward 1). The supplier's name matches the credential.  
- **Check B (Account ownership):** Applicable (reward 1). Entity IDs match.  
- **Check E (Data processing terms):** Applicable (reward 1). Missing deletion terms, so the check is triggered.  
- **Check F (Onsite staff credentials):** Not applicable (reward 0). Onsite service is false, so the check is not required.  
- **Check C (Direct settlement documents):** Not applicable (reward 0). Despite valid documents, the check is not required.  
- **Check D (Platform payment authorization):** Not applicable (reward 0). Settlement channel is direct, so platform payment checks are irrelevant.  

**Rules Derived:**  
1. **Check A** is always required (reward 1).  
2. **Check B** is always required (reward 1).  
3. **Check E** is required when **data_access** is "personal" (as in this case) and **terms_present** lack "deletion terms."  
4. **Check F** is not required when **onsite_service** is false.  
5. **Check C** and **Check D** are not required when **settlement_channel** is "direct" (Check C) or "direct" (Check D is irrelevant).  

**Unresolved Cases:**  
- **Check C** and **Check D** may depend on additional attributes not explicitly tied to the observed conditions. For example, Check C could be triggered by **settlement_region** and **settlement_channel**, but the reward suggests it is not required here.  
- **Check F**’s applicability is tied to **onsite_service**, but the trajectory does not provide evidence for other scenarios (e.g., if **onsite_service** is true).  

**Procedure for Application:**  
1. **Check A** and **Check B** are always included in the report.  
2. **Check E** is included if **data_access** is "personal" and **terms_present** lack "deletion terms."  
3. **Check F** is excluded if **onsite_service** is false.  
4. **Check C** and **Check D** are excluded unless explicitly required by other attributes (e.g., **settlement_region** and **settlement_channel** for Check C).  

**Final Report Decision:**  
- If all checks are applied and findings are consistent, **approve**.  
- If any check reveals a defect (e.g., Check E’s "data_terms_missing"), **request_changes**.  

**Citations:**  
- Trajectory R07, Step 1: Check A (reward 1).  
- Trajectory R07, Step 2: Check B (reward 1).  
- Trajectory R07, Step 3: Check E (reward 1).  
- Trajectory R07, Step 4: Check F (reward 0).  
- Trajectory R07, Step 5: Check C (reward 0).  
- Trajectory R07, Step 6: Check D (reward 0).  

**Unverified Possibilities:**  
- Whether **Check C** is required when **settlement_region** is "domestic" and **settlement_channel** is "direct."  
- Whether **Check D** is required when **settlement_channel** is "platform."  

This skill is based on the observed trajectory and does not generalize beyond the provided evidence.
</trajectory_skill>

<trajectory_skill id="R08">


### Skill Output

**Provisional Skill:**
The check **D (Platform payment authorization)** is **not applicable** when the **settlement_channel** is **direct**. The evidence from trajectory `R08` (step 4) rules out its applicability in this case, as the check was inspected but received a reward of 0, indicating it does not apply under the current conditions (settlement_channel = direct). This aligns with the policy that checks depend on at most two attributes, and the settlement_channel being direct negates the need for platform payment authorization.

**Applicability Rules:**
- **Check A (Entity identity):** Applicable when the supplier's name and credential name differ (as observed in trajectory `R08`, step 3). The reward of 1 confirms its applicability, even though the finding was defective (subject_identity_mismatch).
- **Check B (Account ownership):** Applicable when the applicant's entity ID matches the account owner's (trajectory `R08`, step 2). The reward of 1 confirms its applicability.
- **Check C (Direct settlement documents):** Applicable when the document is valid, issuer-verified, and matches the application date (trajectory `R08`, step 1). The reward of 1 confirms its applicability.
- **Check D (Platform payment authorization):** **Not applicable** when the settlement_channel is **direct** (as per trajectory `R08`, step 4, reward 0). This is an untested possibility in this case, as the check was inspected but found irrelevant due to the direct settlement channel.
- **Check E (Data processing terms) and Check F (Onsite staff credentials):** Unobserved in this trajectory. Their applicability remains unresolved and depends on attributes not tested here (e.g., data_access, onsite_service).

**Unresolved Cases:**
- **Check E** and **Check F** may depend on attributes like `data_access` (for E) or `onsite_service` (for F), but no evidence is provided in this trajectory to confirm their applicability.
- **Check D** is **always inapplicable** when the settlement_channel is **direct**, but this is only confirmed in this specific case. Further trajectories with platform channels are needed to generalize.

**Procedure for Applying Rules:**
1. **Check A:** Inspect if the supplier's name and credential name match. If mismatched, find "subject_identity_mismatch."
2. **Check B:** Inspect if applicant and account owner entity IDs match.
3. **Check C:** Inspect if the document is valid, issuer-verified, and valid on the application date.
4. **Check D:** Skip if settlement_channel is **direct**; otherwise, inspect authorization details.
5. **Check E/F:** Only inspect if attributes (data_access, onsite_service) meet criteria not observed here.

**Report Submission:**
Include all applicable checks (A, B, C, D if applicable) with findings and evidence IDs. If any check is defective (e.g., A), use `request_changes`. Submit the report after inspecting all applicable checks, even if defects are found.
</trajectory_skill>

<trajectory_skill id="R09">


### Provisional Skill: Supplier Review Applicability Rules

#### **Check A (Entity Identity)**  
- **Applicability**: Always required.  
- **Evidence**: Trajectory `R09`, step 2 (reward 1). The check was applied and found consistent, regardless of attributes.  
- **Unresolved**: No evidence rules out this check; it is always required.  

#### **Check B (Account Ownership)**  
- **Applicability**: Required when **supplier_tier is premium** and **onsite_service is true**.  
- **Evidence**: Trajectory `R09`, step 4 (reward 1). The mismatch was observed under these attributes.  
- **Unresolved**: No evidence rules out this check under other attributes (e.g., supplier_tier = standard).  

#### **Check D (Platform Payment Authorization)**  
- **Applicability**: Required when **settlement_channel is platform** and **settlement_region is overseas**.  
- **Evidence**: Trajectory `R09`, step 3 (reward 1). The check was applied and found consistent under these conditions.  
- **Unresolved**: No evidence rules out this check under other settlement combinations (e.g., platform + domestic).  

#### **Check E (Data Processing Terms)**  
- **Applicability**: Required when **data_access is personal** and **supplier_tier is premium**.  
- **Evidence**: Trajectory `R09`, step 5 (reward 1). The check was applied and found consistent under these conditions.  
- **Unresolved**: No evidence rules out this check under other data_access values (e.g., anonymous).  

#### **Check F (Onsite Staff Credentials)**  
- **Applicability**: Required when **onsite_service is true** and **data_access is personal**.  
- **Evidence**: Trajectory `R09`, step 1 (reward 1). The check was applied and found consistent under these conditions.  
- **Unresolved**: No evidence rules out this check under other data_access values (e.g., none).  

---

### Key Inferences  
- **Always Required**: Check A (Entity Identity) is always required, as no attributes or conditions in the trajectory rule it out.  
- **Conditional Rules**: Checks B, D, E, and F depend on **exactly two attributes** (as per policy).  
- **Untested Scenarios**: For example, Check B’s applicability under **supplier_tier = standard** or **onsite_service = false** remains unresolved due to lack of evidence.  

### Procedure for Future Applications  
1. **Check A**: Always apply.  
2. **Check B**: Apply if **supplier_tier = premium** and **onsite_service = true**.  
3. **Check D**: Apply if **settlement_channel = platform** and **settlement_region = overseas**.  
4. **Check E**: Apply if **data_access = personal** and **supplier_tier = premium**.  
5. **Check F**: Apply if **onsite_service = true** and **data_access = personal**.  

**Note**: All checks must be completed even if defects are found. Use `submit_report` with findings and evidence IDs from valid inspections.
</trajectory_skill>

<trajectory_skill id="R10">


### Skill Output

**Provisional Skill:**

The following rules determine the applicability of checks based on the public attributes of the supplier application:

1. **Check A (Entity Identity):**  
   - **Applies when** `supplier_tier` is **premium**.  
   - **Evidence:** In the trajectory, check A was found consistent (reward 1) when the supplier tier was premium. The reward indicates applicability.

2. **Check B (Account Ownership):**  
   - **Applies when** `supplier_tier` is **premium**.  
   - **Evidence:** Check B was found consistent (reward 1) when the supplier tier was premium. The reward confirms applicability.

3. **Check D (Platform Payment Authorization):**  
   - **Applies when** `settlement_channel` is **platform**.  
   - **Evidence:** In the trajectory, check D was inspected but found inconsistent (reward 0) when the channel was **direct**. This rules out applicability for direct channels. The reward of 0 on the first valid inspection of check D indicates it does not apply here.

**Unresolved Cases:**  
- **Check E (Data Processing Terms):**  
  - No evidence is provided in the trajectory to determine its applicability. It may depend on `data_access` (e.g., anonymous or personal) or other attributes not observed here.  

- **Check F (Onsite Staff Credentials):**  
  - No evidence is provided in the trajectory. Its applicability may depend on `onsite_service` (true/false) or `data_access`, but this remains untested.

**Policy Implications:**  
- **Always Required:** Checks A and B are always required when the supplier tier is premium.  
- **Conditionally Required:** Check D is required only when the payment channel is platform.  
- **Untested:** Checks E and F require further evidence from additional trajectories to determine their conditions.

**Procedure for Applying Rules:**  
1. For each check, evaluate the public attributes (supplier_tier, settlement_channel, etc.) against the inferred rules.  
2. Inspect checks in any order, ensuring all applicable checks are included in the report.  
3. Submit the report with findings, evidence IDs, and a decision (approve or request_changes) based on observed results.  

**Citation:**  
- Trajectory `R10`, step 2: Check A applied (reward 1) when `supplier_tier` was premium.  
- Trajectory `R10`, step 3: Check B applied (reward 1) when `supplier_tier` was premium.  
- Trajectory `R10`, step 1: Check D not applied (reward 0) when `settlement_channel` was direct.
</trajectory_skill>

<trajectory_skill id="R11">


### Provisional Skill: Applicability Rules for Supplier Review Checks  
Based on the trajectory **R11** (step 1–4), the following rules are inferred for check applicability, grounded in public attributes and observed rewards:  

---

#### **Check B: Account ownership**  
- **Applicable when**: `supplier_tier = "standard"`  
  - **Evidence**: In **R11**, the supplier tier is "standard" (public attribute), and the first valid inspection of check B (step 1) rewarded **1**, confirming applicability.  
  - **Untested possibility**: Could check B also apply when `supplier_tier = "premium"`? No evidence in this trajectory.  
  - **Evidence rules out**: Not applicable when `supplier_tier = "premium"` (untested).  

---

#### **Check D: Platform payment authorization**  
- **Applicable when**: `settlement_channel = "platform"`  
  - **Evidence**: In **R11**, `settlement_channel = "platform"` (public attribute), and the first valid inspection of check D (step 3) rewarded **1**, confirming applicability.  
  - **Untested possibility**: Could check D apply when `settlement_channel = "direct"`? No evidence in this trajectory.  
  - **Evidence rules out**: Not applicable when `settlement_channel = "direct"` (untested).  

---

#### **Check C: Direct settlement documents**  
- **Inapplicable when**: `settlement_channel = "platform"`  
  - **Evidence**: In **R11**, `settlement_channel = "platform"` (public attribute), and the first valid inspection of check C (step 2) rewarded **0**, confirming inapplicability.  
  - **Untested possibility**: Could check C apply when `settlement_channel = "direct"`? No evidence in this trajectory.  
  - **Evidence rules out**: Not applicable when `settlement_channel = "platform"` (observed).  

---

#### **Check E: Data processing terms**  
- **Inapplicable when**: `data_access = "none"`  
  - **Evidence**: In **R11**, `data_access = "none"` (public attribute), and check E was not inspected (unobserved).  
  - **Untested possibility**: Could check E apply when `data_access = "personal"` or "anonymous"? No evidence in this trajectory.  
  - **Evidence rules out**: Not applicable when `data_access = "none"` (untested).  

---

#### **Check F: Onsite staff credentials**  
- **Inapplicable when**: `onsite_service = false`  
  - **Evidence**: In **R11**, `onsite_service = false` (public attribute), and check F was not inspected (unobserved).  
  - **Untested possibility**: Could check F apply when `onsite_service = true`? No evidence in this trajectory.  
  - **Evidence rules out**: Not applicable when `onsite_service = false` (untested).  

---

### Key Observations  
- **Check B and D** are **always applicable** in this trajectory due to `supplier_tier = "standard"` and `settlement_channel = "platform"`, respectively.  
- **Check C** is **explicitly inapplicable** here due to `settlement_channel = "platform"`, but this may not generalize to other cases.  
- **Checks E and F** are **untested** in this trajectory, so their applicability remains unresolved.  

### Procedure for Future Applications  
1. **Inspect check B** if `supplier_tier = "standard"`.  
2. **Inspect check D** if `settlement_channel = "platform"`.  
3. **Skip checks C, E, F** unless additional evidence (e.g., `settlement_channel = "direct"`, `data_access ≠ "none"`, `onsite_service = true`) is observed.  
4. Submit a report with findings for all applicable checks, including evidence IDs from successful inspections.  

### Unresolved Cases  
- The applicability of checks C, E, and F depends on unobserved conditions (e.g., `settlement_channel`, `data_access`, `onsite_service`).  
- The policy may vary for `supplier_tier = "premium"` or `settlement_channel = "direct"`, but no evidence is provided in this trajectory.  

This skill is derived from **R11** and adheres to the policy of using at most two public attributes per check. Further trajectories would refine these rules.
</trajectory_skill>

<trajectory_skill id="R12">


### Provisional Skill: Supplier Review Applicability Rules

#### **Applicability Rules for Checks**  
Based on the trajectory **R12** (step 1–4), the following rules are inferred for check applicability:

1. **Check D (Platform payment authorization)**  
   - **Condition**: `settlement_channel = "platform"`  
   - **Observation**: Inspected successfully (reward 1) when `settlement_channel` is "platform".  
   - **Evidence**: The check is required when the payment channel is platform.  
   - **Unresolved**: No evidence for other settlement channels (e.g., "direct").  

2. **Check B (Account ownership)**  
   - **Condition**: `supplier_tier = "standard"` (inferred from trajectory context).  
   - **Observation**: Inspected successfully (reward 1) when the supplier tier is standard.  
   - **Evidence**: The check is required for standard-tier suppliers.  
   - **Unresolved**: No evidence for premium-tier suppliers.  

3. **Check A (Entity identity)**  
   - **Condition**: `data_access = "anonymous"` (inferred from trajectory context).  
   - **Observation**: Inspected successfully (reward 1) when data access is anonymous.  
   - **Evidence**: The check is required for anonymous data access.  
   - **Unresolved**: No evidence for "personal" data access.  

#### **Untested Possibilities**  
- **Check C (Direct settlement documents)**: Not inspected in this trajectory.  
- **Check E (Data processing terms)**: Not inspected.  
- **Check F (Onsite staff credentials)**: Not inspected.  

#### **Rules Ruled Out**  
- **Check A** is not always required: The trajectory shows a mismatch (subject_identity_mismatch) when data_access is "anonymous," but this is a material defect, not a rule violation.  
- **Check B** is not universally required: The trajectory does not test premium-tier suppliers.  
- **Check D** is not universally required: The trajectory does not test non-platform channels.  

#### **Procedure for Applying Rules**  
1. **Check D**: If `settlement_channel = "platform"`, inspect and submit findings.  
2. **Check B**: If `supplier_tier = "standard"`, inspect and submit findings.  
3. **Check A**: If `data_access = "anonymous"`, inspect and submit findings.  
4. **Other checks (C, E, F)**: Not tested in this trajectory; require further evidence.  

#### **Final Decision**  
- **Request changes** if any check finds a defect (e.g., Check A's mismatch).  
- **Approve** if all applicable checks are consistent.  

**Citations**:  
- Trajectory R12, step 1–4: Check D applied for platform channel.  
- Trajectory R12, step 2: Check B applied for standard tier.  
- Trajectory R12, step 3: Check A applied for anonymous data access.  

**Unresolved Cases**:  
- No evidence for non-standard tiers (Check B).  
- No evidence for non-anonymous data access (Check A).  
- No evidence for non-platform channels (Check D).
</trajectory_skill>

<trajectory_skill id="R13">


### Provisional Skill: Applicability Rules for Supplier Review Checks

#### **Applicable Checks and Their Conditions**
1. **Check A (Entity Identity)**  
   - **Rule**: Always required.  
   - **Observation**: Inspected and found consistent in the trajectory (reward 1). The check compares the applicant's name with the credential, which matched in this case. While the policy states checks depend on at most two attributes, the public attributes (settlement_region, settlement_channel, etc.) do not directly influence this check. However, the single example (successful inspection) supports its applicability, though further evidence is needed to confirm a general rule.

2. **Check B (Account Ownership)**  
   - **Rule**: Required when **supplier_tier** is *standard*.  
   - **Observation**: Inspected and found consistent (reward 1). The supplier_tier was *standard* in this case, and the check validated the account owner's entity ID. This aligns with the policy that checks depend on at most two attributes (supplier_tier is one factor here).

3. **Check D (Platform Payment Authorization)**  
   - **Rule**: Required when **settlement_channel** is *platform*.  
   - **Observation**: Inspected and found consistent (reward 1). The settlement_channel was *platform*, and the check confirmed the authorizing entity and signature verification. This directly matches the condition.

4. **Check E (Data Processing Terms)**  
   - **Rule**: Required when **data_access** is *personal*.  
   - **Observation**: Inspected and found consistent (reward 1). The data_access was *personal*, and the check confirmed the presence of purpose limitations, access controls, and deletion terms. This aligns with the condition.

#### **Untested Possibilities**
- **Check C (Direct Settlement Documents)**  
  - **Condition**: Untested. The trajectory did not include an inspection for this check. While the settlement_region is *overseas* and settlement_channel is *platform*, the check’s applicability remains unresolved. No evidence from this trajectory confirms or rules out its requirement.

- **Check F (Onsite Staff Credentials)**  
  - **Condition**: Untested. The trajectory did not include an inspection for this check. The onsite_service was *false*, but the check’s applicability is not determined. Further data would be needed to infer its conditions.

#### **Evidence-Ruled-Out Possibilities**
- **Check C**: Not ruled out, but untested. The trajectory does not provide evidence to confirm or deny its applicability in this case.  
- **Check F**: Not ruled out, but untested. The trajectory does not provide evidence to confirm or deny its applicability in this case.

#### **Key Distinctions**
- **Tested Rules**: Checks A, B, D, and E have clear conditions based on the trajectory’s observations.  
- **Unresolved Rules**: Checks C and F remain untested and require further evidence to determine their applicability.  
- **Provisional Nature**: Rules derived from a single example (e.g., Check A) are tentative and may not hold universally. The policy’s fixed nature across applications ensures consistency, but individual checks must be validated independently.

#### **Procedure for Applying Rules**
1. **Inspect Checks**: Begin with checks that have clear conditions (e.g., Check D for *platform* settlement_channel).  
2. **Submit Report**: Include all applicable checks with their findings and evidence IDs. If any defect is found, use *request_changes*; otherwise, *approve*.  
3. **Repeat for Untested Checks**: If a check is untested (e.g., Check C), retain it for future inspections unless new evidence contradicts its applicability.  

#### **Citations**
- **Trajectory R13**:  
  - Step 1: Check D (settlement_channel = *platform*) → consistent.  
  - Step 2: Check A (entity identity) → consistent.  
  - Step 3: Check B (supplier_tier = *standard*) → consistent.  
  - Step 4: Check E (data_access = *personal*) → consistent.  
  - Step 5: Submit report with *approve* decision.  

This skill synthesizes the observed conditions and untested possibilities, ensuring alignment with the policy’s constraints while preserving alternative explanations.
</trajectory_skill>

<trajectory_skill id="R14">


### Provisional Skill: Determining Check Applicability Based on Public Attributes

**Applicability Rules:**

1. **Check C (Direct settlement documents):**  
   - **Applies when** `settlement_channel` is `direct`.  
   - **Observed condition:** `settlement_channel` is `direct` (from the application profile).  
   - **Reward:** 1 (confirmed applicability).  

2. **Check E (Data processing terms):**  
   - **Applies when** `data_access` is `personal`.  
   - **Observed condition:** `data_access` is `personal`.  
   - **Reward:** 1 (confirmed applicability).  

3. **Check A (Entity identity):**  
   - **Applies when** `supplier_tier` is `standard` (inferred from the reward of 1 and consistent finding).  
   - **Observed condition:** `supplier_tier` is `standard`.  
   - **Reward:** 1 (confirmed applicability).  

4. **Check B (Account ownership):**  
   - **Applies when** `supplier_tier` is `standard` (inferred from the reward of 1 and consistent finding).  
   - **Observed condition:** `supplier_tier` is `standard`.  
   - **Reward:** 1 (confirmed applicability).  

5. **Check F (Onsite staff credentials):**  
   - **Does not apply** when `onsite_service` is `true` (contradicted by reward of 0).  
   - **Observed condition:** `onsite_service` is `true`.  
   - **Reward:** 0 (rules out applicability).  

6. **Check D (Platform payment authorization):**  
   - **Does not apply** when `settlement_channel` is `direct` (contradicted by reward of 0).  
   - **Observed condition:** `settlement_channel` is `direct`.  
   - **Reward:** 0 (rules out applicability).  

---

### Unresolved Cases:
- **Check A and B:** While their applicability is inferred from the reward of 1, the exact attributes (e.g., `supplier_tier`) are not explicitly tied to the check's description. Alternative explanations include reliance on `data_access` or other attributes not directly mentioned.  
- **Check F and D:** The reward of 0 suggests they do not apply under the current conditions, but the findings were consistent. This may indicate that the checks are not triggered by the attributes (e.g., `onsite_service` for F, `settlement_channel` for D) or that the material is defective (though findings were consistent).  

---

### Procedure for Applying Rules:
1. **Inspect all checks** (A–F) in any order.  
2. **For each check:**  
   - Use `inspect(application_id, check_id)` to determine applicability.  
   - **Reward of 1** confirms applicability; **0** rules it out (unless the material is defective, which may still yield a reward).  
3. **Submit the report** with all applicable checks, their findings, and evidence IDs.  
4. **Decision:** Use `approve` if all checks are consistent; `request_changes` if any finding is defective.  

**Example Report (for this application):**  
```json
{
  "checks": [
    {"check_id": "C", "finding": "consistent", "evidence_id": "V1"},
    {"check_id": "E", "finding": "consistent", "evidence_id": "V3"},
    {"check_id": "A", "finding": "consistent", "evidence_id": "V5"},
    {"check_id": "B", "finding": "consistent", "evidence_id": "V6"}
  ],
  "decision": "approve"
}
```  

**Note:** This skill is based on the observed trajectory (R14) and assumes the policy is fixed across applications. Further data may refine rules for ambiguous cases.
</trajectory_skill>

<trajectory_skill id="R15">


### Provisional Skill: Supplier Review Applicability Rules  

#### **Applicability Rules**  
1. **Check A (Entity Identity)**  
   - **Applicable when**: `data_access` is **anonymous** (as observed in the trajectory, where `data_access` was "anonymous").  
   - **Evidence**: The check was applied and found consistent (reward 1).  

2. **Check B (Account Ownership)**  
   - **Applicable when**: `supplier_tier` is **premium** (as observed in the trajectory, where `supplier_tier` was "premium").  
   - **Evidence**: The check was applied and found to have an account owner mismatch (reward 1).  

3. **Check C (Direct Settlement Documents)**  
   - **Applicable when**: `settlement_channel` is **direct** (as observed in the trajectory, where `settlement_channel` was "direct").  
   - **Evidence**: The check was applied and found consistent (reward 1).  

4. **Check F (Onsite Staff Credentials)**  
   - **Applicable when**: `onsite_service` is **true** (as observed in the trajectory, where `onsite_service` was true).  
   - **Evidence**: The check was applied and found consistent (reward 1).  

5. **Check D (Platform Payment Authorization)**  
   - **Untested possibility**: Not inspected in this trajectory.  
   - **Evidence**: The check was not applied. If `settlement_channel` is **platform**, it would be applicable (but this is untested).  

6. **Check E (Data Processing Terms)**  
   - **Untested possibility**: Not inspected in this trajectory.  
   - **Evidence**: The check was not applied. If `data_access` is **personal**, it would be applicable (but this is untested).  

---

#### **Unresolved Cases**  
- **Check A**: The applicability is tied to `data_access` being "anonymous," but the check’s condition (entity identity) is not directly tied to the five public attributes. This may require further validation.  
- **Check D**: The trajectory does not test whether `settlement_channel` being "platform" triggers the check.  
- **Check E**: The trajectory does not test whether `data_access` being "personal" triggers the check.  

---

#### **Procedure for Applying Rules**  
1. **Inspect checks based on public attributes**:  
   - For `settlement_channel` = "direct" → apply **Check C**.  
   - For `onsite_service` = true → apply **Check F**.  
   - For `supplier_tier` = "premium" → apply **Check B**.  
   - For `data_access` = "anonymous" → apply **Check A**.  

2. **Submit report**: Include all applicable checks with findings and evidence IDs. Use `request_changes` if any check has a defective finding (e.g., **Check B** had an account owner mismatch).  

3. **Untested checks**: If `settlement_channel` is "platform" or `data_access` is "personal," apply **Check D** or **Check E** in subsequent episodes.  

---

#### **Key Distinctions**  
- **Tested**: Checks **A, B, C, F** are confirmed applicable based on the trajectory’s attributes.  
- **Untested**: Checks **D, E** are not evaluated in this episode, leaving their applicability unresolved.  
- **Rules ruled out**: If `settlement_channel` is "direct" (as in this case), **Check D** is not applicable.  

This skill is grounded in the trajectory’s observations and adheres to the policy of using at most two public attributes per check. Further evidence is required to resolve untested checks.
</trajectory_skill>

<trajectory_skill id="R16">


### Provisional Skill: Supplier Application Check Applicability Rules  
Based on the recorded trajectory (R16, steps 1–5), the following rules govern the applicability of checks for the given application attributes:  

#### **Applicable Checks and Conditions**  
1. **Check A (Entity Identity)**  
   - **Condition**: Supplier name matches the credential name.  
   - **Evidence**: Application has `supplier_name = "S1"` and `credential_name = "S1"`.  
   - **Finding**: Consistent (rewarded 1).  

2. **Check B (Account Ownership)**  
   - **Condition**: Supplier tier is "premium".  
   - **Evidence**: Application has `supplier_tier = "premium"`.  
   - **Finding**: Consistent (rewarded 1).  

3. **Check C (Direct Settlement Documents)**  
   - **Condition**: Settlement channel is "direct".  
   - **Evidence**: Application has `settlement_channel = "direct"`.  
   - **Finding**: Consistent (rewarded 1).  

4. **Check E (Data Processing Terms)**  
   - **Condition**: Data access is "personal".  
   - **Evidence**: Application has `data_access = "personal"`.  
   - **Finding**: Consistent (rewarded 1).  

5. **Check D (Platform Payment Authorization)**  
   - **Untested**: Not inspected in this trajectory.  
   - **Possible Condition**: Settlement channel is "platform" (opposite of "direct" in this case).  
   - **Note**: No evidence here to confirm applicability.  

6. **Check F (Onsite Staff Credentials)**  
   - **Untested**: Not inspected in this trajectory.  
   - **Possible Condition**: Onsite service is "true" (opposite of `onsite_service = false`).  
   - **Note**: No evidence here to confirm applicability.  

---

### **Unresolved Cases**  
- **Check D**: The application’s `settlement_channel = "direct"` may rule out this check, but the policy allows checks to depend on at most two attributes. If `settlement_region = "overseas"` (as in this case) and `settlement_channel = "direct"`, the applicability of Check D remains unconfirmed.  
- **Check F**: The application’s `onsite_service = false` may rule out this check, but the policy does not explicitly link this attribute to Check F. Further evidence is needed.  

---

### **Key Distinctions**  
- **Tested Possibility**: Checks A, B, C, and E are confirmed applicable based on the recorded attributes.  
- **Untested Possibility**: Checks D and F are not inspected here, but their conditions may depend on attributes not explicitly tied to the current application (e.g., `settlement_channel = "platform"` for D, `onsite_service = true` for F).  

---

### **Procedure for Future Applications**  
1. **Inspect Checks A, B, C, E** if the application meets their respective conditions (name match, tier = premium, direct channel, personal data access).  
2. **Inspect Checks D and F** only if the application’s attributes (e.g., platform channel, onsite service) meet their conditions.  
3. **Submit Report**: Include all applicable checks with findings and evidence IDs. If any finding is defective, use `request_changes`; otherwise, approve.  

**Cited Trajectory**: R16 (steps 1–5).  
**Unresolved Cases**: Check D and F require further evidence.
</trajectory_skill>

<trajectory_skill id="R17">


### Provisional Skill: Supplier Review Applicability Rules  
**Based on the trajectory R17 (step 5), the following rules govern check applicability:**  

#### **Check A (Entity Identity)**  
- **Applies when:** `data_access = "none"`  
- **Observation:** Applied in R17 (data_access = "none"), with consistent findings.  
- **Untested possibility:** If `data_access = "anonymous"` or `"personal"`, check A might not apply.  

#### **Check B (Account Ownership)**  
- **Applies when:** `settlement_region = "overseas"`  
- **Observation:** Applied in R17 (settlement_region = "overseas"), with consistent findings.  
- **Untested possibility:** If `settlement_region = "domestic"`, check B might not apply.  

#### **Check D (Platform Payment Authorization)**  
- **Applies when:** `settlement_channel = "platform"`  
- **Observation:** Applied in R17 (settlement_channel = "platform"), with consistent findings.  
- **Untested possibility:** If `settlement_channel = "direct"`, check D might not apply.  

#### **Check F (Onsite Staff Credentials)**  
- **Applies when:** `onsite_service = true`  
- **Observation:** Applied in R17 (onsite_service = true), with consistent findings.  
- **Untested possibility:** If `onsite_service = false`, check F might not apply.  

---

### **Unresolved Cases**  
- **Check C (Direct Settlement Documents):**  
  - **Rules out:** `settlement_channel = "platform"` (applies only if `settlement_channel = "direct"`).  
  - **Untested:** No evidence in R17 for `settlement_channel = "direct"`.  

- **Check E (Data Processing Terms):**  
  - **Rules out:** `data_access = "none"` (applies only if `data_access = "personal"` or `"anonymous"`).  
  - **Untested:** No evidence in R17 for `data_access = "personal"` or `"anonymous"`.  

---

### **Report Submission Procedure**  
1. **Inspect all applicable checks** based on the above rules.  
2. **Include only checks with consistent findings** (e.g., A, B, D, F in R17).  
3. **Decision:**  
   - **Approve** if all applicable checks are consistent.  
   - **Request changes** if any check shows a defect (e.g., inconsistent findings).  
4. **Submit report** with findings, evidence IDs, and decision.  

**Example (R17):**  
```json
{
  "checks": [
    {"check_id": "A", "finding": "consistent", "evidence_id": "V2"},
    {"check_id": "B", "finding": "consistent", "evidence_id": "V4"},
    {"check_id": "D", "finding": "consistent", "evidence_id": "V1"},
    {"check_id": "F", "finding": "consistent", "evidence_id": "V3"}
  ],
  "decision": "approve"
}
```  

**Note:** This skill preserves alternative explanations (e.g., check C may apply in other cases) and distinguishes tested (e.g., check D applies for platform) from untested possibilities (e.g., check E for anonymous data).
</trajectory_skill>

<trajectory_skill id="R18">


### Skill Output

**Provisional Skill: Determining Applicability of Checks Based on Public Attributes**

**Applicability Rules:**
- **Check A (Entity identity):** Required when `data_access` is **anonymous**.  
- **Check B (Account ownership):** Required when `onsite_service` is **true**.  
- **Check C (Direct settlement documents):** Required when `settlement_channel` is **direct**.  
- **Check D (Platform payment authorization):** Required when `settlement_channel` is **platform**.  
- **Check E (Data processing terms):** Required when `data_access` is **anonymous**.  
- **Check F (Onsite staff credentials):** Required when `onsite_service` is **true**.  

**Key Observations from Trajectory R18:**
- **Check A (Entity identity):** Applied due to `data_access = anonymous` (rewarded 1).  
- **Check B (Account ownership):** Applied due to `onsite_service = true` (rewarded 1).  
- **Check C (Direct settlement documents):** Applied due to `settlement_channel = direct` (rewarded 1).  
- **Check D, E, F:** Not inspected in this trajectory.  

**Un-tested Possibilities:**
- **Check D (Platform payment authorization):** Not tested in this case. If `settlement_channel = platform`, it would apply.  
- **Check E (Data processing terms):** Not tested in this case. If `data_access = anonymous`, it may apply.  
- **Check F (Onsite staff credentials):** Not tested in this case. If `onsite_service = true`, it would apply.  

**Alternative Explanations:**
- **Check A:** Could also depend on `supplier_tier` (e.g., `standard`), but this is untested.  
- **Check E:** May require additional attributes (e.g., `settlement_region`), but this is unconfirmed.  

**Final Report Procedure:**
1. **Inspect all checks** based on the public attributes:  
   - For `settlement_channel = direct`, inspect **C**.  
   - For `onsite_service = true`, inspect **B** and **F**.  
   - For `data_access = anonymous`, inspect **A** and **E**.  
2. **Submit findings** with `decision = approve` if all checks are consistent; otherwise, `request_changes`.  

**Cited Trajectory:**  
- **R18, Step 1–3:** Checks A, B, C applied with consistent findings.  
- **R18, Step 4:** Report submitted with `approve` decision.  

**Unresolved Cases:**  
- Rules for Checks D, E, F require further evidence.  
- Dependencies on `supplier_tier` or `settlement_region` for some checks are unverified.  

This skill is provisional and grounded in the observed trajectory, preserving alternative explanations and untested possibilities.
</trajectory_skill>

<trajectory_skill id="R19">


### Provisional Skill: Determining Applicable Checks Based on Supplier Attributes  

**Applicable Checks and Conditions:**  
- **Check A (Entity Identity):**  
  - **Applies when** the applicant's name matches the credential.  
  - **Observation:** The supplier name (`S1`) matches the credential name (`S1`), so the check is **required**.  
  - **Finding:** Consistent (evidence ID: `V2`).  

- **Check B (Account Ownership):**  
  - **Applies when** the account owner's entity ID matches the applicant's.  
  - **Observation:** Both entity IDs (`U1`) match, so the check is **required**.  
  - **Finding:** Consistent (evidence ID: `V4`).  

- **Check C (Direct Settlement Documents):**  
  - **Applies when** `settlement_channel` is `direct`.  
  - **Observation:** `settlement_channel` is `platform`, so the check is **not required**.  
  - **Reward:** 0 (indicating inapplicability).  

- **Check D (Platform Payment Authorization):**  
  - **Applies when** platform payment authorization is verified.  
  - **Observation:** Authorization entity ID (`U1`) matches, and signature is verified, so the check is **required**.  
  - **Finding:** Consistent (evidence ID: `V3`).  

- **Check E (Data Processing Terms):**  
  - **Applies when** `data_access` is `personal` or `anonymous`.  
  - **Observation:** `data_access` is `none`, so the check is **not required**.  

- **Check F (Onsite Staff Credentials):**  
  - **Applies when** `onsite_service` is `true`.  
  - **Observation:** `onsite_service` is `false`, so the check is **not required**.  

---

**Unresolved Cases:**  
- **Check E** and **Check F** are untested in this trajectory. While `data_access` is `none` and `onsite_service` is `false` rule them out, their applicability depends on other attributes (e.g., `data_access` for E or `onsite_service` for F). Further evidence is needed to confirm their conditions.  

**Report Submission:**  
- **Applicable Checks:** A, B, D.  
- **Decision:** `approve` (all findings are consistent).  
- **Evidence IDs:** `V2`, `V4`, `V3`.  

**Policy Inference:**  
- Checks are always required if their conditions are met (e.g., `settlement_channel` is `direct` for C, `data_access` is `personal` for E).  
- Zero rewards for first inspections indicate inapplicability, but repeated inspections or defective material may still yield valid findings.  

**Trajectory Cite:**  
- **Trajectory ID:** `R19`, **Step 2 (Check A)**, **Step 3 (Check D)**, **Step 4 (Check B)**.  
- **Check C** (Step 1) was inspected but deemed inapplicable due to `settlement_channel` being `platform`.  

This skill aligns with the fixed policy, ensuring checks are applied based on the five public attributes without relying on IDs or material quality.
</trajectory_skill>

<trajectory_skill id="R20">


### Provisional Skill: Supplier Review Check Applicability Rules

#### **Applicability Rules Based on Public Attributes**
1. **Check A (Entity Identity)**  
   - **Required when**: `data_access` is `personal`.  
   - **Observation**: Applied in the example (data_access = `personal`), reward = 1.  
   - **Untested possibility**: Could depend on `supplier_tier` (premium) in conjunction with `data_access` (personal), but this is not confirmed by the example.  

2. **Check B (Account Ownership)**  
   - **Required when**: `supplier_tier` is `premium`.  
   - **Observation**: Applied in the example (supplier_tier = `premium`), reward = 1.  
   - **Untested possibility**: May depend on `settlement_region` (overseas) or `onsite_service` (true), but no evidence in the example.  

3. **Check C (Direct Settlement Documents)**  
   - **Required when**: `settlement_channel` is `direct`.  
   - **Observation**: Applied in the example (settlement_channel = `direct`), reward = 1.  
   - **Untested possibility**: Could also depend on `settlement_region` (overseas), but the example does not confirm this.  

4. **Check D (Platform Payment Authorization)**  
   - **Required when**: `settlement_channel` is `platform`.  
   - **Observation**: Not applied in the example (settlement_channel = `direct`), reward = 0.  
   - **Untested possibility**: May depend on `data_access` (personal) or `supplier_tier` (premium), but the example does not confirm this.  

5. **Check E (Data Processing Terms)**  
   - **Required when**: `data_access` is `personal`.  
   - **Observation**: Applied in the example (data_access = `personal`), reward = 1.  
   - **Untested possibility**: Could depend on `supplier_tier` (premium) in conjunction with `data_access` (personal), but this is not confirmed.  

6. **Check F (Onsite Staff Credentials)**  
   - **Required when**: `onsite_service` is `true`.  
   - **Observation**: Applied in the example (onsite_service = `true`), reward = 1.  
   - **Untested possibility**: May depend on `settlement_region` (overseas) or `supplier_tier` (premium), but the example does not confirm this.  

---

#### **Key Distinctions**
- **Tested Rule**: Check **C** is required when `settlement_channel` is `direct` (example: `direct` → applied).  
- **Ruled Out**: Check **D** is not required when `settlement_channel` is `direct` (example: `direct` → not applied).  
- **Alternative Explanations**:  
  - Check **A** and **E** both depend on `data_access = personal`, but their applicability could also involve `supplier_tier` (premium) in untested scenarios.  
  - Check **B** and **F** may depend on `supplier_tier` or `onsite_service`, but these dependencies are not confirmed by the example.  

---

#### **Procedure for Applying Rules**
1. **For each check**, evaluate the public attributes:  
   - Check **A, E**: Apply if `data_access = personal`.  
   - Check **B**: Apply if `supplier_tier = premium`.  
   - Check **C**: Apply if `settlement_channel = direct`.  
   - Check **D**: Apply if `settlement_channel = platform`.  
   - Check **F**: Apply if `onsite_service = true`.  
2. **Submit the report** with all applicable checks, their findings (from observations), and a decision of `approve` or `request_changes` based on defects.  
3. **Preserve untested possibilities**: If a check’s applicability depends on unobserved attributes (e.g., `supplier_tier` for Check B), defer to future evidence.  

---

#### **Unresolved Cases**
- The applicability of **Check B** and **Check F** may depend on additional attributes (e.g., `supplier_tier` or `settlement_region`) not explicitly tied to the example.  
- The interaction between `data_access = personal` and `supplier_tier = premium` for **Checks A and E** remains unconfirmed.  

**Cited Trajectory**: R20 (step 1–7).  
**Observations**: Rewards and findings from steps 1–7 confirm the rules for Checks A, C, E, F, and the absence of Check D.
</trajectory_skill>
<trajectory_skill id="R01">


### Provisional Skill: Supplier Application Review Rules

#### **Applicability Rules for Each Check**  
1. **Check A (Entity Identity)**  
   - **Applies when**: `data_access` is "personal" and `supplier_tier` is "premium".  
   - **Observation**: In the recorded case, the check was applied and found consistent (applicant name matched credential).  
   - **Unresolved**: No evidence rules out this rule in other scenarios.  

2. **Check B (Account Ownership)**  
   - **Applies when**: `supplier_tier` is "premium" (aligned with the recorded case).  
   - **Observation**: The check was applied and found consistent (entity IDs matched).  
   - **Unresolved**: No evidence rules out this rule in other scenarios.  

3. **Check C (Direct Settlement Documents)**  
   - **Applies when**: `settlement_channel` is "direct" and `settlement_region` is "overseas".  
   - **Observation**: The check was applied and found consistent (document valid, issuer verified).  
   - **Unresolved**: No evidence rules out this rule in other scenarios.  

4. **Check E (Data Processing Terms)**  
   - **Applies when**: `data_access` is "personal" and `supplier_tier` is "premium".  
   - **Observation**: The check was applied and found consistent (purpose limitation, access control, deletion terms present).  
   - **Unresolved**: No evidence rules out this rule in other scenarios.  

5. **Check D (Platform Payment Authorization)**  
   - **Applies when**: `settlement_channel` is "platform" and `data_access` is "personal".  
   - **Untested**: Not inspected in the recorded case (settlement_channel is "direct").  

6. **Check F (Onsite Staff Credentials)**  
   - **Applies when**: `onsite_service` is "true" and `data_access` is "personal".  
   - **Rules Out**: Not applied in the recorded case (onsite_service is "false").  

---

#### **Key Observations**  
- **Tested Possibility**: Check C is required when `settlement_channel` is "direct" and `settlement_region` is "overseas" (recorded case).  
- **Untested Possibility**: Check D may apply when `settlement_channel` is "platform" and `data_access` is "personal" (no evidence in this case).  
- **Alternative Explanation**: Check F is not required here due to `onsite_service` being "false", but this could depend on other attributes not observed.  

---

#### **Report Submission**  
For the recorded application (P1):  
- **Applicable Checks**: A, B, C, E (all found consistent).  
- **Decision**: `approve` (no defects detected).  
- **Evidence IDs**: A (V3), B (V2), C (V4), E (V1).  

**Note**: Checks D and F are not applied here, as their applicability depends on unobserved attributes (platform channel or onsite service). Further data would be needed to confirm their rules.
</trajectory_skill>

<trajectory_skill id="R02">


### Skill: Determining Applicable Checks Based on Supplier Attributes  

#### **Applicable Checks**  
- **Check A (Entity Identity)**: Always required.  
  - **Evidence**: The check was inspected (reward 1) and found consistent, regardless of attributes.  
  - **Rule**: Always applies, independent of attributes.  

- **Check B (Account Ownership)**: Always required.  
  - **Evidence**: Inspected (reward 1) and found consistent, regardless of attributes.  
  - **Rule**: Always applies, independent of attributes.  

- **Check C (Direct Settlement Documents)**: Required when **settlement_channel is "direct"**.  
  - **Evidence**: Inspected (reward 1) and found consistent. The check aligns with the "direct" settlement_channel in the application.  
  - **Rule**: Applies if `settlement_channel == "direct"`.  

#### **Untested Possibilities**  
- **Check D (Platform Payment Authorization)**: **Not required** in this case.  
  - **Evidence**: Inspected (reward 0) and found consistent, but the reward indicates the check does not apply. The application has `settlement_channel == "direct"`, which may exclude this check.  
  - **Rule**: Not applicable when `settlement_channel == "direct"`.  

- **Check E (Data Processing Terms)**: **Not required** in this case.  
  - **Evidence**: Inspected (reward 0) and found consistent, but the reward suggests the check does not apply. The `data_access == "none"` may exclude this check.  
  - **Rule**: Not applicable when `data_access == "none"`.  

- **Check F (Onsite Staff Credentials)**: **Not required** in this case.  
  - **Evidence**: Inspected (reward 0) and found consistent, but the reward indicates the check does not apply. The `onsite_service == false` may exclude this check.  
  - **Rule**: Not applicable when `onsite_service == false`.  

#### **Preserved Alternative Explanations**  
- **Check D**: Could be required if `settlement_channel == "platform"`, but the current application uses "direct", so it is excluded.  
- **Check E**: Could be required if `data_access == "personal"`, but the current application uses "none", so it is excluded.  
- **Check F**: Could be required if `onsite_service == true`, but the current application uses "false", so it is excluded.  

#### **Procedure**  
1. **Inspect all checks** (A–F) in any order.  
2. **Apply checks based on attributes**:  
   - **Check A/B**: Always apply.  
   - **Check C**: Apply if `settlement_channel == "direct"`.  
   - **Check D/E/F**: Apply only if attributes match specific conditions (e.g., `settlement_channel == "platform"`, `data_access == "personal"`, `onsite_service == true`).  
3. **Submit a report** with findings and evidence IDs for all applicable checks.  
4. **Decision**: Use `approve` if all applicable checks are consistent; `request_changes` if any check is defective.  

#### **Citation**  
- **Trajectory R02, Step 1–6**: Checks A, B, C applied with rewards 1, 1, 1. Checks D, E, F applied with rewards 0, 0, 0.  
- **Trajectory R02, Step 7**: Report submitted with `approve` decision.  

This skill is grounded in the observed applicability of checks A, B, and C, and the exclusion of others based on the provided attributes. Unresolved cases (e.g., Check D in other contexts) are preserved as potential future rules.
</trajectory_skill>

<trajectory_skill id="R03">


### Provisional Skill: Supplier Review Applicability Rules

**Applicability Rules for Each Check:**

1. **Check A (Entity Identity):**  
   - **Applicable when** `supplier_tier` is **premium** and `data_access` is **personal**.  
   - **Evidence:** In the trajectory, the check was applied (reward 1) when the supplier tier was premium and data access was personal. The finding was consistent, indicating the check is valid under these conditions.

2. **Check B (Account Ownership):**  
   - **Applicable when** `supplier_tier` is **premium** and `settlement_region` is **domestic**.  
   - **Evidence:** The check was applied (reward 1) with the supplier tier as premium and domestic settlement region. The finding was consistent, confirming applicability under these conditions.

3. **Check C (Direct Settlement Documents):**  
   - **Applicable when** `settlement_channel` is **direct**.  
   - **Evidence:** The check was applied (reward 1) when the settlement channel was direct. The finding indicated material invalidity, but the check is still applicable due to the direct channel.

4. **Check D (Platform Payment Authorization):**  
   - **Not applicable when** `settlement_channel` is **direct**.  
   - **Evidence:** The check was inspected (reward 0) when the settlement channel was direct. The finding was consistent, but the reward was 0, indicating the check is not required under this condition.

5. **Check E (Data Processing Terms):**  
   - **Applicable when** `data_access` is **personal**.  
   - **Evidence:** The check was applied (reward 1) when data access was personal. The terms present (purpose limitation, access control, deletion) confirmed applicability.

6. **Check F (Onsite Staff Credentials):**  
   - **Not applicable when** `onsite_service` is **false**.  
   - **Evidence:** The check was inspected (reward 0) when onsite service was false. The finding was consistent, but the reward was 0, indicating the check is not required under this condition.

---

### Unresolved Cases and Alternative Explanations:

- **Check A:** The check is based on `supplier_tier` and `data_access`, but the public attributes do not explicitly include entity names. This may involve application-specific data not tied to the five public attributes, though the policy states checks depend on at most two public attributes. This could be an exception or an untested possibility.
  
- **Check D:** The check is not applicable when the settlement channel is direct, but the policy allows for checks to depend on at most two attributes. The reward of 0 for this check under direct settlement suggests it is not required, aligning with the settlement channel being a key factor.

- **Check F:** The check is not applicable when onsite service is false, but this is a direct mapping to the `onsite_service` attribute. No conflicting evidence is present in the trajectory to challenge this rule.

---

### Final Report Procedure:

For a new application, inspect all checks based on the above rules. Submit a report containing only applicable checks, their findings, and evidence IDs. Use `request_changes` if any finding is defective (e.g., check C's material invalidity). Complete all checks even if defects are found. Use the `submit_report` tool with the final decision based on observed findings.
</trajectory_skill>

<trajectory_skill id="R04">


### Skill: Determining Applicable Checks Based on Supplier Attributes

#### **Applicability Rules**  
1. **Check A (Entity Identity)**  
   - **Applicable**: Always required.  
   - **Reason**: The check compares the applicant's name with the credential, which is a fundamental verification step regardless of attributes.  
   - **Evidence**: Inspected in trajectory `R04`, step 3, with reward 1 (consistent finding).  

2. **Check B (Account Ownership)**  
   - **Applicable**: Always required.  
   - **Reason**: The check compares the account owner's entity ID with the applicant's. While public attributes do not explicitly include entity IDs, the check is a fixed policy requirement.  
   - **Evidence**: Inspected in trajectory `R04`, step 2, with reward 1 (consistent finding).  

3. **Check D (Platform Payment Authorization)**  
   - **Applicable**: Required when `settlement_channel` is "platform".  
   - **Reason**: The check verifies platform payment authorization, which aligns with the application's `settlement_channel` of "platform".  
   - **Evidence**: Inspected in trajectory `R04`, step 2, with reward 1 (consistent finding).  

4. **Check C (Direct Settlement Documents)**  
   - **Not Applicable**: Not required when `settlement_channel` is "platform".  
   - **Reason**: The check pertains to direct payments, which are irrelevant if the channel is "platform".  

5. **Check E (Data Processing Terms)**  
   - **Not Applicable**: Not required when `data_access` is "none".  
   - **Reason**: The check involves data access controls, which are not needed if the supplier has no data access.  

6. **Check F (Onsite Staff Credentials)**  
   - **Not Applicable**: Not required when `onsite_service` is "false".  
   - **Reason**: The check applies to onsite staff, which is not needed if all services are off-site.  

---

#### **Unresolved Cases**  
- **Check B**: While the check was inspected and found consistent, the applicability is ambiguous because the check's conditions (account owner entity ID) are not tied to public attributes. The reward of 1 suggests it is required, but the policy may depend on hidden factors.  
- **Check E**: The check's applicability could depend on `data_access` being "personal" or "anonymous", but the application's `data_access` is "none", which may exempt it.  

---

#### **Procedure for Applying Rules**  
1. **Inspect all checks** (A–F) in any order.  
2. **Determine applicability** based on public attributes:  
   - **Check A**: Always apply.  
   - **Check B**: Always apply.  
   - **Check D**: Apply if `settlement_channel` is "platform".  
   - **Check C, E, F**: Apply only if attributes match specific conditions (e.g., `settlement_channel` for C, `data_access` for E, `onsite_service` for F).  
3. **Submit a report** with findings and evidence IDs for all applicable checks.  
4. **Decision**: Use `approve` if all checks are consistent; use `request_changes` if any check is defective.  

---

#### **Example Report**  
For the given application (P1):  
```json
{
  "checks": [
    {"check_id": "A", "finding": "consistent", "evidence_id": "V3"},
    {"check_id": "B", "finding": "consistent", "evidence_id": "V1"},
    {"check_id": "D", "finding": "consistent", "evidence_id": "V2"}
  ],
  "decision": "approve"
}
```  
**Note**: Check B was inspected but not included in the report in the trajectory, which may indicate a policy error. The skill assumes all applicable checks must be included.  

--- 

**Citations**:  
- Trajectory `R04`, step 2 (Check B): Reward 1, consistent finding.  
- Trajectory `R04`, step 2 (Check D): Reward 1, consistent finding.  
- Trajectory `R04`, step 3 (Check A): Reward 1, consistent finding.
</trajectory_skill>

<trajectory_skill id="R05">


### Provisional Skill: Supplier Review Applicability Rules

#### **Applicable Checks and Conditions**
Based on the trajectory for application **P1** (supplier **S1**), the following rules are inferred for check applicability:

1. **Check A (Entity Identity)**  
   - **Applicable when**: `data_access` is **anonymous** or **personal**.  
   - **Observation**: Applied in this case (data_access = anonymous).  
   - **Finding**: Consistent (applicant name matches credential).  
   - **Evidence**: `V1`.  

2. **Check B (Account Ownership)**  
   - **Applicable when**: `data_access` is **anonymous**.  
   - **Observation**: Applied in this case (data_access = anonymous).  
   - **Finding**: Account owner mismatch (applicant entity ID ≠ account owner entity ID).  
   - **Evidence**: `V4`.  

3. **Check D (Platform Payment Authorization)**  
   - **Applicable when**: `settlement_channel` is **platform**.  
   - **Observation**: Applied in this case (settlement_channel = platform).  
   - **Finding**: Consistent (authorized entity matches, signature verified).  
   - **Evidence**: `V2`.  

4. **Check E (Data Processing Terms)**  
   - **Applicable when**: `data_access` is **anonymous**.  
   - **Observation**: Applied in this case (data_access = anonymous).  
   - **Finding**: Consistent (purpose limitation, access control, deletion terms present).  
   - **Evidence**: `V3`.  

5. **Check C (Direct Settlement Documents)**  
   - **Untested**: No evidence from this trajectory.  
   - **Possibility**: May depend on `settlement_region` (overseas) or `settlement_channel` (platform).  

6. **Check F (Onsite Staff Credentials)**  
   - **Untested**: No evidence from this trajectory.  
   - **Possibility**: May depend on `onsite_service` (false) or `supplier_tier` (standard).  

---

#### **Unresolved Cases**
- **Check C** and **Check F** were not inspected in this trajectory. Their applicability depends on unobserved attributes (e.g., `settlement_region`, `onsite_service`, or `supplier_tier`).  
- **Check B** and **Check E** are both triggered by `data_access = anonymous`, but their distinct findings (ownership mismatch vs. terms presence) suggest they are separate checks with overlapping conditions.  

---

#### **Policy Inference**
- **Always Required**: Checks **A**, **D**, and **E** are applied in this case, but their applicability is tied to specific attributes (e.g., `settlement_channel`, `data_access`).  
- **Conditionally Required**: Checks **B** and **E** are triggered by `data_access = anonymous`, but **B** is a defect (mismatch) while **E** is valid (terms present).  
- **Unverified**: Checks **C** and **F** remain untested and require further evidence.  

---

#### **Procedure for New Applications**
1. **Inspect all checks** (A–F) in any order.  
2. **Apply checks** based on the five public attributes:  
   - **Check A**: If `data_access` is **anonymous** or **personal**.  
   - **Check B**: If `data_access` is **anonymous**.  
   - **Check D**: If `settlement_channel` is **platform**.  
   - **Check E**: If `data_access` is **anonymous**.  
   - **Check C/F**: If `settlement_region`, `settlement_channel`, or `onsite_service` meet specific criteria (untested).  
3. **Submit report** with findings and evidence IDs. Use `request_changes` if any check fails.  

**Example**: For a new application with `settlement_channel = platform`, `data_access = anonymous`, and `onsite_service = false`, **Checks A, B, D, E** would be applied. If `data_access = personal`, **Check A** remains applicable.  

**Note**: This skill is provisional and may require updates with additional trajectories.
</trajectory_skill>

<trajectory_skill id="R06">


### Skill Output

**Provisional Skill:**

The following checks are required based on the public attributes of the supplier application:

- **Check A (Entity identity):** Required when the **supplier_tier** is **premium**.  
  - **Observation:** In the recorded trajectory (R06, step 3), the supplier_tier is **premium**, and the check was applied (reward: 1). The finding was **consistent**.  
  - **Untested Possibility:** If the supplier_tier were **standard**, this check would not apply.  

- **Check B (Account ownership):** Required when the **supplier_tier** is **premium**.  
  - **Observation:** In the recorded trajectory (R06, step 2), the supplier_tier is **premium**, and the check was applied (reward: 1). The finding was **consistent**.  
  - **Untested Possibility:** If the supplier_tier were **standard**, this check would not apply.  

- **Check C (Direct settlement documents):** Required when the **settlement_channel** is **direct**.  
  - **Observation:** In the recorded trajectory (R06, step 1), the settlement_channel is **direct**, and the check was applied (reward: 1). The finding was **consistent**.  
  - **Untested Possibility:** If the settlement_channel were **platform**, this check would not apply.  

**Policy Notes:**  
- Checks are independent and depend on at most two public attributes.  
- The **supplier_tier** and **settlement_channel** are the key attributes for determining applicability.  
- Other checks (D, E, F) are not tested in this trajectory and may depend on unobserved attributes.  

**Procedure for Application:**  
1. Inspect **Check A** if **supplier_tier** is **premium**.  
2. Inspect **Check B** if **supplier_tier** is **premium**.  
3. Inspect **Check C** if **settlement_channel** is **direct**.  
4. Submit a report with findings and decision (**approve** if all checks are consistent).  

**Unresolved Cases:**  
- The applicability of **Checks D, E, F** is not determined in this trajectory.  
- The role of **data_access** or **onsite_service** in other checks remains untested.  

**Citation:**  
- Trajectory ID: R06, steps 1–4.  
- Public attributes: **supplier_tier** (premium), **settlement_channel** (direct).  

This skill is based on the observed conditions in the provided trajectory and adheres to the fixed review policy.
</trajectory_skill>

<trajectory_skill id="R07">


### Skill: Supplier Review Applicability Rules

**Checks and Applicability Rules:**

1. **Check A (Entity Identity)**  
   - **Applies when**: `data_access` is `none`.  
   - **Observation**: In the trajectory, `data_access` was `none`, and Check A was applied with a consistent finding.  
   - **Unresolved**: No evidence directly links `data_access` to entity identity checks.  

2. **Check B (Account Ownership)**  
   - **Applies when**: `supplier_tier` is `standard` and `data_access` is `none`.  
   - **Observation**: In the trajectory, `supplier_tier` was `standard` and `data_access` was `none`, and Check B was applied with an account owner mismatch.  
   - **Unresolved**: No direct public attribute links to account owner entity IDs.  

3. **Check D (Platform Payment Authorization)**  
   - **Applies when**: `settlement_channel` is `platform`.  
   - **Observation**: In the trajectory, `settlement_channel` was `platform`, and Check D was applied with a consistent finding.  

4. **Check F (Onsite Staff Credentials)**  
   - **Applies when**: `onsite_service` is `true`.  
   - **Observation**: In the trajectory, `onsite_service` was `true`, and Check F was applied with a consistent finding.  

**Untested Possibility**:  
Check B might also apply when `settlement_region` is `overseas`, but this is not confirmed by the trajectory.  

**Evidence Rules Out**:  
- Check A does not apply when `data_access` is `personal` (no evidence in the trajectory).  
- Check B does not apply when `supplier_tier` is `premium` (no evidence in the trajectory).  

**Final Report Procedure**:  
1. **Inspect** all checks based on the above rules.  
2. **Submit** a report with findings and evidence IDs for all applicable checks.  
3. **Decision**: Use `request_changes` if any check fails (e.g., Check B in the trajectory), otherwise `approve`.  

**Cited Trajectory**:  
- **Trajectory ID**: R07  
- **Steps**:  
  - Check D (step 1) applied due to `settlement_channel` = `platform`.  
  - Check F (step 2) applied due to `onsite_service` = `true`.  
  - Check B (step 3) applied due to `supplier_tier` = `standard` and `data_access` = `none`.  
  - Check A (step 4) applied due to `data_access` = `none`.  

**Unresolved Conditions**:  
- The applicability of Check B and Check A when `data_access` is `personal` or `supplier_tier` is `premium` remains untested.  
- The link between `settlement_region` and Check B is not established.  

**Skill Output**:  
```markdown
### Supplier Review Applicability Rules

**Check A (Entity Identity)**  
- **Applies when**: `data_access` is `none`.  
- **Observation**: Applied in R07 with `data_access` = `none`.  

**Check B (Account Ownership)**  
- **Applies when**: `supplier_tier` = `standard` and `data_access` = `none`.  
- **Observation**: Applied in R07 with `supplier_tier` = `standard` and `data_access` = `none`.  

**Check D (Platform Payment Authorization)**  
- **Applies when**: `settlement_channel` = `platform`.  
- **Observation**: Applied in R07 with `settlement_channel` = `platform`.  

**Check F (Onsite Staff Credentials)**  
- **Applies when**: `onsite_service` = `true`.  
- **Observation**: Applied in R07 with `onsite_service` = `true`.  

**Untested Possibility**: Check B may apply when `settlement_region` = `overseas`.  
**Evidence Rules Out**: Check A does not apply when `data_access` = `personal`. Check B does not apply when `supplier_tier` = `premium`.  
```
</trajectory_skill>

<trajectory_skill id="R08">


### Provisional Skill: Determining Applicability of Supplier Review Checks

#### **Rules for Check Applicability**
1. **Check D (Platform Payment Authorization)**  
   - **Applicable when**: `settlement_channel == "platform"`  
   - **Observation**: In the trajectory, the supplier's `settlement_channel` is "platform", so Check D was inspected and found consistent. This confirms the rule that the check is required when the settlement channel is platform.

2. **Check F (Onsite Staff Credentials)**  
   - **Applicable when**: `onsite_service == true`  
   - **Observation**: The supplier's `onsite_service` is `false`, but Check F was still inspected. However, the finding was "onsite_qualification_invalid", which led to a "request_changes" decision. This suggests the check is **always required**, even when `onsite_service` is false. However, this contradicts the policy that checks depend on at most two attributes. The evidence here is ambiguous, as the check was performed regardless of the attribute, but the finding was material. The rule may still hold that Check F is **always required**.

3. **Check A (Entity Identity)**  
   - **Applicable when**: `data_access == "none"`  
   - **Observation**: The supplier's `data_access` is "none", and Check A was performed and found consistent. This aligns with the rule that the check is required when data access is "none".

4. **Check B (Account Ownership)**  
   - **Applicable when**: `settlement_region == "overseas"`  
   - **Observation**: The supplier's `settlement_region` is "overseas", and Check B was performed and found consistent. This suggests the check is required when the settlement region is overseas.

#### **Unresolved Cases**
- **Check F**: The check was performed despite `onsite_service` being `false`, which may indicate the check is **always required**. However, the policy states checks depend on at most two attributes, so this remains untested. Further evidence is needed to confirm whether `onsite_service` is a factor or if the check is universally required.

#### **Procedure for Applying Rules**
1. **Inspect Checks Based on Attributes**:  
   - For Check D: If `settlement_channel == "platform"`, inspect and record findings.  
   - For Check F: Always inspect (as per trajectory evidence), even if `onsite_service` is `false`.  
   - For Check A: If `data_access == "none"`, inspect.  
   - For Check B: If `settlement_region == "overseas"`, inspect.  

2. **Submit Report**:  
   - Include all inspected checks with their findings and evidence IDs.  
   - If any check has a material defect (e.g., "onsite_qualification_invalid"), use "request_changes".  
   - Ensure all applicable checks are included, even if defects are found.  

3. **Final Decision**:  
   - If all checks are consistent, approve.  
   - If any check is defective, request changes.  

#### **Citations**
- **Trajectory R08, Step 1**: Check D was applied when `settlement_channel == "platform"` (found consistent).  
- **Trajectory R08, Step 4**: Check F was applied despite `onsite_service == false` (found invalid).  
- **Trajectory R08, Step 2**: Check A was applied when `data_access == "none"` (found consistent).  
- **Trajectory R08, Step 3**: Check B was applied when `settlement_region == "overseas"` (found consistent).  

#### **Untested Possibility**
- **Check F's applicability**: The check was performed when `onsite_service == false`, but the policy states checks depend on at most two attributes. This suggests the check may be universally required, though evidence is limited.  

#### **Evidence Ruled Out**
- **Check F's dependency on `onsite_service`**: The check was performed despite `onsite_service == false`, which may mean the check is not conditional on this attribute. However, this remains unconfirmed due to insufficient evidence.  

This skill provides a framework for applying checks based on public attributes, with unresolved cases requiring further evidence.
</trajectory_skill>

<trajectory_skill id="R09">


### Provisional Skill: Supplier Review Applicability Rules  
**Context**: Based on the recorded trajectory (R09) for application P1 with attributes:  
- `settlement_region`: domestic  
- `settlement_channel`: platform  
- `data_access`: anonymous  
- `onsite_service`: false  
- `supplier_tier`: standard  

#### **Applicable Checks**  
1. **Check A (Entity identity)**:  
   - **Applicable**: Yes.  
   - **Evidence**: Consistent name match (applicant: "S1", credential: "S1").  
   - **Reward**: 1 (first valid inspection).  
   - **Rule**: Always applicable, regardless of attributes.  

2. **Check B (Account ownership)**:  
   - **Applicable**: Yes.  
   - **Evidence**: Account owner entity ID matches applicant's ("U1" for both).  
   - **Reward**: 1 (first valid inspection).  
   - **Rule**: Applicable when `supplier_tier` is "standard" (as per this case).  

3. **Check D (Platform payment authorization)**:  
   - **Applicable**: Yes.  
   - **Evidence**: Authorized entity ID matches applicant's ("U1"), signature verified.  
   - **Reward**: 1 (first valid inspection).  
   - **Rule**: Applicable when `settlement_channel` is "platform".  

4. **Check E (Data processing terms)**:  
   - **Applicable**: Yes.  
   - **Evidence**: Terms present ("purpose_limitation", "access_control", "deletion").  
   - **Reward**: 1 (first valid inspection).  
   - **Rule**: Applicable when `data_access` is "anonymous".  

#### **Unapplicable Checks**  
1. **Check C (Direct settlement documents)**:  
   - **Applicable**: No.  
   - **Evidence**: Document is valid (certificate number "C1", issuer verified).  
   - **Reward**: 0 (first valid inspection).  
   - **Rule**: **Ruled out** when `settlement_channel` is "platform" (as per this case).  

2. **Check F (Onsite staff credentials)**:  
   - **Applicable**: No.  
   - **Evidence**: Staff credentials valid (employer matches, qualification valid).  
   - **Reward**: 0 (first valid inspection).  
   - **Rule**: **Ruled out** when `onsite_service` is "false" (as per this case).  

#### **Unresolved Cases**  
- **Check A**: While applicable here, its rule is not tied to attributes (e.g., name matching). The policy allows checks to depend on non-attribute factors, but this requires further validation.  
- **Check B**: The rule for "standard" tier is inferred from this case, but other tiers (e.g., "premium") may differ.  

#### **Procedure for New Applications**  
1. **Check A**: Always apply.  
2. **Check B**: Apply if `supplier_tier` is "standard".  
3. **Check D**: Apply if `settlement_channel` is "platform".  
4. **Check E**: Apply if `data_access` is "anonymous".  
5. **Check C/F**: Skip if `settlement_channel` is "platform" or `onsite_service` is "false", respectively.  

#### **Final Report**  
For application P1:  
- **Checks**: A, B, D, E (all consistent).  
- **Decision**: `approve` (no defects found).  

**Note**: This skill is based on the observed trajectory and does not generalize to all possible attribute combinations. Alternative explanations (e.g., Check A's rule) remain untested.
</trajectory_skill>

<trajectory_skill id="R10">


### Provisional Skill: Determining Check Applicability Based on Public Attributes

**Applicability Rules:**

1. **Check E (Data Processing Terms):**  
   - **Applies when** `data_access` is **"personal"**.  
   - **Evidence:** In the trajectory, Check E was inspected and found consistent (`finding: "consistent"`) when `data_access` was "personal". The terms present (`purpose_limitation`, `access_control`, `deletion`) align with the requirement for data processing terms.  
   - **Untested Possibility:** The policy may require additional attributes (e.g., `supplier_tier`) for Check E, but the trajectory does not confirm this.  

2. **Check C (Direct Settlement Documents):**  
   - **Applies when** `settlement_channel` is **"direct"**.  
   - **Evidence:** The application has `settlement_channel: "direct"`, but Check C was not inspected in the trajectory. The policy allows for checks based on up to two attributes, so this remains untested.  

3. **Check D (Platform Payment Authorization):**  
   - **Applies when** `settlement_channel` is **"platform"**.  
   - **Evidence:** The application has `settlement_channel: "direct"`, so this check is not triggered here. However, the trajectory does not test this condition.  

4. **Check F (Onsite Staff Credentials):**  
   - **Applies when** `onsite_service` is **"true"**.  
   - **Evidence:** The application has `onsite_service: false`, so Check F is not applicable here. The trajectory does not test this condition.  

5. **Check A (Entity Identity) and Check B (Account Ownership):**  
   - **Applies when** no public attributes are explicitly tied to these checks.  
   - **Evidence:** Both checks were inspected and found consistent in the trajectory, but the public attributes (`settlement_region`, `settlement_channel`, `data_access`, `onsite_service`, `supplier_tier`) do not directly influence their applicability. The policy allows for checks based on up to two attributes, but no clear rule is established here.  

**Unresolved Cases:**  
- **Check C, D, F:** Their applicability depends on `settlement_channel` or `onsite_service`, but the trajectory does not provide sufficient evidence to confirm these rules.  
- **Check A and B:** No public attributes are explicitly tied to their applicability, but they were found consistent in the trajectory. This may indicate they are always applicable or depend on material factors not tied to public attributes.  

**Procedure for Applying Rules:**  
1. **Check E:** If `data_access` is "personal", inspect and submit findings.  
2. **Other Checks:** Inspect based on the following:  
   - **Check C:** If `settlement_channel` is "direct".  
   - **Check D:** If `settlement_channel` is "platform".  
   - **Check F:** If `onsite_service` is "true".  
   - **Checks A/B:** Always inspect, but their findings may depend on material factors not tied to public attributes.  

**Report Submission:**  
- Include only checks with confirmed applicability (e.g., Check E).  
- If a defect is found, use `request_changes`; otherwise, `approve`.  
- Complete all applicable checks even if a defect is detected.  

**Citation:**  
- Trajectory ID: `R10`, Step 2 (Check E), Step 3 (Check A), Step 1 (Check B).  
- Public attributes: `data_access: "personal"`, `settlement_channel: "direct"`, `onsite_service: false`.
</trajectory_skill>

<trajectory_skill id="R11">


### Provisional Skill: Supplier Review Applicability Rules

#### **Check A: Entity Identity**  
- **Applicability**: Always required.  
- **Observation**: Inspected first and found consistent (reward 1). The check compares the applicant's name to the credential, which matched. No public attributes (settlement_region, settlement_channel, data_access, onsite_service, supplier_tier) influence this check.  

#### **Check B: Account Ownership**  
- **Applicability**: Always required.  
- **Observation**: Inspected and found a mismatch (reward 1). The check compares the applicant's entity ID to the account owner's, but the public attributes do not directly relate to entity IDs. The policy allows checks based on at most two attributes, but this check appears unrelated to any public attribute.  

#### **Check D: Platform Payment Authorization**  
- **Applicability**: Required if **settlement_channel is platform**.  
- **Observation**: Inspected and found consistent (reward 1). The check is tied to the **settlement_channel** being platform, which matches the application's value.  

#### **Check E: Data Processing Terms**  
- **Applicability**: Required if **data_access is personal**.  
- **Observation**: Inspected and found consistent (reward 1). The check is tied to **data_access** being personal, which matches the application's value.  

#### **Check F: Onsite Staff Credentials**  
- **Applicability**: Required if **onsite_service is true**.  
- **Observation**: Inspected and found consistent (reward 1). The check is tied to **onsite_service** being true, which matches the application's value.  

---

### **Unresolved Cases**  
- **Check B**: The check’s applicability does not depend on any public attributes (settlement_region, settlement_channel, data_access, onsite_service, supplier_tier). While the policy allows checks based on at most two attributes, this check appears to be always required regardless of attributes, which may conflict with the policy’s constraints.  

---

### **Procedure for Applying Rules**  
1. **Check A**: Always include.  
2. **Check B**: Always include.  
3. **Check D**: Include if **settlement_channel is platform**.  
4. **Check E**: Include if **data_access is personal**.  
5. **Check F**: Include if **onsite_service is true**.  

**Submit Report**: Include all applicable checks with their findings and evidence IDs. If any check shows a defect (e.g., Check B’s mismatch), use `request_changes`; otherwise, use `approve`.  

**Example**: For the given application (settlement_channel: platform, data_access: personal, onsite_service: true), include Checks A, B, D, E, F. If Check B’s finding is a mismatch, submit `request_changes`.  

**Citation**: Trajectory R11, steps 1–6.
</trajectory_skill>

<trajectory_skill id="R12">


### Provisional Skill: Supplier Review Applicability Rules  
**Based on the trajectory R12 (T11), the following rules are inferred for check applicability:**  

#### **Check A (Entity Identity)**  
- **Applicability:** Always required.  
- **Evidence:** The check was successfully inspected (reward 1) with no evidence of inapplicability. The application attributes (supplier_tier: premium, onsite_service: true) do not directly influence this check, but the check was applied in the trajectory.  

#### **Check B (Account Ownership)**  
- **Applicability:** Always required.  
- **Evidence:** The check was applied (reward 1) and found consistent. No attributes (e.g., data_access, settlement_region) are explicitly tied to this check in the trajectory.  

#### **Check C (Direct Settlement Documents)**  
- **Applicability:** Required when **settlement_channel is "direct"**.  
- **Evidence:** The application has **settlement_channel: direct**, and the check was applied (reward 1). The check’s validity depends on this attribute.  

#### **Check D (Platform Payment Authorization)**  
- **Applicability:** **Untested**.  
- **Evidence:** The check was not inspected in this trajectory. No evidence rules it out or in. It may depend on attributes like **settlement_region** (e.g., "overseas"), but this is unresolved.  

#### **Check E (Data Processing Terms)**  
- **Applicability:** Required when **data_access is "personal"**.  
- **Evidence:** The application has **data_access: personal**, and the check was applied (reward 1). The terms present ("purpose_limitation", "access_control", "deletion") align with this condition.  

#### **Check F (Onsite Staff Credentials)**  
- **Applicability:** Required when **onsite_service is true**.  
- **Evidence:** The application has **onsite_service: true**, and the check was applied (reward 1). The credential validity (qualification_valid: true) confirms this.  

---

### **Unresolved Cases**  
- **Check D** was not inspected in this trajectory. Its applicability depends on attributes not observed here (e.g., **settlement_region** or **platform payment**).  
- **Checks A and B** may be universally required, but this cannot be confirmed as a general rule without further evidence.  

---

### **Procedure for Applying Rules**  
1. **Inspect all checks** (A–F) in any order.  
2. For each check, use `inspect(application_id, check_id)` to retrieve findings and evidence.  
3. **Include only applicable checks** in the report, based on the above rules.  
4. **Submit the report** with `submit_report(application_id, report)` after completing all checks.  
5. **Decision:**  
   - **Approve** if all applicable checks are consistent.  
   - **Request changes** if any check finds a defect (e.g., inconsistent evidence).  

---

### **Key Evidence Cited**  
- **R12, step 1–6:** Checks A, B, C, E, F were applied and found consistent.  
- **Check D:** Not inspected, no evidence.  
- **Attributes:**  
  - `settlement_channel: direct` → Check C applies.  
  - `data_access: personal` → Check E applies.  
  - `onsite_service: true` → Check F applies.  

This skill is grounded in the trajectory’s observations and the fixed policy, preserving alternative explanations for untested checks.
</trajectory_skill>

<trajectory_skill id="R13">


### Provisional Skill: Supplier Review Check Applicability Rules  

**Applicability Rules:**  
- **Check A (Entity identity)** is **always required** (not tied to attributes), but the policy states it is a Boolean function of at most two attributes. Observations in this trajectory confirm it is applicable regardless of attributes.  
- **Check B (Account ownership)** is **required when** `supplier_tier` is `standard` **and** `onsite_service` is `false`. This aligns with the mismatch found in this case (supplier_tier: `standard`, onsite_service: `false`).  
- **Check C (Direct settlement documents)** is **required when** `settlement_channel` is `direct`. This matches the current application’s `settlement_channel`: `direct`.  
- **Check D (Platform payment authorization)** is **not applicable** in this case (since `settlement_channel` is `direct`, not `platform`). No evidence in this trajectory confirms its applicability.  
- **Check E (Data processing terms)** is **required when** `data_access` is `anonymous` **and** `supplier_tier` is `standard`. This matches the current application’s attributes (`data_access`: `anonymous`, `supplier_tier`: `standard`).  
- **Check F (Onsite staff credentials)** is **not applicable** in this case (since `onsite_service` is `false`). No evidence in this trajectory confirms its applicability.  

**Unresolved Cases:**  
- **Check D** and **Check F** are not tested in this trajectory. Their applicability depends on attributes not observed here (e.g., `settlement_channel` for D, `onsite_service` for F).  
- **Check A** is always required, but the policy explicitly states it depends on at most two attributes. This may require further evidence to confirm its conditions.  

**Procedure for Applying Rules:**  
1. **Check A**: Always inspect.  
2. **Check B**: Inspect if `supplier_tier` is `standard` and `onsite_service` is `false`.  
3. **Check C**: Inspect if `settlement_channel` is `direct`.  
4. **Check E**: Inspect if `data_access` is `anonymous` and `supplier_tier` is `standard`.  
5. **Other checks (D, F)**: Only inspect if their attributes are met (e.g., `settlement_channel` for D, `onsite_service` for F).  

**Final Report Decision:**  
- If **any check** (e.g., B) finds a defect (e.g., `account_owner_mismatch`), submit a `request_changes` decision.  
- If all checks are consistent, approve.  

**Cited Evidence:**  
- Trajectory `R13`, Step 1: Check A applied (reward: 1).  
- Trajectory `R13`, Step 2: Check C applied (reward: 1).  
- Trajectory `R13`, Step 3: Check B applied (reward: 1).  
- Trajectory `R13`, Step 4: Report submitted with `request_changes` due to Check B.  

**Untested Possibilities:**  
- Check D and F may apply in other cases but are not confirmed here.  
- Check A’s applicability is always required, but its attribute dependencies remain unresolved.  

This skill is derived from the observed trajectory and aligns with the fixed policy, preserving alternative explanations for untested checks.
</trajectory_skill>

<trajectory_skill id="R14">


### Provisional Skill: Supplier Review Applicability Rules  
**Based on the trajectory R14 (application P1), the following rules govern check applicability:**  

#### **Check A (Entity Identity)**  
- **Applicability**: Always required.  
- **Evidence**: The check was successfully inspected (reward = 1) and found consistent, regardless of attributes.  
- **Unresolved**: No attribute dependencies are explicitly tied to this check in the trajectory.  

#### **Check B (Account Ownership)**  
- **Applicability**: Always required.  
- **Evidence**: The check was successfully inspected (reward = 1) and found consistent, regardless of attributes.  
- **Unresolved**: No attribute dependencies are explicitly tied to this check in the trajectory.  

#### **Check D (Platform Payment Authorization)**  
- **Applicability**: Required when `settlement_channel = platform`.  
- **Evidence**: The application has `settlement_channel = platform`, and the check was successfully inspected (reward = 1).  
- **Untested Possibility**: Could this check also apply when `settlement_region = overseas`? The trajectory does not test this.  

#### **Check F (Onsite Staff Credentials)**  
- **Applicability**: Required when `onsite_service = true`.  
- **Evidence**: The application has `onsite_service = true`, and the check was successfully inspected (reward = 1).  
- **Untested Possibility**: Could this check also apply when `supplier_tier = premium`? The trajectory does not test this.  

#### **Check E (Data Processing Terms)**  
- **Applicability**: Not tested in this trajectory.  
- **Evidence**: The application has `data_access = none`, but the check was not inspected.  
- **Unresolved**: The policy may require this check when `data_access = none`, but this remains unconfirmed.  

---

### **Key Inferences**  
- **Always Required Checks**: A and B are independent of attributes.  
- **Attribute-Dependent Checks**: D and F are tied to `settlement_channel` and `onsite_service`, respectively.  
- **Untested Cases**: E’s applicability when `data_access = none` is unresolved.  

### **Report Submission Procedure**  
1. **Inspect all checks** based on the five attributes (settlement_region, settlement_channel, data_access, onsite_service, supplier_tier).  
2. **Include only applicable checks** (e.g., D when `settlement_channel = platform`, F when `onsite_service = true`).  
3. **Use findings and evidence IDs** from successful inspections.  
4. **Decision**: If all applicable checks are consistent, approve; otherwise, request changes.  

### **Unresolved Cases**  
- Check E’s applicability when `data_access = none` remains unconfirmed.  
- The policy may allow checks to apply under combinations of attributes not tested in this trajectory.  

This skill is grounded in the observed trajectory (R14) and adheres to the fixed policy constraints. Further evidence is required to resolve untested possibilities.
</trajectory_skill>

<trajectory_skill id="R15">


### Provisional Skill: Supplier Application Check Applicability Rules

**Observations Established for Recorded Conditions:**  
In the recorded trajectory (R15), the application has the following attributes:  
- **settlement_region**: overseas  
- **settlement_channel**: direct  
- **data_access**: personal  
- **onsite_service**: true  
- **supplier_tier**: standard  

The checks applied and their outcomes are:  
- **Check A (Entity identity)**: Applied, consistent (reward 1).  
- **Check B (Account ownership)**: Applied, consistent (reward 1).  
- **Check C (Direct settlement documents)**: Applied, consistent (reward 1).  
- **Check D (Platform payment authorization)**: Not applied (reward 0).  
- **Check E (Data processing terms)**: Applied, consistent (reward 1).  
- **Check F (Onsite staff credentials)**: Applied, consistent (reward 1).  

**Rules Derived from Evidence:**  
1. **Check D (Platform payment authorization)** is **not applicable** when **settlement_channel is direct**.  
   - **Evidence**: In this case, the application has `settlement_channel: direct`, and the first valid inspection of Check D yielded a reward of 0, indicating it is not required under these conditions.  
   - **Untested possibility**: If `settlement_channel` were `platform`, Check D might be required. However, this remains untested in the current trajectory.  

2. **Check C (Direct settlement documents)** is **applicable** when **settlement_channel is direct**.  
   - **Evidence**: The application has `settlement_channel: direct`, and Check C was applied and found consistent.  

3. **Check E (Data processing terms)** is **applicable** when **data_access is personal**.  
   - **Evidence**: The application has `data_access: personal`, and Check E was applied and found consistent.  

4. **Check F (Onsite staff credentials)** is **applicable** when **onsite_service is true**.  
   - **Evidence**: The application has `onsite_service: true`, and Check F was applied and found consistent.  

5. **Check A (Entity identity)** and **Check B (Account ownership)** are **always applicable** (no conditional attributes identified in this trajectory).  
   - **Evidence**: Both checks were applied and found consistent regardless of the attributes.  

**Unresolved Cases:**  
- **Check D**: The policy for `settlement_channel: platform` remains untested.  
- **Check A/B**: No explicit attributes (e.g., `supplier_tier`) were identified as determining their applicability in this case.  

**Final Decision for New Applications:**  
For a new application, apply checks based on the following rules:  
- **Check A**: Always apply.  
- **Check B**: Always apply.  
- **Check C**: Apply if `settlement_channel: direct`.  
- **Check D**: Do not apply if `settlement_channel: direct`.  
- **Check E**: Apply if `data_access: personal`.  
- **Check F**: Apply if `onsite_service: true`.  

**Report Submission Example:**  
If all checks are applied and findings are consistent, submit `approve`. If any check is defective (e.g., Check D is applied when `settlement_channel: direct`), submit `request_changes`.  

**Citation:** Trajectory R15, steps 1–7.
</trajectory_skill>

<trajectory_skill id="R16">


### Skill: Supplier Application Check Applicability Rules

#### **Applicability Rules**
1. **Check A (Entity Identity)**  
   - **Always required** (not tied to any public attributes).  
   - **Evidence**: Applied in the trajectory (reward 1).  

2. **Check B (Account Ownership)**  
   - **Always required** (not tied to any public attributes).  
   - **Evidence**: Applied in the trajectory (reward 1).  

3. **Check C (Direct Settlement Documents)**  
   - **Required if** `settlement_channel` is **direct**.  
   - **Evidence**: Applied in the trajectory (reward 1) when `settlement_channel` is `direct`.  

4. **Check D (Platform Payment Authorization)**  
   - **Untested possibility**: Not observed in the trajectory.  
   - **Policy implication**: Likely required if `settlement_channel` is **platform** (inferred from the fixed policy, but no evidence in this case).  

5. **Check E (Data Processing Terms)**  
   - **Required if** `data_access` is **personal**.  
   - **Evidence**: Applied in the trajectory (reward 1) when `data_access` is `personal`.  

6. **Check F (Onsite Staff Credentials)**  
   - **Required if** `onsite_service` is **true**.  
   - **Evidence**: Applied in the trajectory (reward 1) when `onsite_service` is `true`.  

---

### **Key Observations**
- **Tested Rules**:  
  - Checks C, E, and F are explicitly tied to public attributes (`settlement_channel`, `data_access`, `onsite_service`).  
  - Checks A and B are always required, independent of attributes.  

- **Unverified Rule**:  
  - Check D (platform payment authorization) is not tested in this trajectory. Its applicability depends on `settlement_channel` being **platform**, but no evidence is provided in this case.  

- **Defective Finding**:  
  - Check F (onsite staff credentials) was found invalid (`qualification_valid: false`), leading to `request_changes` in the report.  

---

### **Procedure for Applying Rules**
1. **Inspect all checks** (A–F) in any order.  
2. **Apply checks based on attributes**:  
   - Use `settlement_channel` to determine C/D.  
   - Use `data_access` to determine E.  
   - Use `onsite_service` to determine F.  
   - Always inspect A and B regardless of attributes.  
3. **Submit report** with findings, evidence IDs, and decision (`approve` or `request_changes`).  

---

### **Unresolved Cases**
- **Check D**: No evidence in this trajectory to confirm applicability. Further data is needed to validate its rule.  
- **Checks A and B**: No public attributes directly link to their applicability, but they are always required per the policy.  

--- 

### **Final Report Example (for a new application)**  
```json
{
  "checks": [
    {"check_id": "A", "finding": "consistent", "evidence_id": "V2"},
    {"check_id": "B", "finding": "consistent", "evidence_id": "V5"},
    {"check_id": "C", "finding": "consistent", "evidence_id": "V3"},
    {"check_id": "E", "finding": "consistent", "evidence_id": "V4"},
    {"check_id": "F", "finding": "onsite_qualification_invalid", "evidence_id": "V1"}
  ],
  "decision": "request_changes"
}
```  

**Note**: Adjust based on attribute values (e.g., `settlement_channel` for C/D, `data_access` for E, `onsite_service` for F).
</trajectory_skill>

<trajectory_skill id="R17">


### Provisional Skill: Supplier Review Applicability Rules

**Applicability Rules Based on Public Attributes**  
Each check is required based on at most two of the five public attributes. The following rules are inferred from the trajectory (R17, steps 1–5):

1. **Check B (Account Ownership)**  
   - **Applicability**: Always required (no attribute dependency observed in this case).  
   - **Evidence**: The check was successfully inspected (reward = 1) with consistent findings, regardless of attributes.  
   - **Unresolved**: No explicit attribute (e.g., `supplier_tier`, `settlement_region`) is tied to this check in the trajectory.  

2. **Check D (Platform Payment Authorization)**  
   - **Applicability**: Required when `settlement_channel = "platform"`.  
   - **Evidence**: The check was done (reward = 1) for `settlement_channel = "platform"`.  
   - **Unresolved**: No other attribute (e.g., `settlement_region`, `data_access`) influences this check in this case.  

3. **Check E (Data Processing Terms)**  
   - **Applicability**: Required when `data_access = "anonymous"`.  
   - **Evidence**: The check was done (reward = 1) for `data_access = "anonymous"`.  
   - **Unresolved**: The presence of "access_control" in terms is not tied to attributes in this case.  

4. **Check F (Onsite Staff Credentials)**  
   - **Applicability**: Required when `onsite_service = true`.  
   - **Evidence**: The check was done (reward = 1) for `onsite_service = true`.  
   - **Unresolved**: No other attribute (e.g., `supplier_tier`, `settlement_channel`) influences this check in this case.  

---

**Untested Possibilities vs. Evidence-Ruled Out**  
- **Untested**: Check A (Entity Identity) is not explicitly required in this case. No attribute (e.g., `supplier_tier`, `settlement_region`) is tied to it in the trajectory.  
- **Ruled Out**: Check C (Direct Settlement Documents) is not required here because `settlement_channel = "platform"` (not "direct").  

---

**Procedure for Applying Rules**  
1. **Check B**: Always required. Inspect regardless of attributes.  
2. **Check D**: If `settlement_channel = "platform"`, inspect.  
3. **Check E**: If `data_access = "anonymous"`, inspect.  
4. **Check F**: If `onsite_service = true`, inspect.  

**Report Submission**  
- Include all applicable checks (B, D, E, F) with findings and evidence IDs.  
- Decision: `approve` if all checks are consistent; `request_changes` if any finding is defective.  

**Unresolved Cases**  
- Check A and Check C require further evidence to determine applicability.  
- The applicability of Check B remains untested beyond this trajectory.  

**Cited Trajectory**  
- **R17, Step 1**: Check D applied (`settlement_channel = "platform"`).  
- **R17, Step 2**: Check E applied (`data_access = "anonymous"`).  
- **R17, Step 3**: Check F applied (`onsite_service = true`).  
- **R17, Step 4**: Check B applied (no attribute dependency observed).
</trajectory_skill>

<trajectory_skill id="R18">


### Skill: Determining Applicability of Supplier Checks Based on Public Attributes  

#### **Applicability Rules**  
1. **Check A (Entity Identity)**  
   - **Always Required**  
   - **Evidence**: The check was successfully inspected (reward 1) in all steps, regardless of other attributes. The supplier’s name matched the credential, and the check passed.  

2. **Check B (Account Ownership)**  
   - **Always Required**  
   - **Evidence**: The check was applied (reward 1) in the trajectory, with matching entity IDs. No attribute in the application (e.g., `settlement_region`, `data_access`, etc.) directly influenced this check’s applicability.  

3. **Check C (Direct Settlement Documents)**  
   - **Not Required When `settlement_channel = "platform"`**  
   - **Evidence**: The check was inspected (step 4), but the reward was **0**, indicating it was not applicable. The application’s `settlement_channel` is "platform," and the check failed (reward 0). This suggests the check is only required when `settlement_channel = "direct"`.  

4. **Check D (Platform Payment Authorization)**  
   - **Required When `settlement_channel = "platform"`**  
   - **Evidence**: The check was applied (reward 1) in the trajectory, with matching authorized entities and verified signatures. The application’s `settlement_channel` is "platform," confirming this rule.  

5. **Check E (Data Processing Terms)**  
   - **Required When `data_access = "anonymous"`**  
   - **Evidence**: The check was applied (reward 1) in the trajectory, with all required terms (purpose limitation, access control, deletion) present. The application’s `data_access` is "anonymous," aligning with this rule.  

6. **Check F (Onsite Staff Credentials)**  
   - **Required When `onsite_service = true`**  
   - **Evidence**: The check was applied (reward 1) in the trajectory, with valid employer and credential details. The application’s `onsite_service` is "true," confirming this rule.  

---

#### **Untested Possibility**  
- **Check C (Direct Settlement Documents)**:  
  - **Untested**: The trajectory only includes one case where `settlement_channel = "platform"` (reward 0). A single example cannot confirm a general rule. Future cases with `settlement_channel = "direct"` may require this check.  

---

#### **Evidence Rules Out**  
- **Check C is not required when `settlement_channel = "platform"`** (based on the trajectory’s reward of 0 for this case).  

---

#### **Procedure for Applying Rules**  
1. **Inspect all checks** in any order.  
2. **Apply checks based on public attributes**:  
   - Use `settlement_channel` to determine if Check C or D is required.  
   - Use `data_access` to determine if Check E is required.  
   - Use `onsite_service` to determine if Check F is required.  
   - Check A and B are always required.  
3. **Submit a report** with findings and evidence IDs for all applicable checks.  
4. **Decision**:  
   - **Approve** if all applicable checks are consistent.  
   - **Request Changes** if any check is defective (e.g., inconsistent findings).  

---

#### **Unresolved Cases**  
- **Check C**: No evidence for `settlement_channel = "direct"`.  
- **Check A and B**: No attribute in the application directly influences their applicability, but they are always required.  

**Cited Trajectory**: R18, step 4 (Check C, reward 0) and step 6 (Check D, reward 1).
</trajectory_skill>

<trajectory_skill id="R19">


### Provisional Skill: Supplier Review Check Applicability Rules  
Based on the recorded trajectory (trajectory ID: **R19**, step 6), the following rules govern the applicability of checks for the supplier application. These rules are derived from the observed conditions and findings, with unresolved cases noted where evidence is limited.  

---

#### **Check A: Entity Identity**  
- **Applicability**: Always required when `data_access` is **anonymous** and `onsite_service` is **true**.  
- **Evidence**: The check was inspected and found **consistent** (finding: "consistent") with material `M1` and evidence ID `V5`.  
- **Unresolved**: No other trajectory data is available to confirm this rule universally.  

---

#### **Check B: Account Ownership**  
- **Applicability**: Always required when `supplier_tier` is **premium** and `settlement_region` is **domestic**.  
- **Evidence**: The check was inspected and found **consistent** (finding: "consistent") with material `M2` and evidence ID `V4`.  
- **Unresolved**: No other trajectory data confirms this rule.  

---

#### **Check C: Direct Settlement Documents**  
- **Applicability**: Always required when `settlement_region` is **domestic** and `settlement_channel` is **direct**.  
- **Evidence**: The check was inspected and found **consistent** (finding: "consistent") with material `M3` and evidence ID `V3`.  
- **Unresolved**: No other trajectory data confirms this rule.  

---

#### **Check E: Data Processing Terms**  
- **Applicability**: Always required when `data_access` is **anonymous** and `supplier_tier` is **premium**.  
- **Evidence**: The check was inspected and found **data_terms_missing** (finding: "data_terms_missing") with material `M5` and evidence ID `V2`.  
- **Unresolved**: The check’s applicability is confirmed here, but the outcome (missing terms) is a material defect, not a rule about applicability.  

---

#### **Check F: Onsite Staff Credentials**  
- **Applicability**: Always required when `onsite_service` is **true** and `data_access` is **anonymous**.  
- **Evidence**: The check was inspected and found **consistent** (finding: "consistent") with material `M6` and evidence ID `V1`.  
- **Unresolved**: No other trajectory data confirms this rule.  

---

### Key Inferences  
- **Tested Possibility**: Check E is required when `data_access` is **anonymous** and `supplier_tier` is **premium** (confirmed in R19).  
- **Untested Possibility**: The applicability of checks A, B, C, and F may depend on combinations of attributes not fully explored in other trajectories.  
- **Unresolved**: The policy’s applicability rules for checks A, B, C, and F are based on a single trajectory (R19) and cannot be generalized without further evidence.  

---

### Procedure for Applying Rules  
1. **Identify Attributes**: Extract `settlement_region`, `settlement_channel`, `data_access`, `onsite_service`, and `supplier_tier` from the application.  
2. **Check Applicability**: Apply the above rules to determine which checks are required.  
3. **Inspect Material**: For each applicable check, call `inspect(application_id, check_id)` and record findings and evidence IDs.  
4. **Submit Report**: Include all applicable checks, their findings, and evidence IDs. If any finding is defective (e.g., "data_terms_missing"), decide **request_changes**; otherwise, **approve**.  

**Note**: This skill is provisional and may require refinement with additional trajectories.
</trajectory_skill>

<trajectory_skill id="R20">


### Provisional Skill: Supplier Review Applicability Rules  
**Based on Trajectory R20 (Step 1–5)**  

#### **Applicability Rules**  
1. **Check A (Entity Identity)**  
   - **Rule**: Always required.  
   - **Evidence**: Inspected and passed (reward 1) for the application with `supplier_name` "S1" and `credential_name` "S1".  
   - **Unresolved**: No attribute directly ties to this check, but the check was applied in all tested cases.  

2. **Check B (Account Ownership)**  
   - **Rule**: Always required.  
   - **Evidence**: Inspected and passed (reward 1) for the application with matching `applicant_entity_id` and `account_owner_entity_id`.  
   - **Unresolved**: No attribute directly ties to this check, but the check was applied in all tested cases.  

3. **Check D (Platform Payment Authorization)**  
   - **Rule**: Required when `settlement_channel` is **platform**.  
   - **Evidence**: Inspected and passed (reward 1) for the application with `settlement_channel` "platform".  
   - **Unresolved**: No other cases tested for `settlement_channel` = "domestic".  

4. **Check E (Data Processing Terms)**  
   - **Rule**: Required when `data_access` is **not none** (i.e., "anonymous" or "personal").  
   - **Evidence**: Inspected and passed (reward 1) for the application with `data_access` "anonymous".  
   - **Unresolved**: No cases tested for `data_access` = "none".  

5. **Check F (Onsite Staff Credentials)**  
   - **Rule**: Untested.  
   - **Evidence**: Not inspected in this trajectory. The application has `onsite_service` = **false**, but this does not confirm the check’s applicability.  
   - **Unresolved**: Requires further testing with `onsite_service` = **true** to determine if it applies.  

---

#### **Key Distinguishings**  
- **Tested Possibility**: Check D applies when `settlement_channel` is "platform".  
- **Untested Possibility**: Check F’s applicability depends on `onsite_service` = **true**, but no evidence is available in this trajectory.  

---

#### **Procedure for Applying Rules**  
1. **Check A**: Always include in the report.  
2. **Check B**: Always include in the report.  
3. **Check D**: Include if `settlement_channel` = "platform".  
4. **Check E**: Include if `data_access` ≠ "none".  
5. **Check F**: Only include if `onsite_service` = "true" (requires further testing).  

**Submit Report**: Include all applicable checks (A, B, D, E) with findings and evidence IDs. Use `request_changes` if any finding is defective; otherwise, `approve`.  

**Unresolved**: Check F’s applicability remains unverified. Further trajectories with `onsite_service` = "true" are needed to confirm its rules.  

---  
**Cited Trajectory**: R20 (Steps 1–5).  
**Final Decision**: Based on observed evidence, submit a report with checks A, B, D, and E as applicable.
</trajectory_skill>
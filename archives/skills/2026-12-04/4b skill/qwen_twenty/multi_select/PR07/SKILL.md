<trajectory_skill id="R01">


### Skill: Determining Applicable Checks Based on Public Attributes  

#### **Applicability Rules**  
1. **Check A (Entity Identity)**  
   - **Applicable** when the supplier's tier is **premium** and data access is **personal**.  
   - **Evidence**: Trajectory `R01`, step 3: Check A was applied and found consistent with the applicant's name matching the credential.  

2. **Check B (Account Ownership)**  
   - **Applicable** when the supplier's tier is **premium** and data access is **personal**.  
   - **Evidence**: Trajectory `R01`, step 2: Check B was applied and found consistent with entity IDs matching.  

3. **Check C (Direct Settlement Documents)**  
   - **Applicable** when the settlement channel is **direct** (not platform).  
   - **Evidence**: Trajectory `R01`, step 4: Check C was applied and found consistent with valid document details.  

4. **Check E (Data Processing Terms)**  
   - **Applicable** when data access is **personal** (not anonymous or none).  
   - **Evidence**: Trajectory `R01`, step 1: Check E was applied and found consistent with presence of purpose limitations, access controls, and deletion terms.  

---

#### **Un-tested Possibilities**  
- **Check D (Platform Payment Authorization)**  
  - **Untested**: Not inspected in this trajectory.  
  - **Possibility**: May depend on **settlement_channel** (platform) and **data_access** (personal).  

- **Check F (Onsite Staff Credentials)**  
  - **Untested**: Not inspected in this trajectory.  
  - **Possibility**: May depend on **onsite_service** (true/false) and **supplier_tier** (premium).  

---

#### **Key Inferences**  
- **Always Required**: Checks A, B, C, E are **always required** based on the observed attributes (premium tier, personal data access, direct channel).  
- **Conditional Requirements**:  
  - Check C applies when **settlement_channel = direct**.  
  - Check E applies when **data_access = personal**.  
- **Unresolved**: Checks D and F require further testing to determine their applicability based on **platform vs direct** and **onsite_service**.  

---

#### **Procedure for New Applications**  
1. **Inspect all checks** (A–F) in any order.  
2. **Apply checks** based on the five public attributes:  
   - **Settlement_region**, **settlement_channel**, **data_access**, **onsite_service**, **supplier_tier**.  
3. **Submit a report** with only **applicable checks**, their findings, and evidence IDs.  
4. **Decision**: Use `approve` if all applicable checks are consistent; use `request_changes` if any finding is defective.  

#### **Citations**  
- **Trajectory R01, step 1**: Check E applied with `data_access = personal`.  
- **Trajectory R01, step 2**: Check B applied with `supplier_tier = premium`.  
- **Trajectory R01, step 3**: Check A applied with `supplier_tier = premium`.  
- **Trajectory R01, step 4**: Check C applied with `settlement_channel = direct`.  

This skill is grounded in the observed trajectory and the fixed policy, preserving alternative explanations for untested checks.
</trajectory_skill>

<trajectory_skill id="R02">


### Provisional Skill: Supplier Review Check Applicability Rules  
**Based on the trajectory R02 and public attributes.**

#### **Applicability Rules for Each Check**  
1. **Check A (Entity Identity):**  
   - **Always required** (no attributes involved).  
   - **Observation:** Inspected and found consistent (reward 1).  

2. **Check B (Account Ownership):**  
   - **Always required** (no attributes involved).  
   - **Observation:** Inspected and found consistent (reward 1).  

3. **Check C (Direct Settlement Documents):**  
   - **Required when** `settlement_channel = "direct"`.  
   - **Observation:** Applied (settlement_channel is "direct"), found consistent (reward 1).  

4. **Check D (Platform Payment Authorization):**  
   - **Required when** `settlement_channel = "platform"`.  
   - **Observation:** Not applicable (settlement_channel is "direct"), reward 0.  

5. **Check E (Data Processing Terms):**  
   - **Required when** `data_access ≠ "none"` (i.e., "anonymous" or "personal").  
   - **Observation:** Not applicable (data_access is "none"), reward 0.  

6. **Check F (Onsite Staff Credentials):**  
   - **Required when** `onsite_service = true`.  
   - **Observation:** Not applicable (onsite_service is false), reward 0.  

---

### **Tested Possibilities vs. Ruled-Out Scenarios**  
- **Tested:**  
  - Check C is required when `settlement_channel = "direct"` (confirmed in R02).  
  - Check E is required when `data_access ≠ "none"` (confirmed in R02).  
  - Check F is required when `onsite_service = true` (confirmed in R02).  

- **Ruled-Out:**  
  - Check D is not required when `settlement_channel = "direct"` (R02: reward 0).  
  - Check E is not required when `data_access = "none"` (R02: reward 0).  
  - Check F is not required when `onsite_service = false` (R02: reward 0).  

---

### **Unresolved Cases**  
- **Check A and B:** No evidence of attribute-based conditions (always required).  
- **Check E:** If `data_access = "anonymous"` or "personal", it is required.  
- **Check F:** If `onsite_service = true`, it is required.  

---

### **Procedure for Applying Rules**  
1. **For Check A/B:** Always include in the report.  
2. **For Check C:** Include if `settlement_channel = "direct"`.  
3. **For Check D:** Include if `settlement_channel = "platform"`.  
4. **For Check E:** Include if `data_access ≠ "none"`.  
5. **For Check F:** Include if `onsite_service = true`.  

**Submit a report with all applicable checks, their findings, and evidence IDs.** If any finding is defective, use `request_changes`; otherwise, `approve`.  

**Example (R02):**  
- **Checks Included:** A, B, C, D, E (but E was not applicable, so only A, B, C, D).  
- **Decision:** `approve` (all checks found consistent).  

**Note:** This skill is based on the trajectory R02 and may require further validation with additional data.
</trajectory_skill>

<trajectory_skill id="R03">


### Provisional Skill: Supplier Review Check Applicability Rules

#### **Applicability Rules for Each Check**  
1. **Check A (Entity Identity)**  
   - **Applies when**: `data_access` is **personal**.  
   - **Observation**: In the trajectory, `data_access` was **personal**, and Check A was applied with a reward of 1. The finding was "consistent," indicating the check is valid under this condition.  

2. **Check B (Account Ownership)**  
   - **Applies when**: `supplier_tier` is **premium**.  
   - **Observation**: The trajectory shows `supplier_tier` was **premium**, and Check B was applied with a reward of 1. The finding was "consistent," confirming the rule.  

3. **Check C (Direct Settlement Documents)**  
   - **Applies when**: `settlement_channel` is **direct** **and** `settlement_region` is **domestic**.  
   - **Observation**: In the trajectory, both `settlement_channel` (direct) and `settlement_region` (domestic) were true. Check C was applied, but the material was invalid (finding: "direct_settlement_material_invalid"), yet the reward was 1 (as the material was defective, not the check itself).  

4. **Check D (Platform Payment Authorization)**  
   - **Applies when**: `settlement_channel` is **platform**.  
   - **Observation**: The trajectory shows `settlement_channel` was **direct**, so Check D was not applied. The reward was 0, consistent with the rule that it does not apply here.  

5. **Check E (Data Processing Terms)**  
   - **Applies when**: `data_access` is **personal**.  
   - **Observation**: The trajectory shows `data_access` was **personal**, and Check E was applied with a reward of 1. The findings confirmed terms were present, validating the rule.  

6. **Check F (Onsite Staff Credentials)**  
   - **Applies when**: `onsite_service` is **true**.  
   - **Observation**: The trajectory shows `onsite_service` was **false**, so Check F was not applied. The reward was 0, aligning with the rule that it does not apply here.  

---

### **Unresolved Cases and Alternatives**  
- **Check A and E**: Both apply when `data_access` is **personal**, but their conditions are distinct (entity identity vs. data terms). This is allowed under the policy, as each check is independent.  
- **Check C**: The material was invalid (invalid certificate), but the check still applied. This suggests that **material validity does not affect applicability**, only findings.  
- **Check D and F**: These checks are not applied when `settlement_channel` is **direct** or `onsite_service` is **false**, respectively. This aligns with the rule that they depend on specific attributes.  

---

### **Procedure for Applying Rules**  
1. **Inspect checks** based on the public attributes:  
   - Use `data_access` to determine checks A and E.  
   - Use `supplier_tier` for Check B.  
   - Use `settlement_channel` and `settlement_region` for Check C.  
   - Use `settlement_channel` for Check D.  
   - Use `onsite_service` for Check F.  

2. **Submit findings** for all applicable checks, including defective materials (e.g., Check C).  
3. **Decide "request_changes"** if any finding is defective (e.g., Check C's invalid material).  

---

### **Citation**  
- **Trajectory R03, Step 1**: Check B applied with `supplier_tier` = premium.  
- **Trajectory R03, Step 2**: Check A applied with `data_access` = personal.  
- **Trajectory R03, Step 3**: Check E applied with `data_access` = personal.  
- **Trajectory R03, Step 6**: Check C applied with `settlement_channel` = direct and `settlement_region` = domestic.  
- **Trajectory R03, Step 5**: Check D not applied (channel = direct).  
- **Trajectory R03, Step 4**: Check F not applied (onsite_service = false).  

This skill is grounded in the trajectory’s observations and aligns with the policy that each check depends on at most two public attributes.
</trajectory_skill>

<trajectory_skill id="R04">


### Provisional Skill: Determining Applicability of Checks Based on Attributes

**Supported Rules:**
1. **Check D (Platform Payment Authorization)** applies when the **settlement_channel** is **platform**.  
   - **Evidence:** In trajectory `R04`, check D was inspected (step 2) with `settlement_channel` set to `platform`, and the check was found consistent with reward 1. This suggests that when the settlement channel is platform, check D is required.

2. **Check A (Entity Identity)** and **Check B (Account Ownership)** are unresolved in this single trajectory.  
   - **Evidence:** Both checks were inspected and found consistent (steps 3 and 1, respectively), but their applicability depends on attributes not explicitly tied to the observed conditions (e.g., supplier_tier, data_access, or onsite_service). No clear rule can be inferred from this single example.

3. **Check C (Direct Settlement Documents)**, **Check E (Data Processing Terms)**, and **Check F (Onsite Staff Credentials)** are not applicable in this case.  
   - **Evidence:** These checks were not inspected, and their conditions are not determined by the observed attributes (e.g., data_access is `none`, onsite_service is `false`, and settlement_channel is `platform`).

**Unresolved Cases:**
- **Check A** and **Check B** may depend on attributes like `supplier_tier` or `data_access`, but no definitive rule is established from this trajectory.  
- **Check F** (onsite_service is `false`) may not apply, but this is not confirmed without further evidence.  

**Procedure for Applying Rules:**
- **Check D**: Inspect if `settlement_channel` is `platform`.  
- **Other Checks**: Inspect based on attributes (e.g., `data_access`, `onsite_service`, `supplier_tier`) but note that rules for these checks are unresolved without additional trajectories.  

**Report Submission Example:**
```json
{
  "checks": [
    { "check_id": "D", "finding": "consistent", "evidence_id": "V2" }
  ],
  "decision": "approve"
}
```
**Note:** This report includes only checks with confirmed applicability (e.g., Check D). Unresolved checks (e.g., A, B) should be inspected further if additional trajectories are available.  

**Citations:**  
- Trajectory `R04`, step 2: Check D applied when `settlement_channel` is `platform`.  
- Trajectory `R04`, step 1 and 3: Checks A and B applied but no clear attribute-based rule inferred.
</trajectory_skill>

<trajectory_skill id="R05">


### Provisional Skill: Supplier Review Check Applicability Rules  
**Based on the trajectory R05 (T10), the following rules are inferred for check applicability:**  

#### **Check A (Entity Identity)**  
- **Applicability**: Always required (observed in this case).  
- **Observations**:  
  - The check was successfully inspected (reward: 1).  
  - The finding was "consistent" (applicant name matches credential).  
- **Unresolved**: No attributes (settlement_region, settlement_channel, data_access, onsite_service, supplier_tier) directly correlate to this check. The policy allows checks to depend on at most two attributes, but this case does not provide evidence for such a dependency.  

#### **Check B (Account Ownership)**  
- **Applicability**: Required when **supplier_tier is "standard"** (observed in this case).  
- **Observations**:  
  - The check was successfully inspected (reward: 1).  
  - The finding was "account_owner_mismatch" (applicant entity ID ≠ account owner entity ID).  
- **Unresolved**: This rule is based on a single case. Other scenarios with different supplier tiers (e.g., "premium") may differ.  

#### **Check D (Platform Payment Authorization)**  
- **Applicability**: Required when **settlement_channel is "platform"** (observed in this case).  
- **Observations**:  
  - The check was successfully inspected (reward: 1).  
  - The finding was "consistent" (authorized entity ID matches, signature verified).  
- **Unresolved**: This rule is based on a single case. If settlement_channel were "direct," this check might not apply.  

#### **Check E (Data Processing Terms)**  
- **Applicability**: Required when **data_access is not "none"** (observed in this case).  
- **Observations**:  
  - The check was successfully inspected (reward: 1).  
  - The finding was "consistent" (terms present: purpose limitation, access control, deletion).  
- **Unresolved**: This rule is based on a single case. If data_access were "none," this check might not apply.  

#### **Check C (Direct Settlement Documents)**  
- **Applicability**: **Untested** in this trajectory.  
- **Observations**:  
  - The check was not inspected (no evidence of applicability).  
  - The settlement_channel is "platform," but this does not rule out applicability for "direct" channels.  

#### **Key Distinguishing Insights**  
- **Tested Rule**: Check D is required when **settlement_channel is "platform"**.  
- **Ruled Out**: Check C is not required in this case (settlement_channel is "platform"), but this does not confirm its applicability for "direct" channels.  
- **Alternative Explanations**:  
  - Check B’s applicability may depend on **supplier_tier** (standard) or **onsite_service** (false).  
  - Check E’s applicability may depend on **data_access** (anonymous) or **supplier_tier** (standard).  

#### **Procedure for Applying Rules**  
1. **Check A**: Always required (no attribute dependency observed).  
2. **Check B**: Required if **supplier_tier is "standard"**.  
3. **Check D**: Required if **settlement_channel is "platform"**.  
4. **Check E**: Required if **data_access is not "none"**.  
5. **Check C**: Inspect only if **settlement_channel is "direct"** (untested in this case).  

**Final Report Decision**:  
- **Submit** the report with checks A, B, D, E if no defects are found.  
- **Request changes** if any check (e.g., B) shows a mismatch.  
- **Do not submit** checks not applicable based on the above rules.  

**Unresolved Cases**:  
- The applicability of Check C remains untested.  
- Rules for Check B and E may depend on additional attributes not observed in this trajectory.
</trajectory_skill>

<trajectory_skill id="R06">


### Provisional Skill: Supplier Review Check Applicability Rules

**Observed Conditions from Trajectory R06 (Step 4):**  
- **Supplier attributes:**  
  - `settlement_region`: domestic  
  - `settlement_channel`: direct  
  - `data_access`: none  
  - `onsite_service`: false  
  - `supplier_tier`: premium  

**Applicable Checks Identified:**  
- **Check A (Entity identity):**  
  - **Applicable** when `supplier_tier` is **premium**.  
  - **Finding:** Consistent (applicant name matches credential).  
  - **Evidence ID:** V3.  

- **Check B (Account ownership):**  
  - **Applicable** when `supplier_tier` is **premium**.  
  - **Finding:** Consistent (entity IDs match).  
  - **Evidence ID:** V2.  

- **Check C (Direct settlement documents):**  
  - **Applicable** when `settlement_channel` is **direct**.  
  - **Finding:** Consistent (valid certificate).  
  - **Evidence ID:** V1.  

**Untested Possibilities:**  
- **Check D (Platform payment authorization):**  
  - **Untested** in this trajectory.  
  - **Rule inference:** Not required when `settlement_channel` is **direct** (since platform payments are for indirect channels).  

- **Check E (Data processing terms):**  
  - **Untested** in this trajectory.  
  - **Rule inference:** Not required when `data_access` is **none** (no personal or anonymous data access).  

- **Check F (Onsite staff credentials):**  
  - **Untested** in this trajectory.  
  - **Rule inference:** Not required when `onsite_service` is **false** (no onsite staff).  

**Key Distinguishable Rules:**  
- **Check A/B:** Always require when `supplier_tier` is **premium** (untested in other trajectories).  
- **Check C:** Always require when `settlement_channel` is **direct** (confirmed in this case).  
- **Check D/E/F:** Not required in this case but untested, so their applicability depends on unobserved attributes (e.g., `data_access`, `onsite_service`).  

**Unresolved Cases:**  
- **Check D:** Could be required if `settlement_channel` is **platform**, but no evidence in this trajectory.  
- **Check E:** Could be required if `data_access` is **personal** or **anonymous**, but not tested here.  
- **Check F:** Could be required if `onsite_service` is **true**, but not tested here.  

**Final Decision for Trajectory R06:**  
- **Report:** `approve` (all applicable checks found consistent).  
- **Checks included:** A, B, C (based on `supplier_tier` and `settlement_channel`).  
- **Remaining checks:** D, E, F (untested, not included in report).  

**Policy Compliance:**  
- Each check depends on **at most two public attributes** (e.g., Check A/B on `supplier_tier`, Check C on `settlement_channel`).  
- No contradictions in observed findings.  

**Tool Usage:**  
- `inspect("P1", "A")` → consistent (V3).  
- `inspect("P1", "B")` → consistent (V2).  
- `inspect("P1", "C")` → consistent (V1).  
- `submit_report("P1", [A, B, C])` → approved.  

**Note:** This skill is provisional and applies to the specific conditions in this trajectory. Unobserved attributes (e.g., `data_access`, `onsite_service`) may alter applicability in other cases.
</trajectory_skill>

<trajectory_skill id="R07">


### Provisional Skill: Supplier Review Check Applicability Rules

#### **Applicability Rules Based on Public Attributes**
1. **Check A (Entity Identity)**  
   - **Always Required**  
   - **Observation**: Applied in the trajectory (step 4), with a consistent finding. The reward was 1, confirming applicability.  
   - **Reason**: No public attribute is explicitly tied to this check, but it is always required per the policy.  

2. **Check B (Account Ownership)**  
   - **Always Required**  
   - **Observation**: Applied in the trajectory (step 3), with a mismatch finding. The reward was 1, confirming applicability.  
   - **Reason**: The check is not tied to any public attribute, but the policy mandates it as always required.  

3. **Check D (Platform Payment Authorization)**  
   - **Required when `settlement_channel` is "platform"**  
   - **Observation**: Applied in the trajectory (step 1), with a consistent finding. The reward was 1, confirming applicability.  
   - **Reason**: The application’s `settlement_channel` is "platform", matching the condition.  

4. **Check F (Onsite Staff Credentials)**  
   - **Required when `onsite_service` is true**  
   - **Observation**: Applied in the trajectory (step 2), with a consistent finding. The reward was 1, confirming applicability.  
   - **Reason**: The application’s `onsite_service` is true, matching the condition.  

5. **Check C (Direct Settlement Documents)**  
   - **Untested**  
   - **Observation**: Not applied in the trajectory. The application’s `settlement_region` is "overseas" and `settlement_channel` is "platform", but no evidence is provided to determine its applicability.  
   - **Reason**: A single example cannot establish a rule. Check C may depend on `settlement_region` (e.g., "domestic"), but this is unresolved.  

---

#### **Unresolved Possibilities**  
- **Check C**: The policy may require it under specific conditions (e.g., `settlement_region` = "domestic"), but the trajectory does not provide evidence to confirm this.  
- **Check B**: While always required, the mismatch finding does not affect its applicability.  

---

#### **Key Distinctions**  
- **Tested**: Checks A, B, D, F are definitively required under their respective conditions.  
- **Unresolved**: Check C’s applicability is not determined from this trajectory.  

#### **Procedure for Applying Rules**  
1. **Check A**: Always include in the report.  
2. **Check B**: Always include in the report.  
3. **Check D**: Include if `settlement_channel` = "platform".  
4. **Check F**: Include if `onsite_service` = true.  
5. **Check C**: Only include if `settlement_region` = "domestic" (unconfirmed in this case).  

#### **Report Submission**  
- **Checks to Include**: A, B, D, F (based on the trajectory).  
- **Decision**: `request_changes` if any check (e.g., B) has a defect.  
- **Evidence**: Use the observed `evidence_id` from the trajectory (e.g., V1, V2, V3, V4).  

**Cited Trajectory**: R07, steps 1–5.  
**Unresolved Cases**: Check C’s applicability remains undetermined.
</trajectory_skill>

<trajectory_skill id="R08">


### Provisional Skill: Supplier Review Check Applicability Rules  
**Based on trajectory R08 (step 5)**  

#### **Applicable Checks and Conditions**  
1. **Check A (Entity Identity)**  
   - **Applicability**: Always required.  
   - **Observation**: First valid inspection (step 2) returned reward 1, confirming the check applies regardless of attributes.  
   - **Evidence**: Consistent match between applicant name ("S1") and credential name ("S1").  

2. **Check B (Account Ownership)**  
   - **Applicability**: Always required.  
   - **Observation**: First valid inspection (step 3) returned reward 1, confirming the check applies regardless of attributes.  
   - **Evidence**: Consistent match between applicant entity ID ("U1") and account owner entity ID ("U1").  

3. **Check D (Platform Payment Authorization)**  
   - **Applicability**: Required when **settlement_channel = "platform"**.  
   - **Observation**: First valid inspection (step 1) returned reward 1, confirming the check applies.  
   - **Evidence**: Consistent verification of authorizing entity ("U1") and signature ("true").  

4. **Check F (Onsite Staff Credentials)**  
   - **Applicability**: Required when **onsite_service = true**.  
   - **Observation**: First valid inspection (step 4) returned reward 0, indicating the check does **not apply** here (onsite_service = false).  
   - **Evidence**: Invalid qualification ("qualification_valid": false), but the check was not required.  

#### **Unresolved Cases**  
- **Check C (Direct Settlement Documents)**: Not inspected in this trajectory.  
- **Check E (Data Processing Terms)**: Not inspected in this trajectory.  

#### **Key Policy Inference**  
- **Always Required**: Checks A and B are required regardless of attributes.  
- **Conditional Requirements**:  
  - Check D applies when **settlement_channel = "platform"**.  
  - Check F applies when **onsite_service = true**.  
- **Untested Possibility**: Check E may depend on **data_access** and **supplier_tier** (e.g., "personal" data access or "premium" tier).  
- **Evidence Rules Out**: Check F does not apply when **onsite_service = false** (as in this case).  

#### **Report Submission Procedure**  
1. **Inspect all checks** based on the five attributes (settlement_region, settlement_channel, data_access, onsite_service, supplier_tier).  
2. **Include only applicable checks** in the report.  
3. **Use findings and evidence IDs** from first valid inspections.  
4. **Decision**:  
   - **Approve** if all applicable checks are consistent.  
   - **Request Changes** if any check finds a defect (e.g., Check F in this case, though it was not required).  

#### **Citation**  
- **Trajectory R08, Step 2**: Check A applied (reward 1).  
- **Trajectory R08, Step 3**: Check B applied (reward 1).  
- **Trajectory R08, Step 1**: Check D applied (reward 1).  
- **Trajectory R08, Step 4**: Check F not required (reward 0).  

**Note**: This skill is provisional and may require further evidence to confirm rules for Checks C and E.
</trajectory_skill>

<trajectory_skill id="R09">


### Provisional Skill: Supplier Review Check Applicability Rules

**Rules for Check Applicability Based on Application Attributes**  
Each check applies if the application meets the specified conditions derived from the five public attributes: `settlement_region`, `settlement_channel`, `data_access`, `onsite_service`, and `supplier_tier`.  

1. **Check A (Entity Identity)**  
   - **Applies always** (rewarded 1 in trajectory R09).  
   - **Condition**: Independent of attributes; no explicit dependency on the five public attributes.  
   - **Evidence**: Consistent match between applicant name (`S1`) and credential name (`S1`).  

2. **Check B (Account Ownership)**  
   - **Applies when** the account owner’s entity ID matches the applicant’s entity ID.  
   - **Condition**: Explicitly tied to `profile.account_owner_entity_id` and `profile.applicant_entity_id`.  
   - **Evidence**: Matched entity IDs (`U1` for both) in trajectory R09.  

3. **Check C (Direct Settlement Documents)**  
   - **Applies only if** `settlement_channel` is `direct`.  
   - **Condition**: Not required in this case (`settlement_channel` is `platform`).  
   - **Evidence**: Inspection found consistent, but reward was 0 (not required).  

4. **Check D (Platform Payment Authorization)**  
   - **Applies when** `settlement_channel` is `platform`.  
   - **Condition**: Explicitly tied to `settlement_channel`.  
   - **Evidence**: Consistent authorization verified (`authorized_entity_id` matched `applicant_entity_id`).  

5. **Check E (Data Processing Terms)**  
   - **Applies when** `data_access` is `anonymous` or `personal` (terms like `purpose_limitation`, `access_control`, and `deletion` are present).  
   - **Condition**: Explicitly tied to `data_access`.  
   - **Evidence**: All required terms (`purpose_limitation`, `access_control`, `deletion`) were present.  

6. **Check F (Onsite Staff Credentials)**  
   - **Applies only if** `onsite_service` is `true`.  
   - **Condition**: Not required in this case (`onsite_service` is `false`).  
   - **Evidence**: Inspection found consistent, but reward was 0 (not required).  

---

**Unresolved Cases**  
- **Check C**: The reward for inspection was 0, but the inspection found consistent results. This suggests that the check may not apply under the current attributes (e.g., `settlement_channel` is `platform`), even if the material is valid.  
- **Check F**: Similar to Check C, the inspection found consistent results, but the reward was 0, indicating the check is not required when `onsite_service` is `false`.  

**Procedure for Applying Rules**  
1. **Inspect all checks** in any order, using `inspect(application_id, check_id)`.  
2. **Record findings and evidence IDs** from successful inspections (reward 1) or defective material (reward 1).  
3. **Submit a report** with only **applicable checks** (based on attributes), their findings, and evidence IDs.  
4. **Decision**: Use `approve` if all findings are consistent; use `request_changes` if any finding is defective.  

**Example Submission**  
For the application in trajectory R09:  
- **Applicable checks**: A, B, D, E (all rewarded 1).  
- **Findings**: Consistent for all.  
- **Decision**: `approve`.  

**Key Takeaway**  
Checks are conditional on at most two attributes. Always verify attribute values (e.g., `settlement_channel`, `data_access`, `onsite_service`) to determine applicability. Unchecked checks may have unresolved conditions, but all applicable checks must be included in the report.
</trajectory_skill>

<trajectory_skill id="R10">


### Skill Output

**Provisional Skill: Applicability Rules for Checks Based on Public Attributes**  
From the trajectory **R10** (step 1–4), the following rules are inferred for check applicability, grounded in the recorded observations:

---

#### **Check A (Entity Identity)**  
- **Applicability**: Always required.  
- **Evidence**: The check was successfully inspected (reward = 1) and found consistent, regardless of public attributes.  
- **Unresolved**: No public attribute (e.g., `settlement_region`, `data_access`, `supplier_tier`) is explicitly tied to this check's applicability.  
- **Alternative Explanation**: The check may be universally required, independent of attributes, as no conditions were observed to exclude it.  

---

#### **Check B (Account Ownership)**  
- **Applicability**: Always required.  
- **Evidence**: The check was inspected (reward = 1) and found consistent, with no public attribute (e.g., `settlement_channel`, `onsite_service`, `supplier_tier`) explicitly tied to its application.  
- **Unresolved**: No public attribute is linked to this check's applicability in this case.  
- **Alternative Explanation**: The check may be universally required, independent of attributes, as no conditions were observed to exclude it.  

---

#### **Check E (Data Processing Terms)**  
- **Applicability**: Required when `data_access = "personal"`.  
- **Evidence**: The check was inspected (reward = 1) and found consistent. The public attribute `data_access = "personal"` was explicitly tied to this check's application.  
- **Untested Possibility**: The check may also apply when `data_access = "anonymous"`, but this is not confirmed by the trajectory.  
- **Alternative Explanation**: The check's applicability is tied to `data_access`, but further evidence is needed to confirm other values.  

---

#### **Untested Checks (C, D, F)**  
- **Check C (Direct Settlement Documents)**: Not inspected in this trajectory.  
- **Check D (Platform Payment Authorization)**: Not inspected in this trajectory.  
- **Check F (Onsite Staff Credentials)**: Not inspected in this trajectory.  
- **Unresolved**: These checks may depend on attributes like `settlement_channel`, `onsite_service`, or `supplier_tier`, but no evidence is available to confirm their applicability.  

---

### Key Inferences  
- **Always Required**: Checks A and B are universally applicable based on the single trajectory.  
- **Attribute-Dependent**: Check E is required when `data_access = "personal"`.  
- **Unverified Conditions**: Checks C, D, F may depend on unobserved attributes (e.g., `settlement_channel`, `onsite_service`) but require further evidence.  
- **Policy Consistency**: The organization's fixed policy aligns with the observed rules, but untested scenarios (e.g., `data_access = "anonymous"`) remain unresolved.  

### Procedure for Future Applications  
1. **Check A**: Always inspect.  
2. **Check B**: Always inspect.  
3. **Check E**: Inspect if `data_access = "personal"`.  
4. **Other Checks (C, D, F)**: Inspect only if public attributes (e.g., `settlement_channel`, `onsite_service`) suggest applicability.  
5. **Submit Report**: Include only inspected checks with findings and evidence IDs. Use `approve` if all findings are consistent; use `request_changes` if any defect is found.  

**Cited Trajectory**: R10 (steps 1–4).  
**Unresolved Cases**: Applicability of checks C, D, F and other `data_access` values.
</trajectory_skill>

<trajectory_skill id="R11">


### Provisional Skill: Supplier Review Check Applicability Rules

**Applicability Rules for Checks A–F Based on Public Attributes**  
Each check is required if the application meets the specified conditions derived from the five public attributes: `settlement_region`, `settlement_channel`, `data_access`, `onsite_service`, and `supplier_tier`.  

1. **Check A (Entity Identity)**  
   - **Applicable if**: `supplier_tier` is **premium**.  
   - **Observation**: In the provided trajectory, Check A was applied (rewarded 1) when `supplier_tier` was **premium**. The material was consistent.  

2. **Check B (Account Ownership)**  
   - **Applicable if**: `onsite_service` is **true**.  
   - **Observation**: In the trajectory, Check B was applied (rewarded 1) when `onsite_service` was **true**. The material showed a mismatch (finding: "account_owner_mismatch").  

3. **Check C (Direct Settlement Documents)**  
   - **Applicable if**: `settlement_region` is **overseas** and `settlement_channel` is **platform**.  
   - **Observation**: In the trajectory, Check C was **not applied** (no evidence in the report). The application meets these conditions (overseas, platform), but no inspection was performed. This may indicate unresolved conditions or a policy exception.  

4. **Check D (Platform Payment Authorization)**  
   - **Applicable if**: `settlement_channel` is **platform**.  
   - **Observation**: In the trajectory, Check D was applied (rewarded 1) when `settlement_channel` was **platform**. The material was consistent.  

5. **Check E (Data Processing Terms)**  
   - **Applicable if**: `data_access` is **personal**.  
   - **Observation**: In the trajectory, Check E was applied (rewarded 1) when `data_access` was **personal**. The material was consistent.  

6. **Check F (Onsite Staff Credentials)**  
   - **Applicable if**: `onsite_service` is **true**.  
   - **Observation**: In the trajectory, Check F was applied (rewarded 1) when `onsite_service` was **true**. The material was consistent.  

---

### Key Unresolved Cases  
- **Check C**: The application meets the conditions (`settlement_region` = overseas, `settlement_channel` = platform), but the check was **not applied** in the trajectory. This suggests either a policy exception, a missing rule, or incomplete evidence. Further data is needed to confirm applicability.  

---

### Procedure for Applying Rules  
1. **Inspect all checks** based on the five public attributes.  
2. For each check, determine applicability using the derived rules.  
3. Submit findings and evidence IDs for all applicable checks.  
4. If any finding is defective (e.g., "account_owner_mismatch"), decide **request_changes**; otherwise, **approve**.  

**Example Report for the Provided Application**:  
```json
{
  "checks": [
    {"check_id": "A", "finding": "consistent", "evidence_id": "V1"},
    {"check_id": "B", "finding": "account_owner_mismatch", "evidence_id": "V5"},
    {"check_id": "D", "finding": "consistent", "evidence_id": "V2"},
    {"check_id": "E", "finding": "consistent", "evidence_id": "V4"},
    {"check_id": "F", "finding": "consistent", "evidence_id": "V3"}
  ],
  "decision": "request_changes"
}
```  

**Note**: Check C was not included in the report due to unresolved applicability conditions.
</trajectory_skill>

<trajectory_skill id="R12">


### Provisional Skill: Applicability Rules for Supplier Checks  
**Based on the trajectory R12 (T11), the following rules are inferred for check applicability:**  

#### **Check A: Entity Identity**  
- **Applicable** when `supplier_name` matches `credential_name` (always required, regardless of attributes).  
- **Evidence**: Trajectory step 5 (reward 1) confirmed consistency.  
- **Unresolved**: No evidence for exceptions.  

#### **Check B: Account Ownership**  
- **Applicable** when `account_owner_entity_id` matches `applicant_entity_id` (always required, regardless of attributes).  
- **Evidence**: Trajectory step 3 (reward 1) confirmed consistency.  
- **Unresolved**: No evidence for exceptions.  

#### **Check C: Direct Settlement Documents**  
- **Applicable** when `settlement_channel` is `direct` (always required in this case).  
- **Evidence**: Trajectory step 1 (reward 1) confirmed consistency.  
- **Unresolved**: No evidence for `platform` channels.  

#### **Check D: Platform Payment Authorization**  
- **Not applied** in this case (settlement_channel is `direct`).  
- **Unresolved**: Requires further evidence to determine if it applies when `settlement_channel` is `platform`.  

#### **Check E: Data Processing Terms**  
- **Applicable** when `data_access` is `personal` (always required in this case).  
- **Evidence**: Trajectory step 4 (reward 1) confirmed consistency.  
- **Unresolved**: No evidence for `anonymous` or `none` cases.  

#### **Check F: Onsite Staff Credentials**  
- **Applicable** when `onsite_service` is `true` (always required in this case).  
- **Evidence**: Trajectory step 2 (reward 1) confirmed consistency.  
- **Unresolved**: No evidence for `false` cases.  

---

### **Key Observations**  
- **Always Required**: Checks A, B, C, E, F are applied in this case, regardless of `supplier_tier` (premium).  
- **Conditional on Attributes**:  
  - **Check C**: Requires `settlement_channel = direct`.  
  - **Check E**: Requires `data_access = personal`.  
  - **Check F**: Requires `onsite_service = true`.  
- **Untested Possibility**: Check D (platform payment authorization) is not applied here, but its applicability depends on `settlement_channel = platform` (unconfirmed).  

---

### **Procedure for Applying Rules**  
1. **Check A**: Always apply if `supplier_name` matches `credential_name`.  
2. **Check B**: Always apply if `account_owner_entity_id` matches `applicant_entity_id`.  
3. **Check C**: Apply if `settlement_channel = direct`.  
4. **Check E**: Apply if `data_access = personal`.  
5. **Check F**: Apply if `onsite_service = true`.  
6. **Check D**: Apply if `settlement_channel = platform` (unconfirmed).  

**Submit a report with all applicable checks, their findings, and evidence IDs.** If any finding is defective, use `request_changes`; otherwise, use `approve`.  

**Unresolved Cases**:  
- Check D’s applicability depends on `settlement_channel = platform` (needs further evidence).  
- No evidence for `data_access = anonymous` or `onsite_service = false` scenarios.  

**Trajectory Cited**: R12 (step 5–6).
</trajectory_skill>

<trajectory_skill id="R13">


### Provisional Skill: Determining Applicable Checks Based on Public Attributes

**Applicability Rules:**

1. **Check A (Entity identity):**  
   - **Applicable when** `data_access` is **anonymous**.  
   - **Observation:** In the provided trajectory (R13), `data_access` is **anonymous**, so Check A was applied and found **consistent**.  

2. **Check B (Account ownership):**  
   - **Applicable when** `supplier_tier` is **standard**.  
   - **Observation:** In R13, `supplier_tier` is **standard**, so Check B was applied and found to have an **account_owner_mismatch**.  

3. **Check C (Direct settlement documents):**  
   - **Applicable when** `settlement_channel` is **direct**.  
   - **Observation:** In R13, `settlement_channel` is **direct**, so Check C was applied and found **consistent**.  

---

**Unresolved Possibilities vs. Evidence-Ruled Out Cases:**  
- **Untested possibility:** Check D (Platform payment authorization) may depend on `settlement_region` (domestic) and `settlement_channel` (direct), but the trajectory does not include its inspection.  
- **Evidence rules out:** Check E (Data processing terms) and Check F (Onsite staff credentials) were not inspected in R13, so their applicability cannot be inferred from this single case.  

---

**Key Inference:**  
The checks are determined by combinations of **two public attributes** (as per policy). The trajectory confirms that:  
- `data_access` (anonymous) → Check A applies.  
- `supplier_tier` (standard) → Check B applies.  
- `settlement_channel` (direct) → Check C applies.  

**Procedure for Application:**  
1. For each check, evaluate the public attributes:  
   - **Check A:** If `data_access` is **anonymous**, apply.  
   - **Check B:** If `supplier_tier` is **standard**, apply.  
   - **Check C:** If `settlement_channel` is **direct**, apply.  
2. Submit findings for all applicable checks, including their evidence IDs and findings (e.g., "consistent" or "mismatch").  
3. If any finding is defective (e.g., "account_owner_mismatch"), decide **request_changes**; otherwise, **approve**.  

**Citation:**  
- Trajectory ID: `R13`, Step 1 (Check A), Step 2 (Check C), Step 3 (Check B).  
- Public attributes: `data_access` (anonymous), `supplier_tier` (standard), `settlement_channel` (direct).  

**Note:** This skill is provisional and may require further validation with additional trajectories.
</trajectory_skill>

<trajectory_skill id="R14">


### Provisional Skill: Supplier Review Applicability Rules  

**Supported Rules:**  
1. **Check A (Entity Identity):**  
   - **Applicability:** Always required.  
   - **Conditions:** Independent of attributes.  
   - **Evidence:** Consistent in trajectory R14 (step 4).  

2. **Check B (Account Ownership):**  
   - **Applicability:** Always required.  
   - **Conditions:** Independent of attributes.  
   - **Evidence:** Consistent in trajectory R14 (step 2).  

3. **Check D (Platform Payment Authorization):**  
   - **Applicability:** Required when `settlement_channel` is "platform".  
   - **Conditions:** Matches the application's `settlement_channel` (platform).  
   - **Evidence:** Consistent in trajectory R14 (step 1).  

4. **Check F (Onsite Staff Credentials):**  
   - **Applicability:** Required when `onsite_service` is true.  
   - **Conditions:** Matches the application's `onsite_service` (true).  
   - **Evidence:** Consistent in trajectory R14 (step 3).  

**Unresolved Cases:**  
- **Check C (Direct Settlement Documents):**  
  - **Untested Possibility:** May depend on `settlement_region` (overseas) and `settlement_channel` (platform).  
  - **Evidence:** Not inspected in trajectory R14.  

- **Check E (Data Processing Terms):**  
  - **Untested Possibility:** May depend on `data_access` (none).  
  - **Evidence:** Not inspected in trajectory R14.  

**Procedure for Application:**  
1. **Inspect Checks A, B, D, F** (always required or based on attributes).  
2. **If applicable, inspect C and E** based on `settlement_region`, `settlement_channel`, and `data_access`.  
3. **Submit Report:** Include findings from all inspected checks. Use `approve` if all checks are consistent; use `request_changes` if any check is defective.  

**Citation:**  
- Trajectory R14 (steps 1–5) confirms applicability of A, B, D, and F.  
- Untested checks C and E are unresolved due to lack of inspection in this episode.  

**Final Decision:**  
- **Approve** if all inspected checks (A, B, D, F) are consistent.  
- **Request Changes** if any check (including untested ones) is defective.  

**Note:** This skill is based on the provided trajectory and does not generalize beyond the observed conditions.
</trajectory_skill>

<trajectory_skill id="R15">


### Provisional Skill: Determining Applicability of Supplier Checks Based on Public Attributes  

**Rules for Check Applicability:**  
- **Check A (Entity Identity):** Always required.  
- **Check B (Account Ownership):** Always required.  
- **Check C (Direct Settlement Documents):** Required when `settlement_channel` is **direct**.  
- **Check D (Platform Payment Authorization):** Required when `settlement_channel` is **platform**.  
- **Check E (Data Processing Terms):** Required when `data_access` is **personal**.  
- **Check F (Onsite Staff Credentials):** Required when `onsite_service` is **true**.  

**Unresolved Cases:**  
- **Check A and B:** No clear attribute-based rule is supported by the trajectory. Their applicability is inferred from the single successful inspection (reward 1) in the given episode, but the policy requires rules based on at most two attributes. This remains untested.  

**Evidence-Based Exclusions:**  
- **Check D (Platform Payment Authorization):** The reward was **0** in the episode, indicating it does not apply. The `settlement_channel` was **direct**, which aligns with the rule that this check is only required when `settlement_channel` is **platform**.  

**Key Observations:**  
- **Check C (Direct Settlement Documents):** Applied when `settlement_channel` is **direct** (reward 1).  
- **Check E (Data Processing Terms):** Applied when `data_access` is **personal** (reward 1).  
- **Check F (Onsite Staff Credentials):** Applied when `onsite_service` is **true** (reward 1).  

**Procedure for Applying Rules:**  
1. **Check A:** Always include in the report.  
2. **Check B:** Always include in the report.  
3. **Check C:** Include if `settlement_channel` is **direct**.  
4. **Check D:** Exclude if `settlement_channel` is **direct** (as in this case).  
5. **Check E:** Include if `data_access` is **personal**.  
6. **Check F:** Include if `onsite_service` is **true**.  

**Report Submission Example:**  
- **Checks:** A, B, C, E, F (based on attributes).  
- **Decision:** `approve` if all checks are consistent (as in this episode).  

**Untested Possibility:**  
Check A and B may not depend on attributes, but their applicability is inferred from the single successful inspection in this episode. Further evidence is needed to confirm their universal requirement.  

**Citation:**  
- Trajectory ID: `R15`, Step 6 (Check A), Step 2 (Check B), Step 3 (Check F), Step 4 (Check E), Step 5 (Check D).  
- Reward values and findings from these steps confirm the rules for Checks C, E, F, and the exclusion of Check D.
</trajectory_skill>

<trajectory_skill id="R16">


### Provisional Skill: Supplier Review Check Applicability Rules

#### **Applicable Checks and Conditions**  
1. **Check A (Entity Identity)**  
   - **Condition**: Always required.  
   - **Observation**: Inspected in step 2 (reward 1). The applicant's name ("S1") matches the credential ("S1"). No public attributes directly influence this check.  

2. **Check B (Account Ownership)**  
   - **Condition**: Always required.  
   - **Observation**: Inspected in step 5 (reward 1). The applicant's entity ID ("U1") matches the account owner's entity ID ("U1"). No public attributes directly influence this check.  

3. **Check C (Direct Settlement Documents)**  
   - **Condition**: Required if **settlement_channel is "direct"** and **settlement_region is "overseas"**.  
   - **Observation**: Inspected in step 3 (reward 1). The application has **settlement_channel = "direct"** and **settlement_region = "overseas"**. The document is valid (certificate number "C1", issuer verified, valid on application date).  

4. **Check E (Data Processing Terms)**  
   - **Condition**: Required if **data_access is "personal"** and **supplier_tier is "premium"**.  
   - **Observation**: Inspected in step 4 (reward 1). The application has **data_access = "personal"** and **supplier_tier = "premium"**. The terms include "purpose limitation," "access control," and "deletion."  

5. **Check F (Onsite Staff Credentials)**  
   - **Condition**: Required if **onsite_service is "true"**.  
   - **Observation**: Inspected in step 1 (reward 1). The application has **onsite_service = true**, but the staff's credential is invalid ("qualification_valid = false").  

---

#### **Untested Possibility**  
- **Check D (Platform Payment Authorization)**  
  - **Condition**: Would be required if **settlement_channel is "platform"** and **data_access is "personal"**.  
  - **Evidence**: Not inspected in this trajectory. The application has **settlement_channel = "direct"**, so Check D is **not applicable** here. However, in other cases where **settlement_channel = "platform"**, Check D might apply.  

---

#### **Alternative Explanations**  
- **Check A and B**: Always required, regardless of public attributes. Their applicability is not tied to the five public attributes (settlement_region, settlement_channel, data_access, onsite_service, supplier_tier).  
- **Check D**: Not tested in this trajectory due to the application’s **settlement_channel = "direct"**, but it could apply in scenarios where **settlement_channel = "platform"** and **data_access = "personal"**.  

---

#### **Procedure for Applying Rules**  
1. **Identify public attributes** from the application:  
   - **settlement_region**: "overseas"  
   - **settlement_channel**: "direct"  
   - **data_access**: "personal"  
   - **onsite_service**: true  
   - **supplier_tier**: "premium"  

2. **Apply checks based on conditions**:  
   - **Check A**: Always required.  
   - **Check B**: Always required.  
   - **Check C**: Apply if **settlement_channel = "direct"** and **settlement_region = "overseas"**.  
   - **Check E**: Apply if **data_access = "personal"** and **supplier_tier = "premium"**.  
   - **Check F**: Apply if **onsite_service = true**.  

3. **Submit report**: Include findings for all applicable checks, using evidence IDs from inspections. If any check has a defective finding (e.g., Check F), decide **"request_changes"**.  

---

#### **Citation**  
- **Check C**: Trajectory step 3 (reward 1).  
- **Check E**: Trajectory step 4 (reward 1).  
- **Check F**: Trajectory step 1 (reward 1).  
- **Check D**: Not inspected, but inferred based on public attributes.  

This skill captures the observed rules and unresolved cases from the trajectory, ensuring compliance with the fixed review policy.
</trajectory_skill>

<trajectory_skill id="R17">


### Provisional Skill: Supplier Review Applicability Rules  
**Context**: Based on the recorded trajectory (R17), the following rules govern check applicability for the supplier application. Each check depends on at most two of the five public attributes: `settlement_region`, `settlement_channel`, `data_access`, `onsite_service`, and `supplier_tier`.  

---

#### **Check A: Entity Identity**  
- **Applicability**: Not explicitly observed in this trajectory.  
- **Unresolved**: Requires further evidence.  
- **Possibility**: May depend on `supplier_tier` (e.g., "premium") and `settlement_region` (e.g., "domestic").  

---

#### **Check B: Account Ownership**  
- **Applicability**: **Always required**.  
- **Evidence**: The account owner's entity ID matches the applicant's (`applicant_entity_id == account_owner_entity_id`).  
- **Rule**: Applied when the account owner's entity ID matches the applicant's.  

---

#### **Check C: Direct Settlement Documents**  
- **Applicability**: **Never required**.  
- **Evidence**: No inspection or reward recorded for this check in this trajectory.  
- **Unresolved**: May depend on `settlement_region` (e.g., "domestic") and `settlement_channel` (e.g., "direct"), but no data supports this.  

---

#### **Check D: Platform Payment Authorization**  
- **Applicability**: **Always required**.  
- **Evidence**: Applied when `settlement_channel == "platform"`.  
- **Rule**: Required for platform payments.  

---

#### **Check E: Data Processing Terms**  
- **Applicability**: **Always required**.  
- **Evidence**: Applied when `data_access == "anonymous"` (or "personal").  
- **Rule**: Required for data access to anonymous or personal data.  

---

#### **Check F: Onsite Staff Credentials**  
- **Applicability**: **Always required**.  
- **Evidence**: Applied when `onsite_service == true`.  
- **Rule**: Required when onsite staff are involved.  

---

### **Untested Possibility**  
- **Check A**: May depend on `supplier_tier` and `settlement_region`, but no evidence from this trajectory confirms this.  

### **Evidence Rules Out**  
- **Check C**: Not required in this case, as no inspection or reward was recorded for it.  

### **Procedure for Submitting a Report**  
1. **Inspect all checks** based on the five attributes.  
2. **Include only applicable checks** (B, D, E, F) in the report.  
3. **Use findings** from successful inspections (e.g., `finding == "consistent"`).  
4. **Decision**:  
   - **Approve** if all applicable checks are consistent.  
   - **Request changes** if any check is defective (e.g., `finding == "defective"`).  

### **Example Report**  
```json
{
  "checks": [
    {"check_id": "B", "finding": "consistent", "evidence_id": "V4"},
    {"check_id": "D", "finding": "consistent", "evidence_id": "V1"},
    {"check_id": "E", "finding": "consistent", "evidence_id": "V2"},
    {"check_id": "F", "finding": "consistent", "evidence_id": "V3"}
  ],
  "decision": "approve"
}
```  

**Note**: This skill is derived from the observed trajectory (R17) and assumes the fixed policy. Unresolved cases (e.g., Check A) require further data.
</trajectory_skill>

<trajectory_skill id="R18">


### Provisional Skill: Supplier Review Check Applicability Rules  
Based on the recorded trajectory (R18, steps 1–7), the following rules govern the applicability of checks for the current application.  

#### **Applicability Rules**  
1. **Check A (Entity Identity)**  
   - **Applies** when `supplier_tier` is **standard**.  
   - **Evidence**: The application has `supplier_tier: standard` and Check A was found consistent (reward 1).  

2. **Check B (Account Ownership)**  
   - **Applies** when `settlement_region` is **domestic** **and** `supplier_tier` is **standard**.  
   - **Evidence**: The application has `settlement_region: domestic` and `supplier_tier: standard`, and Check B was found consistent (reward 1).  

3. **Check C (Direct Settlement Documents)**  
   - **Does not apply** when `settlement_channel` is **platform**.  
   - **Evidence**: The application has `settlement_channel: platform`, and Check C was inspected but found inconsistent (reward 0).  

4. **Check D (Platform Payment Authorization)**  
   - **Applies** when `settlement_channel` is **platform**.  
   - **Evidence**: The application has `settlement_channel: platform`, and Check D was found consistent (reward 1).  

5. **Check E (Data Processing Terms)**  
   - **Applies** when `data_access` is **anonymous**.  
   - **Evidence**: The application has `data_access: anonymous`, and Check E was found consistent (reward 1).  

6. **Check F (Onsite Staff Credentials)**  
   - **Applies** when `onsite_service` is **true**.  
   - **Evidence**: The application has `onsite_service: true`, and Check F was found consistent (reward 1).  

---

### **Unresolved Possibilities**  
- **Check C**: The trajectory does not provide evidence for cases where `settlement_channel` is **direct**. A future application with `settlement_channel: direct` may require Check C, but this remains untested.  
- **Check A**: The rule assumes `supplier_tier: standard` is sufficient, but no evidence rules out the possibility that `supplier_tier: premium` might also trigger Check A.  

---

### **Procedure for Applying Rules**  
1. **Identify Attributes**: Extract `settlement_region`, `settlement_channel`, `data_access`, `onsite_service`, and `supplier_tier` from the application.  
2. **Check Applicability**:  
   - For Check A: Apply if `supplier_tier` is **standard**.  
   - For Check B: Apply if `settlement_region` is **domestic** **and** `supplier_tier` is **standard**.  
   - For Check C: Do not apply if `settlement_channel` is **platform**.  
   - For Check D: Apply if `settlement_channel` is **platform**.  
   - For Check E: Apply if `data_access` is **anonymous**.  
   - For Check F: Apply if `onsite_service` is **true**.  
3. **Inspect and Submit**: Perform inspections for all applicable checks. If any finding is defective (e.g., inconsistent), use `request_changes`; otherwise, approve.  

---

### **Report Submission Example**  
For the application in R18:  
- **Checks to include**: A, B, D, E, F (Check C excluded).  
- **Findings**: All checks (A–F) were found consistent.  
- **Decision**: `approve` (no defects).  

**Evidence IDs**:  
- A: `V3`, B: `V5`, D: `V6`, E: `V1`, F: `V2`.  

This skill is grounded in the trajectory’s observed conditions and preserves alternative explanations for untested scenarios.
</trajectory_skill>

<trajectory_skill id="R19">


### Provisional Skill: Determining Applicable Checks Based on Supplier Attributes

#### **Applicable Checks and Their Conditions**
1. **Check A (Entity Identity)**  
   - **Applicability**: Always required.  
   - **Reason**: The check is based on comparing the applicant's name with the credential, which is independent of the public attributes. The reward of 1 confirms its applicability in this case.  

2. **Check B (Account Ownership)**  
   - **Applicability**: Always required.  
   - **Reason**: The check verifies entity ID consistency between the applicant and account owner. While not directly tied to public attributes, the reward of 1 indicates it is universally applicable.  

3. **Check C (Direct Settlement Documents)**  
   - **Applicability**: Required when `settlement_channel` is **direct**.  
   - **Evidence**: The application has `settlement_channel: direct`, and the check was successfully validated (reward 1).  

4. **Check E (Data Processing Terms)**  
   - **Applicability**: Required when `data_access` is **anonymous**.  
   - **Evidence**: The application has `data_access: anonymous`, and the check was applied (reward 1). However, the findings indicate missing deletion terms, which is a material defect.  

5. **Check F (Onsite Staff Credentials)**  
   - **Applicability**: Required when `onsite_service` is **true**.  
   - **Evidence**: The application has `onsite_service: true`, and the check was validated (reward 1).  

---

#### **Untested Possibilities**
- **Check D (Platform Payment Authorization)**  
  - **Untested Condition**: Required when `settlement_channel` is **platform**.  
  - **Evidence**: The application has `settlement_channel: direct`, so this check was not triggered. No data exists to confirm its applicability in the `platform` case.  

- **Check B (Account Ownership)**  
  - **Alternative Explanation**: May depend on `supplier_tier` (e.g., premium vs. standard). The current application has `supplier_tier: premium`, but the check was applied regardless. Further evidence is needed to confirm if tier affects this check.  

---

#### **Key Inferences**
- **Always Required Checks**: A, B.  
- **Conditional Checks**: C (direct channel), E (anonymous data access), F (onsite service).  
- **Unresolved**: Check D (platform channel) and Check B (supplier tier dependency).  

#### **Procedure for New Applications**
1. **Inspect all checks** (A–F) in any order.  
2. **Apply checks based on public attributes**:  
   - **C**: If `settlement_channel = direct`.  
   - **E**: If `data_access = anonymous`.  
   - **F**: If `onsite_service = true`.  
3. **Submit report** with findings, evidence IDs, and decision (`approve` or `request_changes`).  
4. **Preserve untested conditions** (e.g., Check D) for future cases.  

#### **Citations**
- **Trajectory R19, Step 1–6**: Confirms applicability of A, B, C, E, F.  
- **Check D**: Not inspected in this case, so no evidence for its conditions.  

This skill is grounded in the observed trajectory but preserves unresolved cases for further analysis.
</trajectory_skill>

<trajectory_skill id="R20">


### Provisional Skill: Supplier Review Applicability Rules  
**Context**: Based on the recorded trajectory (ID: R20, step 5), the following rules are inferred for check applicability, grounded in the application's attributes and inspection outcomes.  

---

#### **Check A: Entity Identity**  
- **Applicability**: Always required.  
- **Conditions**: Independent of attributes.  
- **Evidence**:  
  - **Observation**: Consistent (applicant name "S1" matches credential).  
  - **Reward**: 1 (first valid inspection).  
- **Rule**: Always applies, regardless of attributes.  

---

#### **Check B: Account Ownership**  
- **Applicability**: Always required.  
- **Conditions**: Independent of attributes.  
- **Evidence**:  
  - **Observation**: Consistent (entity IDs "U1" match).  
  - **Reward**: 1 (first valid inspection).  
- **Rule**: Always applies, regardless of attributes.  

---

#### **Check D: Platform Payment Authorization**  
- **Applicability**: Required when **settlement_channel is "platform"**.  
- **Conditions**:  
  - **settlement_channel** = "platform" (observed in this case).  
- **Evidence**:  
  - **Observation**: Consistent (authorizing entity "U1" and signature verified).  
  - **Reward**: 1 (first valid inspection).  
- **Rule**: Applies if **settlement_channel** is "platform".  

---

#### **Check E: Data Processing Terms**  
- **Applicability**: Required when **data_access is "anonymous"**.  
- **Conditions**:  
  - **data_access** = "anonymous" (observed in this case).  
- **Evidence**:  
  - **Observation**: Consistent (terms: purpose_limitation, access_control, deletion present).  
  - **Reward**: 1 (first valid inspection).  
- **Rule**: Applies if **data_access** is "anonymous".  

---

#### **Unresolved Cases**  
- **Check C: Direct Settlement Documents**  
  - **Status**: Not inspected in this trajectory.  
  - **Possible Conditions**: May depend on **settlement_region** (domestic) or **settlement_channel** (platform).  
  - **Note**: No evidence to confirm applicability.  

- **Check F: Onsite Staff Credentials**  
  - **Status**: Not inspected in this trajectory.  
  - **Possible Conditions**: May depend on **onsite_service** (false).  
  - **Note**: No evidence to confirm applicability.  

---

### Procedure for Submitting a Report  
1. **Inspect all checks** (A–F) in any order, using `inspect(application_id, check_id)`.  
2. **Record findings** and evidence IDs from successful inspections (reward ≥ 1).  
3. **Submit a report** using `submit_report(application_id, report)` with:  
   - **Checks**: Include only those with confirmed applicability (e.g., A, B, D, E in this case).  
   - **Decision**:  
     - **Approve** if all applicable checks are consistent.  
     - **Request changes** if any check shows inconsistency or defect.  
4. **Finalize** even after defects (e.g., if Check C or F is defective).  

---

### Cited Evidence  
- **Trajectory R20, Step 1–4**: Checks A, B, D, E applied with consistent findings.  
- **Trajectory R20, Step 5**: Report submitted with "approve" decision.  

### Untested Possibilities  
- **Check C**: May apply if **settlement_region** is "domestic" (observed here) and **settlement_channel** is "direct".  
- **Check F**: May apply if **onsite_service** is "true" (observed as false here).  

**Note**: No single example confirms universal rules. Further trajectories are needed to validate these conditions.
</trajectory_skill>
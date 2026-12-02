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
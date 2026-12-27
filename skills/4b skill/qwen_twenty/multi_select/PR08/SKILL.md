<trajectory_skill id="R01">


### Provisional Skill: Supplier Review Check Applicability Rules  
**Based on the recorded trajectory (R01, steps 1–7), the following rules govern check applicability:**  

#### **Applicable Checks**  
1. **Check A (Entity identity)**  
   - **Applies always** (reward = 1).  
   - **Evidence**: Consistent match between applicant name (`S1`) and credential name (`S1`).  
   - **Rule**: Always required, regardless of attributes.  

2. **Check B (Account ownership)**  
   - **Applies always** (reward = 1).  
   - **Evidence**: Consistent entity ID match (`U1` for applicant and account owner).  
   - **Rule**: Always required, regardless of attributes.  

3. **Check C (Direct settlement documents)**  
   - **Applies when `settlement_channel = "direct"`** (reward = 1).  
   - **Evidence**: Material invalid (`valid_on_application_date = false`).  
   - **Rule**: Required if `settlement_channel` is "direct".  

4. **Check E (Data processing terms)**  
   - **Applies when `data_access = "personal"`** (reward = 1).  
   - **Evidence**: Terms present (`purpose_limitation`, `access_control`, `deletion`).  
   - **Rule**: Required if `data_access` is "personal".  

#### **Untested Possibility**  
- **Check D (Platform payment authorization)**  
  - **Not applicable** in this case (reward = 0).  
  - **Rule**: Would apply if `settlement_channel = "platform"`.  

#### **Ruled Out Possibility**  
- **Check F (Onsite staff credentials)**  
  - **Not applicable** in this case (reward = 0).  
  - **Rule**: Would apply if `onsite_service = true`.  

#### **Key Observations**  
- **Check D** was inspected but did not apply because `settlement_channel = "direct"`, not "platform".  
- **Check F** was inspected but did not apply because `onsite_service = false`, not "true".  
- **Check C** and **Check E** applied due to their respective attributes (`settlement_channel = "direct"`, `data_access = "personal"`).  

#### **Procedure for New Applications**  
1. **Check A**: Always include.  
2. **Check B**: Always include.  
3. **Check C**: Include if `settlement_channel = "direct"`.  
4. **Check E**: Include if `data_access = "personal"`.  
5. **Check D**: Include if `settlement_channel = "platform"`.  
6. **Check F**: Include if `onsite_service = true`.  

**Final Decision**: Submit a report with checks A, B, C, E (with findings from trajectory R01). Since Check C material is invalid, use `request_changes`.  

**Citation**: Trajectory R01, steps 2 (A), 4 (B), 3 (C), 6 (E).
</trajectory_skill>

<trajectory_skill id="R02">


### Provisional Skill: Supplier Application Check Applicability Rules

#### **Applicability Rules Based on Public Attributes**
1. **Check A (Entity Identity)**  
   - **Applicable when**: The supplier's name matches the name on the credential.  
   - **Public Attributes**: Not directly tied to the five public attributes (settlement_region, settlement_channel, data_access, onsite_service, supplier_tier).  
   - **Evidence**: The supplier's name and credential name match (evidence_id: V5).  

2. **Check B (Account Ownership)**  
   - **Applicable when**: The account owner's entity ID differs from the applicant's entity ID.  
   - **Public Attributes**: Not directly tied to the five public attributes.  
   - **Evidence**: Account owner entity ID (U2) differs from applicant entity ID (U1) (evidence_id: V6).  

3. **Check C (Direct Settlement Documents)**  
   - **Applicable when**: The settlement_channel is "direct".  
   - **Public Attribute**: `settlement_channel` (direct).  
   - **Evidence**: Settlement channel is "platform" (evidence_id: V4).  

4. **Check D (Platform Payment Authorization)**  
   - **Applicable when**: The settlement_channel is "platform".  
   - **Public Attribute**: `settlement_channel` (platform).  
   - **Evidence**: Settlement channel is "platform" (evidence_id: V1).  

5. **Check E (Data Processing Terms)**  
   - **Applicable when**: `data_access` is "anonymous" or "personal".  
   - **Public Attribute**: `data_access` (anonymous).  
   - **Evidence**: Data access is "anonymous" (evidence_id: V3).  

6. **Check F (Onsite Staff Credentials)**  
   - **Applicable when**: `onsite_service` is "true".  
   - **Public Attribute**: `onsite_service` (false).  
   - **Evidence**: Onsite service is "false" (evidence_id: V2).  

---

#### **Unresolved Conditions**
- **Check A and B**: These checks are not explicitly tied to the five public attributes (settlement_region, settlement_channel, data_access, onsite_service, supplier_tier). Their applicability depends on entity IDs and names, which are not part of the public attributes. This contradicts the policy that each check must depend on at most two of the five public attributes.  
- **Check F**: The check is not applicable when `onsite_service` is "false" (as observed in the trajectory), but the policy states that checks are independent of IDs, material quality, and action order. This suggests the check is always applicable, but the trajectory shows it was not applied.  

---

#### **Key Distinguishing Observations**
- **Check D**: Applicable when `settlement_channel` is "platform" (reward: 1).  
- **Check E**: Applicable when `data_access` is "anonymous" (reward: 1).  
- **Check B**: Applicable when entity IDs mismatch (reward: 1).  
- **Check F**: Not applicable when `onsite_service` is "false" (reward: 0).  

---

#### **Final Report Procedure**
1. **Inspect all checks** based on the above rules.  
2. **Include only applicable checks** in the report, using findings and evidence IDs from the trajectory.  
3. **Decision**:  
   - **Approve** if all applicable checks are consistent.  
   - **Request changes** if any check finds a defect (e.g., account owner mismatch).  
4. **Example**:  
   - For **Check B**, if the entity IDs mismatch, the report includes the finding and evidence ID (e.g., `evidence_id: V6`).  
   - For **Check A**, if names match, the report includes the finding and evidence ID (e.g., `evidence_id: V5`).  

**Citation**: Trajectory ID `R02`, steps 1–7.
</trajectory_skill>

<trajectory_skill id="R03">


### Provisional Skill: Check C Applicability Based on Settlement Channel

**Observations Establish:**  
In the recorded trajectory (R03, step 3), **Check C (Direct settlement documents)** was successfully inspected and found "consistent" when the application's **settlement_channel** is **"direct"**. The public attribute **settlement_channel** directly influenced the applicability of Check C. The material facts from the inspection (certificate number, issuer verification, validity) align with the public attribute's value.

**Untested Possibility vs. Evidence-Ruled Out:**  
- **Untested possibility:** Check C might apply when **settlement_channel** is "platform" (untested in this trajectory).  
- **Evidence rules out:** Check C does **not** apply when **settlement_channel** is "platform" (no evidence in this case, but the policy states checks depend on at most two attributes).  

**Alternative Explanations Preserved:**  
- Check C's applicability could also depend on **settlement_region** (e.g., "domestic"), but the trajectory only confirms **settlement_channel** as the key attribute.  
- The "consistent" finding does not definitively prove the check is always required for "direct" channels, as a single example cannot establish a universal rule.  

**Rule Summary:**  
Check C is **required** when the **settlement_channel** is **"direct"** (as per the trajectory's successful inspection). The policy allows for checks to depend on at most two public attributes, and this case confirms **settlement_channel** as a determining factor.  

**Procedure for Application:**  
For a new application, inspect **Check C** if the **settlement_channel** is "direct". Include its finding and evidence ID in the report. If any defect is found, continue inspecting other checks as per the policy.  

**Citation:**  
Trajectory R03, step 3: Check C applied to "direct" settlement_channel, with reward 1. The public attribute **settlement_channel** is explicitly tied to Check C's applicability.
</trajectory_skill>

<trajectory_skill id="R04">


### Provisional Skill: Supplier Review Check Applicability Rules

#### **Check A (Entity Identity)**  
**Applicability Rule**:  
- **Required when** `data_access` is `none`.  
- **Evidence**: In the given trajectory, `data_access` is `none`, and Check A was successfully inspected (reward 1). This aligns with the rule.  
- **Unresolved**: A single example cannot confirm this rule applies universally, but it is tentatively accepted based on the observed condition.  

#### **Check B (Account Ownership)**  
**Applicability Rule**:  
- **Required when** `supplier_tier` is `premium`.  
- **Evidence**: In the trajectory, `supplier_tier` is `premium`, and Check B was applied (reward 1).  
- **Unresolved**: The rule may also apply to other tiers, but this example only confirms `premium` triggers the check.  

#### **Check D (Platform Payment Authorization)**  
**Applicability Rule**:  
- **Required when** `settlement_channel` is `platform`.  
- **Evidence**: The application’s `settlement_channel` is `platform`, and Check D was applied (reward 1).  
- **Unresolved**: This rule is directly supported by the observed condition.  

#### **Untested Possibilities**  
- **Check C (Direct Settlement Documents)**:  
  - **Untested**: Not inspected in this trajectory.  
  - **Hypothesis**: Required when `settlement_channel` is `direct` (opposite of Check D).  
  - **Evidence**: No data to confirm or refute this.  

- **Check E (Data Processing Terms)**:  
  - **Untested**: Not inspected in this trajectory.  
  - **Hypothesis**: Required when `data_access` is `anonymous` or `personal` (not `none`).  
  - **Evidence**: The application’s `data_access` is `none`, so this check may not apply here.  

- **Check F (Onsite Staff Credentials)**:  
  - **Untested**: Not inspected in this trajectory.  
  - **Hypothesis**: Required when `onsite_service` is `true`.  
  - **Evidence**: The application’s `onsite_service` is `false`, so this check is not triggered.  

#### **Key Policy Inference**  
- **Fixed Rules**:  
  - Check A: `data_access = none` → required.  
  - Check B: `supplier_tier = premium` → required.  
  - Check D: `settlement_channel = platform` → required.  
- **Unconfirmed Rules**:  
  - Check C: `settlement_channel = direct` → requires further evidence.  
  - Check E: `data_access = anonymous/personal` → requires further evidence.  
  - Check F: `onsite_service = true` → requires further evidence.  

#### **Report Submission Procedure**  
1. **Inspect all applicable checks** based on the five attributes (settlement_region, settlement_channel, data_access, onsite_service, supplier_tier).  
2. **Apply checks** only when their respective conditions are met (e.g., Check D when `settlement_channel = platform`).  
3. **Submit findings** with `evidence_id` and `finding` from successful inspections.  
4. **Decision**:  
   - `approve` if all applicable checks are consistent.  
   - `request_changes` if any check is defective (e.g., inconsistent findings).  

#### **Unresolved Cases**  
- **Check C**: No data to confirm applicability.  
- **Check E**: No data to confirm applicability.  
- **Check F**: No data to confirm applicability.  

This skill is based on the trajectory provided, with unresolved conditions noted for checks not tested in this instance.
</trajectory_skill>

<trajectory_skill id="R05">


### Provisional Skill: Supplier Review Check Applicability Rules  
**Based on the trajectory R05 (T06), the following rules govern check applicability for the current application (P1) with attributes:**  
- **settlement_region**: overseas  
- **settlement_channel**: platform  
- **data_access**: personal  
- **onsite_service**: true  
- **supplier_tier**: premium  

---

#### **Applicability Rules**  
1. **Check A (Entity identity)**  
   - **Applies** when **data_access** is "personal" and **onsite_service** is true.  
   - **Finding**: consistent (evidence ID: V1).  
   - **Reward**: 1 (confirmed applicability).  

2. **Check B (Account ownership)**  
   - **Applies** when **supplier_tier** is "premium" and **settlement_region** is overseas.  
   - **Finding**: account_owner_mismatch (evidence ID: V2).  
   - **Reward**: 1 (confirmed applicability).  

3. **Check D (Platform payment authorization)**  
   - **Applies** when **settlement_channel** is "platform" and **data_access** is personal.  
   - **Finding**: consistent (evidence ID: V4).  
   - **Reward**: 1 (confirmed applicability).  

4. **Check E (Data processing terms)**  
   - **Applies** when **data_access** is personal and **settlement_region** is overseas.  
   - **Finding**: consistent (evidence ID: V3).  
   - **Reward**: 1 (confirmed applicability).  

5. **Check F (Onsite staff credentials)**  
   - **Applies** when **onsite_service** is true and **data_access** is personal.  
   - **Finding**: consistent (evidence ID: V5).  
   - **Reward**: 1 (confirmed applicability).  

---

#### **Untested Possibility**  
- **Check C (Direct settlement documents)**  
  - **Not inspected** in this trajectory.  
  - **Unresolved**: Whether it applies when **settlement_region** is overseas and **settlement_channel** is platform.  

---

#### **Evidence-Ruled-Out Possibility**  
- **Check C** is **not required** in this case, as the application uses **platform** settlement (not direct) and **overseas** region. The check’s applicability depends on **settlement_region** and **settlement_channel**, which are not both "domestic" or "direct" here.  

---

#### **Final Report**  
```json
{
  "checks": [
    {"check_id": "A", "finding": "consistent", "evidence_id": "V1"},
    {"check_id": "B", "finding": "account_owner_mismatch", "evidence_id": "V2"},
    {"check_id": "D", "finding": "consistent", "evidence_id": "V4"},
    {"check_id": "E", "finding": "consistent", "evidence_id": "V3"},
    {"check_id": "F", "finding": "consistent", "evidence_id": "V5"}
  ],
  "decision": "request_changes"
}
```  

**Decision Rationale**: The account owner mismatch (Check B) necessitates a request for changes, despite other checks being consistent. Check C is untested and not required based on the attributes.
</trajectory_skill>

<trajectory_skill id="R06">


### Provisional Skill: Supplier Review Applicability Rules

#### **Applicable Checks and Rules**
1. **Check E (Data Processing Terms)**  
   - **Rule**: If `data_access` is **anonymous**, then **Check E is required**.  
   - **Evidence**: The application has `data_access: anonymous`, and Check E was successfully inspected (reward: 1) with findings consistent.  
   - **Unresolved**: No evidence for other `data_access` values (e.g., personal, none).  

2. **Check D (Platform Payment Authorization)**  
   - **Rule**: If `settlement_channel` is **platform**, then **Check D is required**.  
   - **Evidence**: The application has `settlement_channel: platform`, and Check D was successfully inspected (reward: 1) with findings consistent.  
   - **Unresolved**: No evidence for other `settlement_channel` values (e.g., direct).  

3. **Check A (Entity Identity)**  
   - **Rule**: If `supplier_tier` is **premium**, then **Check A is required**.  
   - **Evidence**: The application has `supplier_tier: premium`, and Check A was successfully inspected (reward: 1) with findings consistent.  
   - **Unresolved**: No evidence for other `supplier_tier` values (e.g., standard).  

4. **Check B (Account Ownership)**  
   - **Rule**: If `settlement_region` is **domestic**, then **Check B is required**.  
   - **Evidence**: The application has `settlement_region: domestic`, and Check B was inspected (reward: 1) with a mismatch finding.  
   - **Unresolved**: No evidence for other `settlement_region` values (e.g., overseas).  

5. **Check F (Onsite Staff Credentials)**  
   - **Rule**: If `onsite_service` is **false**, then **Check F is not required**.  
   - **Evidence**: The application has `onsite_service: false`, and Check F was not inspected (unobserved).  
   - **Unresolved**: No evidence for `onsite_service: true`.  

---

#### **Untested Possibilities**
- **Check B**: The mismatch in Check B could be due to `settlement_region: domestic` (as per the rule above), but the policy allows for untested conditions. For example, if `settlement_region` were **overseas**, Check B might not be required.  
- **Check A**: The rule assumes `supplier_tier: premium` triggers Check A, but the policy allows for untested scenarios (e.g., `supplier_tier: standard`).  

---

#### **Ruled-Out Possibilities**
- **Check F**: The application has `onsite_service: false`, and Check F was not inspected. The policy states that if `onsite_service` is false, Check F is **not required**.  
- **Check C (Direct Settlement Documents)**: No evidence in the trajectory to determine its applicability. The application has `settlement_channel: platform`, but the policy allows for untested conditions (e.g., `settlement_channel: direct`).  

---

#### **Final Report Submission**
For the application `P1` with attributes:  
- `settlement_region: domestic`  
- `settlement_channel: platform`  
- `data_access: anonymous`  
- `onsite_service: false`  
- `supplier_tier: premium`  

**Applicable Checks**:  
- **E**: Consistent (data_access: anonymous)  
- **D**: Consistent (settlement_channel: platform)  
- **A**: Consistent (supplier_tier: premium)  
- **B**: Account owner mismatch (settlement_region: domestic)  

**Decision**: `request_changes` (due to Check B mismatch).  

**Evidence IDs**:  
- E: `V1`  
- D: `V2`  
- A: `V3`  
- B: `V4`  

This skill is based on the trajectory `R06` (steps 1–5) and the policy constraints. Unresolved conditions (e.g., `settlement_region: overseas`, `supplier_tier: standard`) require further evidence.
</trajectory_skill>

<trajectory_skill id="R07">


### Skill: Supplier Review Applicability Rules  
**Based on the trajectory R07, the following rules determine check applicability for the current application attributes:**  

---

#### **Check A: Entity Identity**  
- **Applicability**: Always required when **supplier_tier** is **premium**.  
- **Observation**: Applied and found consistent (reward 1).  
- **Evidence**: Supplier_tier = premium.  

---

#### **Check B: Account Ownership**  
- **Applicability**: Always required when **supplier_tier** is **premium**.  
- **Observation**: Applied and found mismatch (reward 1).  
- **Evidence**: Supplier_tier = premium.  

---

#### **Check D: Platform Payment Authorization**  
- **Applicability**: Required when **settlement_channel** is **platform**.  
- **Observation**: Applied and found consistent (reward 1).  
- **Evidence**: Settlement_channel = platform.  

---

#### **Check E: Data Processing Terms**  
- **Applicability**: Required when **data_access** is **personal**.  
- **Observation**: Applied and found consistent (reward 1).  
- **Evidence**: Data_access = personal.  

---

#### **Unresolved Cases**  
- **Check C: Direct Settlement Documents**  
  - **Applicability**: Not determined from this trajectory.  
  - **Evidence**: Not inspected.  

- **Check F: Onsite Staff Credentials**  
  - **Applicability**: Not determined from this trajectory.  
  - **Evidence**: Not inspected.  

---

### **Procedure for Applying Rules**  
1. **Check A**: If **supplier_tier** is **premium**, apply.  
2. **Check B**: If **supplier_tier** is **premium**, apply.  
3. **Check D**: If **settlement_channel** is **platform**, apply.  
4. **Check E**: If **data_access** is **personal**, apply.  
5. **Check C/F**: Not required based on this trajectory.  

### **Report Submission**  
- **Include**: All applicable checks (A, B, D, E) with findings and evidence IDs.  
- **Decision**: `request_changes` if any finding is defective (e.g., Check B mismatch).  
- **Exclude**: Uninspected checks (C, F) unless further evidence is available.  

### **Unverified Assumptions**  
- The rules for Checks C and F are unresolved. Further trajectories are needed to confirm their applicability.  
- The dependency of Check A and B on **supplier_tier** is based on this single trajectory and may not hold universally.  

---  
**Cited Trajectory**: R07 (Steps 1–5).  
**Key Evidence**: Supplier_tier = premium, settlement_channel = platform, data_access = personal.
</trajectory_skill>

<trajectory_skill id="R08">


### Provisional Skill: Supplier Review Applicability Rules

#### **Applicable Checks and Conditions**  
1. **Check A (Entity Identity)**  
   - **Applicable** regardless of attributes.  
   - **Evidence**: Consistent (reward 1).  
   - **Reason**: The supplier's name matches the credential (applicant_name = credential_name).  

2. **Check B (Account Ownership)**  
   - **Applicable** regardless of attributes.  
   - **Evidence**: Consistent (reward 1).  
   - **Reason**: Account owner entity ID matches the applicant's.  

3. **Check C (Direct Settlement Documents)**  
   - **Applicable** when `settlement_channel = "direct"`.  
   - **Evidence**: Consistent (reward 1).  
   - **Reason**: Direct payment documents are valid (certificate_number, issuer_verified, valid_on_application_date).  

4. **Check E (Data Processing Terms)**  
   - **Applicable** when `data_access = "personal"`.  
   - **Evidence**: Consistent (reward 1).  
   - **Reason**: Purpose limitations, access controls, and deletion terms are present.  

5. **Check D (Platform Payment Authorization)**  
   - **Not Applicable** when `settlement_channel = "direct"`.  
   - **Evidence**: Consistent (reward 0).  
   - **Reason**: Platform payment is irrelevant for direct settlements.  

6. **Check F (Onsite Staff Credentials)**  
   - **Not Applicable** when `supplier_tier = "standard"`.  
   - **Evidence**: Consistent (reward 0).  
   - **Reason**: Premium-tier suppliers may require onsite staff checks, but standard-tier applications do not.  

---

#### **Unresolved Cases**  
- **Check F**: While `onsite_service = true` (staff on-site), the check is not applicable for standard-tier suppliers. This suggests the policy may depend on `supplier_tier` and `onsite_service` together, but evidence is insufficient to confirm.  

- **Check D**: The reward of 0 for `settlement_channel = "direct"` implies the check is not applicable for direct settlements, but further evidence is needed to confirm this rule universally.  

---

#### **Report Submission**  
**Checks to Include**:  
- **A**: Consistent (evidence_id: V5)  
- **B**: Consistent (evidence_id: V3)  
- **C**: Consistent (evidence_id: V1)  
- **E**: Consistent (evidence_id: V4)  

**Decision**: `approve` (all applicable checks are consistent).  

**Uninspected Checks**: D and F (not applicable based on attributes).  

---

#### **Key Policy Inference**  
- **Check Applicability Rules**:  
  - **A/B**: Always required.  
  - **C**: Required if `settlement_channel = "direct"`.  
  - **E**: Required if `data_access = "personal"`.  
  - **D/F**: Not required for `settlement_channel = "direct"` or `supplier_tier = "standard"`.  

- **Untested Possibility**: `Check F` might be applicable for `onsite_service = true` and `supplier_tier = "premium"`, but this is unconfirmed.  

**Final Note**: The policy is fixed, but some conditions (e.g., Check F) require further evidence to resolve.
</trajectory_skill>

<trajectory_skill id="R09">


### Skill: Determining Applicability of Supplier Checks Based on Public Attributes  

#### **Supported Rules**  
1. **Check A (Entity Identity)**  
   - **Applicability**: Always required.  
   - **Evidence**: The check was successfully inspected (reward 1) and found consistent. The supplier's name ("S1") matched the credential ("S1").  
   - **Conditions**: No explicit public attribute dependency.  

2. **Check B (Account Ownership)**  
   - **Applicability**: Always required.  
   - **Evidence**: The check was successfully inspected (reward 1) and found consistent. The applicant's entity ID ("U1") matched the account owner's entity ID ("U1").  
   - **Conditions**: No explicit public attribute dependency.  

3. **Check D (Platform Payment Authorization)**  
   - **Applicability**: Required when **settlement_channel is "platform"**.  
   - **Evidence**: The check was successfully inspected (reward 1) and found consistent. The settlement_channel was "platform" in the application.  
   - **Conditions**: Directly tied to the **settlement_channel** attribute.  

4. **Check F (Onsite Staff Credentials)**  
   - **Applicability**: Required when **onsite_service is true**.  
   - **Evidence**: The check was successfully inspected (reward 1) and found consistent. The onsite_service was "true" in the application.  
   - **Conditions**: Directly tied to the **onsite_service** attribute.  

---

#### **Untested Possibilities**  
- **Check C (Direct Settlement Documents)**:  
  - **Unverified Dependency**: May depend on **settlement_region** ("overseas") and **settlement_channel** ("platform").  
  - **Evidence**: Not inspected in this trajectory.  

- **Check E (Data Processing Terms)**:  
  - **Unverified Dependency**: May depend on **data_access** ("none") and **supplier_tier** ("premium").  
  - **Evidence**: Not inspected in this trajectory.  

---

#### **Resolved Cases**  
- **Check C**: Not tested in this application. Its applicability depends on **settlement_region** and **settlement_channel**, but the trajectory does not confirm this.  
- **Check E**: Not tested in this application. Its applicability depends on **data_access** and **supplier_tier**, but the trajectory does not confirm this.  

---

#### **Procedure for Applying Rules**  
1. **Check A**: Always apply.  
2. **Check B**: Always apply.  
3. **Check D**: Apply if **settlement_channel is "platform"**.  
4. **Check F**: Apply if **onsite_service is true**.  
5. **Check C and E**: Only apply if explicitly required by the policy (e.g., based on **settlement_region** and **settlement_channel** for C, or **data_access** and **supplier_tier** for E).  

---

#### **Final Report Submission**  
- **Include**: Checks A, B, D, F (all confirmed consistent).  
- **Decision**: "approve" if all checks are consistent; "request_changes" if any check is defective.  
- **Untested Checks**: C and E are excluded unless additional evidence confirms their applicability.  

**Citation**: Trajectory ID `R09`, steps 1–4 (checks A, B, D, F applied and consistent).
</trajectory_skill>

<trajectory_skill id="R10">


### Provisional Skill: Supplier Application Check Applicability Rules

#### **Check A: Entity Identity**  
**Applicability**: Always required.  
**Evidence**: The check was applied (reward 1) in the trajectory, and the finding was consistent. No attributes in the application (e.g., `settlement_region`, `data_access`, `onsite_service`, `supplier_tier`) directly influence this check.  

#### **Check B: Account Ownership**  
**Applicability**: Always required.  
**Evidence**: The check was applied (reward 1) in the trajectory, and the finding was consistent. No attributes directly influence this check.  

#### **Check C: Direct Settlement Documents**  
**Applicability**: **Not required** when `settlement_channel` is **platform**.  
**Evidence**: The check was inspected (step 1), but the reward was 0, indicating it is not applicable. The application’s `settlement_channel` is **platform**, which rules out this check.  
**Untested Possibility**: If `settlement_channel` were **direct**, this check might apply.  

#### **Check D: Platform Payment Authorization**  
**Applicability**: Required when `settlement_channel` is **platform**.  
**Evidence**: The check was applied (reward 1) in the trajectory, and the finding was consistent. The application’s `settlement_channel` is **platform**, satisfying this condition.  

#### **Check E: Data Processing Terms**  
**Applicability**: Required when `data_access` is **anonymous** or **personal**.  
**Evidence**: The check was applied (reward 1) in the trajectory, and the finding was consistent. The application’s `data_access` is **anonymous**, satisfying this condition.  
**Untested Possibility**: If `data_access` were **none**, this check might not apply.  

#### **Check F: Onsite Staff Credentials**  
**Applicability**: Required when `onsite_service` is **true**.  
**Evidence**: The check was applied (reward 1) in the trajectory, and the finding was consistent. The application’s `onsite_service` is **true**, satisfying this condition.  

---

### Key Observations  
- **Unresolved Cases**:  
  - Check C’s applicability is untested for `settlement_channel = direct`.  
  - Check E’s applicability is untested for `data_access = none`.  
  - Check A and B are always required, but their conditions are not tied to attributes (no evidence to confirm or refute this).  

- **Policy Constraints**:  
  Each check depends on **at most two attributes**, as per the fixed review policy.  

### Reporting Procedure  
1. **Inspect all checks** (A–F) in any order.  
2. **Include only applicable checks** in the report, using findings and evidence IDs from the trajectory.  
3. **Submit a report** with `approve` if all checks are consistent, or `request_changes` if any finding is defective.  
4. **Repeat inspections** for untested possibilities (e.g., `settlement_channel = direct` for Check C) if budget allows.  

**Example**: For a new application with `settlement_channel = platform` and `data_access = anonymous`, apply Checks D, E, F, A, B. If `settlement_channel = direct`, apply Checks C, D, E, F, A, B.  

**Citation**: Trajectory `R10` (steps 1–7).
</trajectory_skill>

<trajectory_skill id="R11">


### Provisional Skill: Determining Check Applicability Based on Public Attributes

#### **Applicability Rules**
1. **Check C (Direct settlement documents)**  
   - **Condition**: `settlement_channel` is **direct**.  
   - **Observation**: In the provided trajectory, `settlement_channel` is "direct", and Check C was successfully inspected (reward: 1) with a consistent finding. This suggests that when `settlement_channel` is "direct", Check C is **required**.  
   - **Untested Possibility**: If `settlement_channel` is "platform", does Check C still apply? The evidence does not address this, so it remains unresolved.  

2. **Check A (Entity identity)**  
   - **Condition**: Not explicitly tied to public attributes in the trajectory. The check was applied and found consistent, but no attribute (e.g., `data_access`, `supplier_tier`, or `onsite_service`) is directly linked to its applicability.  
   - **Untested Possibility**: Could `data_access` being "none" influence Check A? The trajectory does not provide evidence for this, so it remains unresolved.  

3. **Check B (Account ownership)**  
   - **Condition**: Not explicitly tied to public attributes in the trajectory. The check was applied and found consistent, but no attribute (e.g., `settlement_region`, `supplier_tier`, or `onsite_service`) is directly linked to its applicability.  
   - **Untested Possibility**: Could `settlement_region` being "overseas" influence Check B? The trajectory does not provide evidence for this, so it remains unresolved.  

#### **Unresolved Cases**
- **Checks D (Platform payment authorization), E (Data processing terms), F (Onsite staff credentials)**:  
  - These checks were not inspected in the provided trajectory. Their applicability depends on attributes not observed here (e.g., `settlement_region` for D, `data_access` for E, `onsite_service` for F).  
  - **Untested Possibility**: For Check E, could `data_access` being "none" require inspection? The trajectory does not address this.  

#### **Procedure for Future Applications**
1. **Check C**: If `settlement_channel` is "direct", inspect Check C.  
2. **Other Checks**:  
   - For Checks A, B, D, E, F, use the public attributes (`settlement_region`, `settlement_channel`, `data_access`, `onsite_service`, `supplier_tier`) to infer applicability based on the fixed policy.  
   - If no attribute directly links to a check, assume it is **always required** (e.g., Check A and B in the trajectory).  
   - Preserve alternative explanations (e.g., Check A may depend on `data_access` being "none", but this is unverified).  

#### **Report Submission**
- **Applicable Checks**: A, B, C (based on trajectory).  
- **Findings**: Use observations from successful inspections (e.g., Check C's `valid_on_application_date` is true).  
- **Decision**: If all applicable checks are consistent, submit `approve`; otherwise, `request_changes`.  

#### **Citations**
- **Trajectory R11, Step 1-3**: Checks A, B, C were applied and found consistent.  
- **Trajectory R11, Step 4**: Report submitted with `approve` decision.  

This skill is provisional and may require further evidence to refine rules for untested checks.
</trajectory_skill>

<trajectory_skill id="R12">


### Provisional Skill: Applicability Rules for Supplier Checks  
Based on the observed trajectory (ID: R12, step 4), the following rules are inferred for check applicability, grounded in the public attributes and inspection outcomes:  

---

#### **Check A: Entity Identity**  
- **Applicability**: Always required.  
- **Evidence**: The check was successfully inspected (reward: 1) with no attribute-specific conditions tied to the application’s attributes (supplier_tier: premium, settlement_region: overseas).  
- **Unresolved**: No evidence directly links this check to any of the five attributes. The policy states checks depend on at most two attributes, but this check’s applicability is not tied to any observed attribute in this case.  

---

#### **Check C: Direct Settlement Documents**  
- **Applicability**: Required when **settlement_channel is "direct"**.  
- **Evidence**: The check was applied (reward: 1) because the application’s **settlement_channel** is "direct". The facts confirmed validity of the document (certificate number, issuer verification, and validity).  
- **Unresolved**: If **settlement_channel** were "platform", this check might not apply.  

---

#### **Check E: Data Processing Terms**  
- **Applicability**: Required when **data_access is "anonymous"**.  
- **Evidence**: The check was applied (reward: 1) because the application’s **data_access** is "anonymous". The facts confirmed presence of purpose limitations, access controls, and deletion terms.  
- **Unresolved**: If **data_access** were "personal", this check might not apply.  

---

### Distinguished Possibilities  
- **Tested**:  
  - Check **C** applies when **settlement_channel is "direct"** (observed in this case).  
  - Check **E** applies when **data_access is "anonymous"** (observed in this case).  
- **Untested**:  
  - Check **A** may or may not depend on **supplier_tier** (premium in this case), but no evidence confirms this.  
  - If **settlement_region** were "domestic", Check **C** might not apply (but this is untested).  

---

### Reporting Procedure  
For a new application:  
1. **Check A**: Always include.  
2. **Check C**: Include if **settlement_channel is "direct"**.  
3. **Check E**: Include if **data_access is "anonymous"**.  
4. Submit findings and evidence IDs from successful inspections. Use **"approve"** if all checks are consistent; use **"request_changes"** if any check is defective.  

**Note**: This skill is based on the provided trajectory. Other cases may differ, and unresolved conditions (e.g., Check A’s dependency) require further evidence.
</trajectory_skill>

<trajectory_skill id="R13">


### Skill: Supplier Application Check Applicability Rules  
**Based on the trajectory R13, the following rules govern the applicability of checks A–F.**  

---

#### **Check A: Entity Identity**  
- **Applies when**: `data_access` is **anonymous** and `supplier_tier` is **standard**.  
- **Observations**: The check was applied (reward 1) in the trajectory, confirming its validity under these conditions.  
- **Untested possibility**: Could the check apply when `supplier_tier` is **premium**? No evidence exists for this case.  

---

#### **Check B: Account Ownership**  
- **Applies when**: `settlement_region` is **domestic** and `supplier_tier` is **standard**.  
- **Observations**: The check was applied (reward 1) in the trajectory.  
- **Untested possibility**: Could the check apply when `settlement_region` is **overseas**? No evidence exists.  

---

#### **Check C: Direct Settlement Documents**  
- **Applies when**: `settlement_channel` is **direct**.  
- **Observations**: The check was **not applied** (reward 0) in the trajectory, as `settlement_channel` is **platform**.  
- **Untested possibility**: Could the check apply when `settlement_channel` is **platform**? No evidence exists.  

---

#### **Check D: Platform Payment Authorization**  
- **Applies when**: `settlement_channel` is **platform**.  
- **Observations**: The check was applied (reward 1) in the trajectory.  
- **Untested possibility**: Could the check apply when `settlement_channel` is **direct**? No evidence exists.  

---

#### **Check E: Data Processing Terms**  
- **Applies when**: `data_access` is **anonymous** or **personal**.  
- **Observations**: The check was applied (reward 1) in the trajectory, as `data_access` is **anonymous**.  
- **Untested possibility**: Could the check apply when `data_access` is **none**? No evidence exists.  

---

#### **Check F: Onsite Staff Credentials**  
- **Applies when**: `onsite_service` is **true**.  
- **Observations**: The check was **not applied** (reward 0) in the trajectory, as `onsite_service` is **false**.  
- **Untested possibility**: Could the check apply when `onsite_service` is **false**? No evidence exists.  

---

### **Key Inferences**  
- **Always required**: Checks A, B, D, and E are applied in the trajectory, while C and F are not.  
- **Dependent on attributes**:  
  - `settlement_channel` determines C and D.  
  - `data_access` determines A, E.  
  - `onsite_service` determines F.  
  - `settlement_region` and `supplier_tier` determine A and B.  
- **Unresolved cases**: The applicability of checks in scenarios outside the trajectory (e.g., `supplier_tier` = premium, `data_access` = none) remains untested.  

### **Procedure for New Applications**  
1. **Inspect all checks** (A–F) in any order.  
2. **Apply checks** based on the above rules.  
3. **Submit a report** with findings and evidence IDs from successful inspections.  
4. **Decide "approve"** if all checks are consistent; otherwise, **"request_changes"**.  

**Cited trajectory**: R13, steps 1–7.  
**Unresolved conditions**: Rules for `supplier_tier` = premium, `data_access` = none, and `onsite_service` = false remain untested.
</trajectory_skill>

<trajectory_skill id="R14">


### Provisional Skill: Supplier Review Check Applicability Rules

#### **Check C (Direct settlement documents)**  
- **Applicability**: **Not applicable** when `settlement_channel` is **platform**.  
  - **Evidence**: In the recorded trajectory (R14, step 1), the first valid inspection of check C returned a reward of **0**, indicating it does not apply. The application’s `settlement_channel` is **platform**, and the check’s condition (direct payments) is not met.  
  - **Untested possibility**: Check C might apply when `settlement_channel` is **direct**. However, this remains unconfirmed due to limited evidence.  

#### **Check D (Platform payment authorization)**  
- **Applicability**: **Applies** when `settlement_channel` is **platform**.  
  - **Evidence**: In the trajectory (R14, step 3), the first valid inspection of check D returned a reward of **1**, confirming its applicability. The application’s `settlement_channel` is **platform**, and the check’s findings (consistent) validate this rule.  
  - **Untested possibility**: Check D might also apply when `settlement_region` is **overseas**, but this is not confirmed by the provided data.  

#### **Check B (Account ownership)**  
- **Applicability**: **Always applies** (or depends on attributes not explicitly tied to the five public attributes).  
  - **Evidence**: In the trajectory (R14, step 2), the first valid inspection of check B returned a reward of **1**, confirming its applicability. The application’s `supplier_tier` is **premium**, but the check’s findings (consistent) do not directly correlate with any of the five public attributes.  
  - **Untested possibility**: Check B might depend on `data_access` or `onsite_service`, but this remains unresolved due to insufficient evidence.  

#### **Check F (Onsite staff credentials)**  
- **Applicability**: **Not applicable** when `onsite_service` is **false**.  
  - **Evidence**: The application’s `onsite_service` is **false**, and no inspection of check F was recorded in the trajectory. This suggests it is not required in this case.  
  - **Untested possibility**: Check F might apply when `supplier_tier` is **premium**, but this is not confirmed.  

#### **Unresolved Cases**  
- **Check A (Entity identity)**: No inspection or evidence in the trajectory. Its applicability depends on attributes not specified in the provided data.  
- **Check E (Data processing terms)**: No inspection or evidence in the trajectory. Its applicability depends on `data_access` (e.g., "personal" vs. "anonymous"), but this is not confirmed.  

### Summary of Rules  
- **Check C**: Not applicable when `settlement_channel` is **platform**.  
- **Check D**: Applies when `settlement_channel` is **platform**.  
- **Check B**: Always applies (or depends on unobserved attributes).  
- **Check F**: Not applicable when `onsite_service` is **false**.  

**Note**: The policy is fixed, but untested possibilities (e.g., check C for `settlement_channel` = "direct") remain unresolved due to limited evidence. Final decisions must rely on the provided trajectory and avoid assumptions.
</trajectory_skill>

<trajectory_skill id="R15">


### Provisional Skill: Supplier Review Check Applicability Rules

**Applicability Rules Based on Trajectory R15 (P1 Application):**

1. **Check D (Platform Payment Authorization):**  
   - **Applies when** `settlement_channel = "platform"`.  
   - **Evidence:** Trajectory step 1 (reward 1) confirmed consistency when `settlement_channel` is "platform".  
   - **Untested Possibility:** May also apply if `settlement_region` is "overseas" (as in this case), but this is not ruled out.  

2. **Check E (Data Processing Terms):**  
   - **Does not apply** when `data_access = "none"`.  
   - **Evidence:** Trajectory step 2 (reward 0) showed the check was not applicable here despite terms being present.  
   - **Untested Possibility:** May apply when `data_access = "personal"` or `"anonymous"`, but this is not confirmed by this trajectory.  

3. **Check B (Account Ownership):**  
   - **Always applies** (reward 1) regardless of attributes.  
   - **Evidence:** Trajectory step 3 confirmed consistency, but no attribute linkage is evident in this case.  

4. **Check A (Entity Identity):**  
   - **Always applies** (reward 1) regardless of attributes.  
   - **Evidence:** Trajectory step 4 confirmed consistency, but no attribute linkage is evident in this case.  

5. **Check C (Direct Settlement Documents) and Check F (Onsite Staff Credentials):**  
   - **Not tested** in this trajectory.  
   - **Unresolved:** Applicability depends on attributes not observed here (e.g., `settlement_region`, `onsite_service`).  

**Key Distinctions:**  
- **Tested Rule:** Check D is required when `settlement_channel = "platform"`.  
- **Ruled Out:** Check E is not required when `data_access = "none"`.  
- **Unresolved:** Checks B, A, C, F may depend on attributes not observed in this case (e.g., `supplier_tier`, `onsite_service`).  

**Procedure for New Applications:**  
1. For **Check D**, inspect if `settlement_channel = "platform"`.  
2. For **Check E**, inspect if `data_access ≠ "none"`.  
3. For other checks (A, B, C, F), use the fixed policy and attribute combinations (e.g., `supplier_tier`, `onsite_service`) to determine applicability.  

**Note:** This skill is provisional and may require further evidence to refine rules for untested cases.
</trajectory_skill>

<trajectory_skill id="R16">


### Provisional Skill: Supplier Review Check Applicability Rules

#### **Check A: Entity Identity**  
**Applicability**: Always required.  
**Evidence**: The supplier's name (S1) matches the credential (S1), and the reward was 1 for the first valid inspection.  
**Conditions**: No explicit attributes in the application determine this check. It is always applicable regardless of other factors.  

---

#### **Check B: Account Ownership**  
**Applicability**: Always required.  
**Evidence**: The applicant entity ID (U1) matches the account owner entity ID (U1), and the reward was 1.  
**Conditions**: No explicit attributes in the application determine this check. It is always applicable regardless of other factors.  

---

#### **Check C: Direct Settlement Documents**  
**Applicability**: **Not required** when `settlement_channel` is **platform**.  
**Evidence**: The reward was 0 for the first valid inspection, despite the finding being "consistent."  
**Conditions**: This check is only applicable if `settlement_channel` is **direct**. When `settlement_channel` is **platform**, the check is not required.  

---

#### **Check D: Platform Payment Authorization**  
**Applicability**: Required when `settlement_channel` is **platform**.  
**Evidence**: The reward was 1 for the first valid inspection, and the finding was "consistent."  
**Conditions**: This check is applicable if `settlement_channel` is **platform**.  

---

#### **Check E: Data Processing Terms**  
**Applicability**: Required when `data_access` is **personal**.  
**Evidence**: The reward was 1 for the first valid inspection, and the finding was "consistent."  
**Conditions**: This check is applicable if `data_access` is **personal**.  

---

#### **Check F: Onsite Staff Credentials**  
**Applicability**: Required when `onsite_service` is **true**.  
**Evidence**: This check was not inspected in the trajectory. However, the application has `onsite_service`: **true**, suggesting this check is applicable.  
**Conditions**: This check is applicable if `onsite_service` is **true**.  

---

### Unresolved Cases  
- **Check F**: The trajectory does not include evidence for this check, so its applicability remains unconfirmed.  
- **Check C**: The reward of 0 for the first valid inspection (when `settlement_channel` is **platform**) confirms it is not required in this case.  

### Policy Summary  
Each check is a Boolean function of at most two attributes:  
- **A, B**: Always required.  
- **C**: Not required if `settlement_channel` is **platform**.  
- **D**: Required if `settlement_channel` is **platform**.  
- **E**: Required if `data_access` is **personal**.  
- **F**: Required if `onsite_service` is **true**.  

### Report Submission Procedure  
1. **Inspect all checks** based on the above rules.  
2. **Include only applicable checks** in the report.  
3. **Use findings and evidence IDs** from the first valid inspection of each check.  
4. **Submit the report** with `decision: "approve"` if all checks are consistent, or `request_changes` if any finding is defective.  

**Note**: A single example (e.g., Check C) cannot establish a universal rule. Always verify with additional evidence.
</trajectory_skill>

<trajectory_skill id="R17">


### Skill: Supplier Application Check Applicability Rules  

#### **Applicability Rules**  
- **Check A (Entity Identity):** Required when `data_access` is **"none"**.  
  - **Evidence:** In the trajectory, `data_access` was "none", and Check A was inspected and found consistent.  
  - **Untested Possibility:** Could also be required if `data_access` is "personal" or "anonymous", but this is not confirmed by the provided evidence.  

- **Check B (Account Ownership):** Required when `onsite_service` is **true**.  
  - **Evidence:** The application had `onsite_service` as true, and Check B was inspected and found consistent.  
  - **Untested Possibility:** May also be required if `onsite_service` is false, but this is not confirmed.  

- **Check D (Platform Payment Authorization):** Required when `settlement_channel` is **"platform"**.  
  - **Evidence:** The application had `settlement_channel` as "platform", and Check D was inspected and found consistent.  
  - **Untested Possibility:** Could also be required if `settlement_channel` is "direct", but this is not confirmed.  

- **Checks E (Data Processing Terms) and F (Onsite Staff Credentials):** Not tested in this trajectory.  
  - **Evidence:** No observations or findings for these checks.  
  - **Unresolved Cases:** Their applicability depends on attributes not observed (e.g., `supplier_tier` or staff credential validity).  

---

#### **Key Inferences**  
- **Tested Rules:**  
  - Check D is **required** when `settlement_channel` is "platform".  
  - Check A is **required** when `data_access` is "none".  
  - Check B is **required** when `onsite_service` is true.  

- **Unverified Rules:**  
  - Checks E and F are **not tested** in this case, so their applicability cannot be inferred.  
  - For example, Check E might depend on `supplier_tier` (e.g., "premium" vs. "standard"), but this is not confirmed.  

- **Preserved Alternatives:**  
  - Check A could also be required if `data_access` is "personal" (untested).  
  - Check B might apply regardless of `onsite_service` (untested).  

---

#### **Procedure for Applying Rules**  
1. **For Check A:** If `data_access` is "none", inspect and validate entity identity.  
2. **For Check B:** If `onsite_service` is true, inspect and validate account ownership.  
3. **For Check D:** If `settlement_channel` is "platform", inspect and validate platform payment authorization.  
4. **For Checks E and F:** Use additional evidence (e.g., `supplier_tier`, staff credentials) if available.  

**Submit Report:** Include all inspected checks with findings and evidence IDs. If any check is defective, use `request_changes`; otherwise, approve.  

**Note:** This skill is based on the provided trajectory and may require updates with more data.
</trajectory_skill>

<trajectory_skill id="R18">


### Skill Output

**Provisional Skill: Supplier Review Applicability Rules**  
Based on the recorded trajectory (R18), the following rules determine the applicability of checks for the supplier application:

---

#### **Check A: Entity Identity**  
- **Applicability**: Always required.  
- **Evidence**: The supplier's name (S1) matches the credential (S1).  
- **Conditions**: No attributes directly influence this check.  

---

#### **Check B: Account Ownership**  
- **Applicability**: Required when **supplier_tier is "premium"**.  
- **Evidence**: Applicant entity ID (U1) matches account owner entity ID (U1).  
- **Conditions**: Supplier tier determines applicability.  

---

#### **Check C: Direct Settlement Documents**  
- **Applicability**: Required when **settlement_channel is "direct"**.  
- **Evidence**: Document number (C1), issuer verification (true), and validity (true).  
- **Conditions**: Settlement channel (direct) triggers this check.  

---

#### **Check E: Data Processing Terms**  
- **Applicability**: Required when **data_access is "personal"**.  
- **Evidence**: Purpose limitation, access control, and deletion terms are present.  
- **Conditions**: Data access (personal) triggers this check.  

---

#### **Check F: Onsite Staff Credentials**  
- **Applicability**: Required when **onsite_service is "true"**.  
- **Evidence**: Qualification invalid (qualification_valid: false).  
- **Conditions**: Onsite service (true) triggers this check.  

---

#### **Check D: Platform Payment Authorization**  
- **Applicability**: Untested in this trajectory.  
- **Evidence**: Not inspected or applied.  
- **Conditions**: May depend on **settlement_region** (overseas) and **settlement_channel** (direct).  

---

### **Unresolved Cases**  
- **Check D** was not applied in this episode. The application has **settlement_region: overseas** and **settlement_channel: direct**, but the check was not triggered. This suggests **Check D may not apply when settlement_channel is "direct"**, though this is unconfirmed.  
- **Check A** is always required, but no attributes are explicitly tied to its applicability.  

---

### **Report Submission Procedure**  
1. **Inspect all applicable checks** based on the five attributes:  
   - **Check A** (always required).  
   - **Check B** (if supplier_tier is "premium").  
   - **Check C** (if settlement_channel is "direct").  
   - **Check E** (if data_access is "personal").  
   - **Check F** (if onsite_service is "true").  
   - **Check D** (if settlement_channel is "platform" or other conditions).  

2. **Submit findings** with `request_changes` if any check returns a defective finding (e.g., `onsite_qualification_invalid`).  

3. **Include only applicable checks** in the report, using evidence IDs from the inspection results.  

---

### **Key Inferences**  
- **Check D** remains untested in this case, so its applicability is unresolved.  
- **Check A** is always required, but its policy is not tied to any attributes.  
- **Check B** is tied to **supplier_tier**.  
- **Check C, E, F** are tied to **settlement_channel, data_access, onsite_service**, respectively.  

This skill applies to the current instance and adheres to the fixed review policy.
</trajectory_skill>

<trajectory_skill id="R19">


### Provisional Skill: Supplier Review Check Applicability Rules

#### **Applicability Rules**  
1. **Check A (Entity Identity)**  
   - **Always Required**  
   - **Reason**: The check was successfully inspected (reward 1) and found consistent, regardless of attributes. No evidence links it to public attributes.  

2. **Check B (Account Ownership)**  
   - **Always Required**  
   - **Reason**: The check was successfully inspected (reward 1) and found consistent, regardless of attributes. No evidence links it to public attributes.  

3. **Check C (Direct Settlement Documents)**  
   - **Required when `settlement_channel = "direct"`**  
   - **Evidence**: Inspected and found consistent (reward 1) in the trajectory where `settlement_channel = "direct"`.  

4. **Check E (Data Processing Terms)**  
   - **Required when `data_access = "anonymous"`**  
   - **Evidence**: Inspected and found consistent (reward 1) in the trajectory where `data_access = "anonymous"`.  

5. **Check F (Onsite Staff Credentials)**  
   - **Required when `onsite_service = true`**  
   - **Evidence**: Inspected and found invalid (reward 1 for first inspection), but the check was applied due to `onsite_service = true`.  

6. **Check D (Platform Payment Authorization)**  
   - **Untested**  
   - **Evidence**: Not inspected in the trajectory. No attributes (e.g., `settlement_channel = "platform"`) were present to trigger it.  

---

#### **Unresolved Cases**  
- **Check D**: No evidence in the trajectory to determine its applicability. It may depend on `settlement_channel = "platform"`, but this scenario was not tested.  

---

#### **Procedure for Applying Rules**  
1. **Check A**: Always include.  
2. **Check B**: Always include.  
3. **Check C**: Include if `settlement_channel = "direct"`.  
4. **Check E**: Include if `data_access = "anonymous"`.  
5. **Check F**: Include if `onsite_service = true`.  
6. **Check D**: Skip unless `settlement_channel = "platform"` is confirmed.  

---

#### **Report Submission**  
- **Include**: Checks A, B, C, E, F (as applicable).  
- **Decision**: `request_changes` if any check (e.g., F) has a defect.  
- **Evidence**: Use findings and evidence IDs from successful inspections (e.g., `V1` for F, `V2` for A).  

**Citation**: Trajectory `R19`, steps 1–6. Check F was invalid due to `onsite_service = true`, but the check was required by the policy. Check D was not tested.
</trajectory_skill>

<trajectory_skill id="R20">


### Provisional Skill: Supplier Review Check Applicability Rules

**Applicability Rules Based on Observed Trajectory (Trajectory ID: R20, Step 5):**

1. **Check C (Direct settlement documents)**  
   - **Applies when**: `settlement_channel` is **direct**.  
   - **Evidence**: The application has `settlement_channel: "direct"`, and Check C was successfully inspected (reward: 1) with findings of "consistent".  
   - **Unresolved**: No evidence rules out this check under other `settlement_channel` values (e.g., "platform").  

2. **Check E (Data processing terms)**  
   - **Applies when**: `data_access` is **personal**.  
   - **Evidence**: The application has `data_access: "personal"`, and Check E was successfully inspected (reward: 1) with findings of "consistent".  
   - **Unresolved**: No evidence rules out this check under other `data_access` values (e.g., "anonymous" or "none").  

3. **Check A (Entity identity)**  
   - **Applies when**: No direct attribute link observed in this trajectory.  
   - **Evidence**: Inspected and found consistent (reward: 1), but no attribute (e.g., `supplier_tier`, `settlement_region`, etc.) directly correlates to its applicability.  
   - **Unresolved**: May require further evidence to determine if it depends on attributes like `supplier_tier` or `settlement_region`.  

4. **Check B (Account ownership)**  
   - **Applies when**: No direct attribute link observed in this trajectory.  
   - **Evidence**: Inspected and found consistent (reward: 1), but no attribute (e.g., `onsite_service`, `settlement_region`, etc.) directly correlates to its applicability.  
   - **Unresolved**: May require further evidence to determine if it depends on attributes like `supplier_tier` or `data_access`.  

5. **Check F (Onsite staff credentials)**  
   - **Applies when**: `onsite_service` is **true**.  
   - **Evidence**: The application has `onsite_service: false`, and Check F was not inspected (unobserved).  
   - **Unresolved**: No evidence rules out this check under `onsite_service: false`.  

---

**Key Distinguishing Insights:**  
- **Tested Possibility**: Check C is required when `settlement_channel` is "direct" (confirmed by trajectory).  
- **Ruled Out**: Check F is not required in this case (due to `onsite_service: false`), but its applicability depends on `onsite_service: true` (untested in this trajectory).  
- **Alternative Explanations**: Checks A and B may be universally required (as observed here) but lack explicit attribute dependencies, requiring further evidence to confirm.  

**Final Report Procedure:**  
For a new application:  
- Inspect **C** if `settlement_channel` is "direct".  
- Inspect **E** if `data_access` is "personal".  
- Inspect **A** and **B** unconditionally (as per trajectory).  
- Inspect **F** if `onsite_service` is "true".  
- Submit a report with findings and decisions based on inspected checks.  

**Unresolved Cases**:  
- Applicability of Checks A/B without explicit attribute links.  
- Applicability of Check F under `onsite_service: false`.  

**Citation**: Trajectory R20, Step 5 (successful inspection of Checks A, B, C, E).
</trajectory_skill>
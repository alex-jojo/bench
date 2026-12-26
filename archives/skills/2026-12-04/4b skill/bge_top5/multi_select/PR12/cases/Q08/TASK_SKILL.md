<trajectory_skill id="R11">


### Provisional Skill: Supplier Review Applicability Rules

#### **Applicability Rules for Checks**  
1. **Check E (Data Processing Terms)**  
   - **Applies when**: `data_access` is "personal" (as observed in the application).  
   - **Evidence**: First successful inspection of Check E (step 1) confirmed "purpose_limitation", "access_control", and "deletion" terms were present.  
   - **Rule**: Always required when `data_access` is "personal" (per the application's profile).  

2. **Check A (Entity Identity)**  
   - **Applies when**: The applicant's name matches the credential (as observed in the application).  
   - **Evidence**: First successful inspection of Check A (step 2) confirmed "applicant_name" and "credential_name" were both "S1".  
   - **Rule**: Always required when the supplier's name matches the credential (no attribute-based dependency).  

3. **Check B (Account Ownership)**  
   - **Applies when**: The applicant's entity ID matches the account owner's entity ID (as observed in the application).  
   - **Evidence**: First successful inspection of Check B (step 3) confirmed "applicant_entity_id" and "account_owner_entity_id" were both "U1".  
   - **Rule**: Always required when `supplier_tier` is "premium" (implied by the application's profile).  

4. **Check F (Onsite Staff Credentials)**  
   - **Applies when**: `onsite_service` is true (as observed in the application).  
   - **Evidence**: First successful inspection of Check F (step 4) found "qualification_valid" was false.  
   - **Rule**: Required when `onsite_service` is true.  

---

#### **Untested Possibilities**  
- **Check C (Direct Settlement Documents)**  
  - **Untested**: Not inspected in this trajectory. The application’s `settlement_channel` is "platform", which may suggest Check C is irrelevant (direct payments are not required). However, no evidence confirms this.  
  - **Unresolved**: Could depend on `settlement_region` (e.g., "overseas" might require direct documents).  

- **Check D (Platform Payment Authorization)**  
  - **Untested**: Not inspected in this trajectory. The application’s `settlement_channel` is "platform", which may suggest Check D is relevant. However, no evidence confirms this.  
  - **Unresolved**: Could depend on `settlement_region` (e.g., "overseas" might require platform authorization).  

---

#### **Key Distinguishable Evidence**  
- **Ruled Out**: Check C and D are not required in this case because they were not inspected. The application’s attributes (e.g., `settlement_channel` = "platform") do not directly trigger them.  
- **Untested**: Check C and D may apply under different conditions (e.g., `settlement_region` = "overseas"), but this requires further evidence.  

---

#### **Procedure for Submitting a Report**  
1. **Inspect all checks** based on the five attributes:  
   - **Check E**: Always required if `data_access` = "personal".  
   - **Check A**: Always required if the supplier’s name matches the credential.  
   - **Check B**: Always required if `supplier_tier` = "premium".  
   - **Check F**: Required if `onsite_service` = true.  
   - **Check C/D**: Only inspect if `settlement_region` = "overseas" or other unresolved conditions.  

2. **Submit a report** with findings from all applicable checks. If any finding is defective (e.g., Check F’s invalid qualification), use `request_changes`.  

3. **Preserve alternative explanations**: If a check is untested (e.g., C/D), include it in the report if evidence later confirms its applicability.  

---

#### **Cited Trajectory**  
- **Trajectory ID**: R11  
  - **Step 1**: Check E applied (reward 1).  
  - **Step 2**: Check A applied (reward 1).  
  - **Step 3**: Check B applied (reward 1).  
  - **Step 4**: Check F applied (reward 1).  
  - **Step 5**: Report submitted with `request_changes` due to Check F’s finding.  

This skill is grounded in the observed trajectory and the fixed policy, preserving unresolved cases for future evidence.
</trajectory_skill>

<trajectory_skill id="R13">


### Provisional Skill: Supplier Review Applicability Rules  
**Based on the recorded trajectory (R13), the following rules govern check applicability for the current application attributes.**  

#### **Applicable Checks and Conditions**  
1. **Check A (Entity Identity)**  
   - **Always required** (independent of attributes).  
   - **Evidence**: The applicant's name matches the credential (facts: `applicant_name` = `credential_name`).  
   - **Untested possibility**: Check A may not be required in cases where the supplier tier is premium or data access is personal.  

2. **Check B (Account Ownership)**  
   - **Required when `onsite_service` is true** (attribute: `onsite_service` = `true`).  
   - **Evidence**: Account owner entity ID matches applicant’s ID (facts: `applicant_entity_id` = `account_owner_entity_id`).  
   - **Untested possibility**: Check B may not apply if `onsite_service` is false or supplier tier is premium.  

3. **Check C (Direct Settlement Documents)**  
   - **Required when `settlement_channel` is "direct"** (attribute: `settlement_channel` = `direct`).  
   - **Evidence**: Document is valid (facts: `valid_on_application_date` = `true`).  
   - **Untested possibility**: Check C may not apply if `settlement_channel` is "platform" or settlement region is overseas.  

4. **Check E (Data Processing Terms)**  
   - **Required when `data_access` is "anonymous"** (attribute: `data_access` = `anonymous`).  
   - **Evidence**: Terms include purpose limitation, access control, and deletion (facts: `terms_present` = `["purpose_limitation", "access_control", "deletion"]`).  
   - **Untested possibility**: Check E may not apply if `data_access` is "personal" or "none".  

#### **Untested Possibilities**  
- **Check D (Platform Payment Authorization)**  
  - **Not tested** in this trajectory (settlement_channel = "direct").  
  - **Rule**: Required when `settlement_channel` is "platform".  

- **Check F (Onsite Staff Credentials)**  
  - **Not tested** in this trajectory (onsite_service = `true`).  
  - **Rule**: Required when `onsite_service` is `true`.  

#### **Final Decision**  
- **Report**: All applicable checks (A, B, C, E) were consistent.  
- **Decision**: `approve` (no defects found).  

**Note**: The policy is fixed, but this trajectory does not cover all attribute combinations. For example, check D and F remain untested in this case. The rules derived here apply to the specific attributes in this application.
</trajectory_skill>

<trajectory_skill id="R15">


### Provisional Skill: Supplier Review Applicability Rules  
Based on the recorded trajectory (R15, step 5), the following rules govern the applicability of checks for the supplier application:  

#### **Applicable Checks and Conditions**  
1. **Check A (Entity Identity)**  
   - **Rule**: Always required.  
   - **Evidence**: The check was successfully inspected (reward 1) and found "consistent" in the trajectory. No attributes (settlement_region, settlement_channel, data_access, onsite_service, supplier_tier) influenced its applicability.  

2. **Check B (Account Ownership)**  
   - **Rule**: Always required.  
   - **Evidence**: The check was successfully inspected (reward 1) and found "consistent". No attributes influenced its applicability.  

3. **Check E (Data Processing Terms)**  
   - **Rule**: Required when `data_access` is not "none" (i.e., "anonymous" or "personal").  
   - **Evidence**: The check was applied (reward 1) when `data_access` was "anonymous". The findings confirmed terms were present.  

4. **Check F (Onsite Staff Credentials)**  
   - **Rule**: Required when `onsite_service` is "true".  
   - **Evidence**: The check was applied (reward 1) when `onsite_service` was "true". The findings revealed an invalid credential.  

#### **Unresolved Cases**  
- **Check C (Direct Settlement Documents)**  
  - **Status**: Not tested in this trajectory. No evidence to determine its applicability.  
  - **Possible Conditions**: Could depend on `settlement_region` or `settlement_channel`, but no data is available.  

- **Check D (Platform Payment Authorization)**  
  - **Status**: Not tested in this trajectory. No evidence to determine its applicability.  
  - **Possible Conditions**: Could depend on `settlement_channel` (e.g., "platform"), but no data is available.  

#### **Key Observations**  
- **Defective Material**: Check F was found invalid (onsite qualification invalid), but the first successful inspection of the correct application still earned a reward (1).  
- **Repeated Inspections**: No repeated inspections for checks A, B, E, or F in this episode.  
- **Uninspected Checks**: Checks C and D were not inspected, so their applicability remains unresolved.  

#### **Procedure for Future Applications**  
1. **Check A**: Always include in the report.  
2. **Check B**: Always include in the report.  
3. **Check E**: Include if `data_access` is "anonymous" or "personal".  
4. **Check F**: Include if `onsite_service` is "true".  
5. **Checks C/D**: Only include if their applicability is confirmed by prior evidence or new data.  

#### **Final Report Decision**  
- If any check (A–F) is defective (e.g., F in this case), submit a `request_changes` decision.  
- Include all applicable checks with their findings and evidence IDs.  

**Citations**: Trajectory ID `R15`, steps 1–5.
</trajectory_skill>

<trajectory_skill id="R18">


### Provisional Skill: Supplier Review Check Applicability Rules  
**Based on the trajectory R18, the following rules govern check applicability for the supplier application:**  

#### **Applicable Checks and Conditions**  
1. **Check A (Entity Identity)**  
   - **Applies when**: The supplier's name matches the credential (always required).  
   - **Observation**: Found consistent (reward 1).  
   - **Evidence**: Applicant name "S1" matches credential name "S1".  

2. **Check B (Account Ownership)**  
   - **Applies when**: Account owner entity ID matches the applicant's entity ID (always required).  
   - **Observation**: Found consistent (reward 1).  
   - **Evidence**: Both entity IDs are "U1".  

3. **Check C (Direct Settlement Documents)**  
   - **Applies when**: Settlement channel is "direct" (required for direct payments).  
   - **Observation**: Found consistent (reward 0).  
   - **Evidence**: Certificate valid, issuer verified.  
   - **Note**: Reward 0 may indicate no new applicability evidence, but the check is required due to "direct" channel.  

4. **Check E (Data Processing Terms)**  
   - **Applies when**: Data access is "personal" (required for personal data).  
   - **Observation**: Found consistent (reward 1).  
   - **Evidence**: Terms include "purpose limitation," "access control," and "deletion."  

5. **Check D (Platform Payment Authorization)**  
   - **Applies when**: Settlement channel is "platform" (not required here).  
   - **Observation**: Found consistent (reward 0).  
   - **Note**: Channel is "direct," so this check is not required.  

6. **Check F (Onsite Staff Credentials)**  
   - **Applies when**: Onsite service is "true" (required for on-site staff).  
   - **Observation**: Found consistent (reward 0).  
   - **Note**: Despite "true" onsite_service, reward 0 suggests no applicability evidence, but the check is required.  

#### **Unresolved Cases**  
- **Check F**: The reward of 0 for a successful inspection may indicate conflicting evidence or a policy exception not fully explained by attributes.  
- **Check C**: Reward 0 for a required check (due to "direct" channel) may reflect a tool or system error, but the check is still required.  

#### **Report Submission Procedure**  
1. **Inspect all checks**:  
   - **A, B, C, E** (required based on attributes).  
   - **D, F** (optional, but included if applicable).  
2. **Submit findings**:  
   - Include **A, B, C, E** with "consistent" findings and evidence IDs (V1, V3, V4, V5).  
   - Exclude **D, F** if not required.  
3. **Decision**:  
   - **Approve** if all checks are consistent.  
   - **Request changes** if any check is defective (e.g., inconsistent findings).  

#### **Key Policy Inference**  
- Checks are determined by **at most two attributes** (e.g., Check A depends on supplier name and credential name).  
- **Reward 0 for a first successful inspection** does not confirm inapplicability; it may reflect system errors or incomplete evidence.  

**Citations**: Trajectory R18, steps 1–7. Evidence IDs: V1 (B), V3 (E), V4 (C), V5 (A).  
**Unresolved**: Check F's applicability and reward 0 for Check C.
</trajectory_skill>

<trajectory_skill id="R20">


### Provisional Skill: Supplier Application Check Applicability Rules

**Rules Derived from Trajectory R20 (P1 Application):**  
Each check applies based on the following conditions, derived from the observed attributes and inspection outcomes:

1. **Check A (Entity Identity):**  
   - **Applicable when** `supplier_tier` is `standard`.  
   - **Evidence:** The applicant's name matched the credential (reward 1).  
   - **Unresolved:** No explicit attribute ties to this check in the trajectory, but the tier is `standard` and the check applied.

2. **Check B (Account Ownership):**  
   - **Applicable when** `supplier_tier` is `standard`.  
   - **Evidence:** Account owner entity ID matched the applicant's (reward 1).  
   - **Unresolved:** No direct attribute link, but the tier is `standard` and the check applied.

3. **Check C (Direct Settlement Documents):**  
   - **Applicable when** `settlement_channel` is `direct`.  
   - **Evidence:** Not applicable (reward 0) because `settlement_channel` is `platform`.  
   - **Untested Possibility:** The check might apply for `settlement_channel` = `direct` (unconfirmed in this case).

4. **Check D (Platform Payment Authorization):**  
   - **Applicable when** `settlement_channel` is `platform`.  
   - **Evidence:** Applied successfully (reward 1).  
   - **Unresolved:** No other attributes (e.g., `settlement_region`) influence this check.

5. **Check E (Data Processing Terms):**  
   - **Applicable when** `data_access` is `anonymous`.  
   - **Evidence:** Applied successfully (reward 1).  
   - **Untested Possibility:** The check might apply for `data_access` = `personal` (unconfirmed in this case).

6. **Check F (Onsite Staff Credentials):**  
   - **Applicable when** `onsite_service` is `true`.  
   - **Evidence:** Not applicable (reward 0) because `onsite_service` is `false`.  
   - **Unresolved:** No direct attribute link, but the check failed when `onsite_service` is `false`.

---

### Key Inferences:
- **Untested Possibility:** Checks C and E may apply for `settlement_channel` = `direct` or `data_access` = `personal`, but this is not confirmed in the trajectory.  
- **Evidence Rules Out:**  
  - Check F is **not** applicable when `onsite_service` is `false`.  
  - Check C is **not** applicable when `settlement_channel` is `platform`.  
- **Alternative Explanations:**  
  - Check A and B may depend on `supplier_tier` = `standard`, but this is not explicitly tied to the attributes in the policy description.  
  - The applicability of checks A, B, D, and E is tied to `supplier_tier` or `settlement_channel`, but no direct attribute relationships are defined in the policy.  

### Procedure for Future Applications:
1. **Inspect Checks Based on Attributes:**  
   - For `settlement_channel` = `platform`, inspect **D**.  
   - For `data_access` = `anonymous`, inspect **E**.  
   - For `onsite_service` = `true`, inspect **F**.  
   - For `supplier_tier` = `standard`, inspect **A** and **B**.  
   - For `settlement_channel` = `direct`, inspect **C**.  

2. **Submit Report:**  
   - Include all applicable checks with their findings and evidence IDs.  
   - Use `approve` if all checks are consistent; use `request_changes` if any finding is defective.  
   - Complete all checks even if defects are found.  

**Note:** This skill is provisional and based on the observed trajectory. Further data is needed to confirm rules for untested conditions (e.g., `data_access` = `personal` or `settlement_channel` = `direct`).
</trajectory_skill>
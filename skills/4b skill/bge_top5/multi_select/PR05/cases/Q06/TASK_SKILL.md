<trajectory_skill id="R02">


### Provisional Skill: Supplier Application Check Applicability Rules  
**Based on the trajectory R02 (step 7)**, the following rules govern the applicability of checks for the supplier application:  

---

#### **Applicable Checks**  
1. **Check A (Entity Identity)**  
   - **Condition**: Always required.  
   - **Evidence**: Reward of 1 (first valid inspection), consistent finding ("consistent").  
   - **Attributes**: No explicit dependency on public attributes (e.g., supplier_tier, settlement_region).  

2. **Check B (Account Ownership)**  
   - **Condition**: Always required.  
   - **Evidence**: Reward of 1 (first valid inspection), consistent finding ("consistent").  
   - **Attributes**: No explicit dependency on public attributes.  

3. **Check C (Direct Settlement Documents)**  
   - **Condition**: Required when **settlement_channel is "direct"**.  
   - **Evidence**: Reward of 1 (first valid inspection), consistent finding ("consistent").  
   - **Attributes**: `settlement_channel = "direct"`.  

4. **Check E (Data Processing Terms)**  
   - **Condition**: Required when **data_access is "personal"**.  
   - **Evidence**: Reward of 1 (first valid inspection), consistent finding ("consistent").  
   - **Attributes**: `data_access = "personal"`.  

---

#### **Untested Possibilities**  
- **Check D (Platform Payment Authorization)**  
  - **Evidence**: Reward of 0 (first valid inspection), consistent finding ("consistent").  
  - **Ruled Out**: Not required when **settlement_channel is "direct"** (applicable here).  
  - **Untested Condition**: May apply when **settlement_channel is "platform"**.  

- **Check F (Onsite Staff Credentials)**  
  - **Evidence**: Reward of 0 (first valid inspection), consistent finding ("consistent").  
  - **Ruled Out**: Not required when **onsite_service is "false"** (applicable here).  
  - **Untested Condition**: May apply when **onsite_service is "true"**.  

---

#### **Key Inferences**  
- **Always Required Checks**: A and B are universally applicable, independent of public attributes.  
- **Conditional Checks**: C and E depend on specific attributes (`settlement_channel` and `data_access`, respectively).  
- **Excluded Checks**: D and F are not required in this case but may apply under different conditions (e.g., `settlement_channel = "platform"` or `onsite_service = "true"`).  

---

#### **Procedure for Submitting a Report**  
1. **Inspect all checks** in any order.  
2. **Include only applicable checks** (A, B, C, E in this case).  
3. **Report findings** with evidence IDs from the first valid inspection.  
4. **Decision**: "approve" if all applicable checks are consistent; "request_changes" if any finding is defective.  

**Example Report**:  
```json
{
  "checks": [
    {"check_id": "A", "finding": "consistent", "evidence_id": "V6"},
    {"check_id": "B", "finding": "consistent", "evidence_id": "V5"},
    {"check_id": "C", "finding": "consistent", "evidence_id": "V4"},
    {"check_id": "E", "finding": "consistent", "evidence_id": "V1"}
  ],
  "decision": "approve"
}
```  

**Note**: This skill is derived from the observed trajectory and may require updates if new evidence contradicts the rules.
</trajectory_skill>

<trajectory_skill id="R07">


### Skill Output

**Provisional Skill: Applicability Rules for Supplier Checks**  
Based on the recorded trajectory (ID: R07, step 5), the following rules govern the applicability of checks for the supplier application:

---

#### **Check A (Entity Identity)**  
- **Applicability**: Required when `data_access` is not `none` (i.e., `anonymous` or `personal`).  
- **Observation**: Applied in this case (`data_access` = `anonymous`).  
- **Finding**: Consistent (applicant name matches credential).  
- **Untested Possibility**: Could depend on `supplier_tier` (e.g., `premium`), but this is not confirmed by the trajectory.  

---

#### **Check B (Account Ownership)**  
- **Applicability**: Required when `supplier_tier` is `premium`.  
- **Observation**: Applied in this case (`supplier_tier` = `premium`).  
- **Finding**: Consistent (account owner entity ID matches applicant).  
- **Untested Possibility**: Could depend on `settlement_region` (e.g., `domestic`), but this is not confirmed by the trajectory.  

---

#### **Check C (Direct Settlement Documents)**  
- **Applicability**: Required when `settlement_channel` is `direct`.  
- **Observation**: Applied in this case (`settlement_channel` = `direct`).  
- **Finding**: Consistent (documents valid).  
- **Untested Possibility**: Could depend on `settlement_region` (e.g., `domestic`), but this is not confirmed by the trajectory.  

---

#### **Check F (Onsite Staff Credentials)**  
- **Applicability**: Required when `onsite_service` is `true`.  
- **Observation**: Applied in this case (`onsite_service` = `true`).  
- **Finding**: Defective (qualification invalid).  
- **Untested Possibility**: Could depend on `supplier_tier` (e.g., `premium`), but this is not confirmed by the trajectory.  

---

#### **Unconfirmed Checks (D, E)**  
- **Check D (Platform Payment Authorization)**:  
  - **Evidence**: Not tested in this trajectory.  
  - **Untested Possibility**: May depend on `settlement_channel` = `platform` (opposite of Check C).  

- **Check E (Data Processing Terms)**:  
  - **Evidence**: Not tested in this trajectory.  
  - **Untested Possibility**: May depend on `data_access` = `personal`, but this is not confirmed.  

---

### Key Distinguishing Points  
- **Tested Rule**: Check C is required when `settlement_channel` = `direct`.  
- **Rules Out**: Check D is not required in this case (since `settlement_channel` = `direct`), but this does not confirm its general applicability.  
- **Alternative Explanations**: Checks A, B, and F may depend on additional attributes (e.g., `supplier_tier`), but this is not definitively established by the single trajectory.  

### Procedure for Future Applications  
1. **Check A**: If `data_access` is not `none`, inspect.  
2. **Check B**: If `supplier_tier` is `premium`, inspect.  
3. **Check C**: If `settlement_channel` is `direct`, inspect.  
4. **Check F**: If `onsite_service` is `true`, inspect.  
5. **Check D/E**: Only inspect if the application’s attributes match unconfirmed rules (e.g., `settlement_channel` = `platform` for D).  

**Note**: This skill is provisional and may require further evidence to confirm untested rules.
</trajectory_skill>

<trajectory_skill id="R11">


### Provisional Skill: Supplier Review Applicability Rules

#### **Applicability Rules for Each Check**
1. **Check A (Entity Identity)**  
   - **Always Required**  
   - **Condition**: No attributes directly influence this check. It is a universal requirement regardless of other factors.  
   - **Evidence**: Inspected in trajectory `R11`, step 5, found consistent (`finding`: "consistent"), reward 1.  

2. **Check B (Account Ownership)**  
   - **Always Required**  
   - **Condition**: No attributes directly influence this check. It is a universal requirement regardless of other factors.  
   - **Evidence**: Inspected in trajectory `R11`, step 4, found "account_owner_mismatch", reward 1.  

3. **Check C (Direct Settlement Documents)**  
   - **Not Required** when `settlement_channel = "platform"`  
   - **Condition**: If the payment channel is platform, this check is not applicable.  
   - **Evidence**: Inspected in trajectory `R11`, step 3, found consistent (`finding`: "consistent"), but reward 0 (indicating inapplicability).  

4. **Check D (Platform Payment Authorization)**  
   - **Required** when `settlement_channel = "platform"`  
   - **Condition**: This check applies when payments are processed via a platform.  
   - **Evidence**: Inspected in trajectory `R11`, step 1, found consistent (`finding`: "consistent"), reward 1.  

5. **Check E (Data Processing Terms)**  
   - **Required** when `data_access = "personal"`  
   - **Condition**: This check applies when the supplier has access to personal data.  
   - **Evidence**: Inspected in trajectory `R11`, step 2, found consistent (`finding`: "consistent"), reward 1.  

6. **Check F (Onsite Staff Credentials)**  
   - **Required** when `onsite_service = true`  
   - **Condition**: This check applies when the supplier provides on-site services.  
   - **Evidence**: Inspected in trajectory `R11`, step 6, found consistent (`finding`: "consistent"), reward 1.  

---

#### **Unresolved Cases**
- **Check C**: The trajectory shows a reward of 0 for this check, but the finding was "consistent." This suggests the check is not required when `settlement_channel = "platform"`, but this rule is untested for other values (e.g., `settlement_channel = "direct"`).  
- **Check A/B**: No evidence distinguishes conditions under which these checks are required or not. They are universally required based on the trajectory, but this is not explicitly confirmed by the policy.  

---

#### **Procedure for Submitting a Report**
1. **Inspect All Checks**:  
   - Inspect checks in any order, ensuring each is done once.  
   - Use `inspect(application_id, check_id)` for each applicable check.  

2. **Determine Applicability**:  
   - Apply the rules above to decide which checks are required based on the application’s attributes.  

3. **Submit Findings**:  
   - Use `submit_report(application_id, report)` with:  
     - `checks`: Array of applicable checks (each with `check_id`, `finding`, `evidence_id`).  
     - `decision`: "approve" if all findings are consistent; "request_changes" if any defect is found.  

4. **Final Decision**:  
   - If any check fails (e.g., "account_owner_mismatch"), submit "request_changes."  
   - Include all applicable checks, even if defects are found.  

---

#### **Example Report for Trajectory R11**
```json
{
  "checks": [
    {"check_id": "D", "finding": "consistent", "evidence_id": "V1"},
    {"check_id": "E", "finding": "consistent", "evidence_id": "V2"},
    {"check_id": "B", "finding": "account_owner_mismatch", "evidence_id": "V4"},
    {"check_id": "A", "finding": "consistent", "evidence_id": "V5"},
    {"check_id": "F", "finding": "consistent", "evidence_id": "V6"}
  ],
  "decision": "request_changes"
}
```  
**Note**: Check C is excluded as it is not required when `settlement_channel = "platform"`.  

---

#### **Key Observations**
- **Tested Rule**: Check C is not required for platform settlements.  
- **Untested Rule**: Check C’s applicability for direct settlements remains unverified.  
- **Policy Consistency**: All other checks align with their attributes, but universal checks (A/B) lack explicit attribute-based conditions.  

This skill is grounded in the trajectory’s observations and adheres to the policy’s constraints.
</trajectory_skill>

<trajectory_skill id="R14">


### Skill Output

**Provisional Skill: Determining Applicable Checks Based on Supplier Attributes**

**Applicability Rules:**
- **Check A (Entity Identity):** Required when `data_access` is **personal** and `supplier_tier` is **standard**.  
  - **Evidence:** Trajectory R14, Step 4: `data_access` is "personal", `supplier_tier` is "standard", and the check was applied (reward 1).  
- **Check B (Account Ownership):** Required when `supplier_tier` is **standard**.  
  - **Evidence:** Trajectory R14, Step 5: `supplier_tier` is "standard", and the check was applied (reward 1).  
- **Check C (Direct Settlement Documents):** Required when `settlement_channel` is **direct**.  
  - **Evidence:** Trajectory R14, Step 2: `settlement_channel` is "direct", and the check was applied (reward 1).  
- **Check D (Platform Payment Authorization):** Required when `settlement_channel` is **platform**.  
  - **Evidence:** Trajectory R14, Step 3: `settlement_channel` is "direct", so the check was **not applied** (reward 0).  
- **Check E (Data Processing Terms):** Required when `data_access` is **personal**.  
  - **Evidence:** Trajectory R14, Step 6: `data_access` is "personal", and the check was applied (reward 1).  
- **Check F (Onsite Staff Credentials):** Required when `onsite_service` is **true**.  
  - **Evidence:** Trajectory R14, Step 1: `onsite_service` is "true", and the check was applied (reward 1).  

**Unresolved Cases:**
- **Check D:** The rule for `settlement_channel` being "platform" is untested in this trajectory. While the check was inspected (reward 0), the evidence does not confirm its applicability in other scenarios.  
- **Check A/B:** The applicability of checks A and B may depend on additional attributes not explicitly tested in this trajectory.  

**Procedure for Applying Rules:**
1. **Inspect all checks** in any order.  
2. **Apply checks** based on the five public attributes:  
   - `settlement_channel` (direct/platform) → Checks C/D.  
   - `data_access` (personal/anonymous/none) → Checks A/E.  
   - `onsite_service` (true/false) → Check F.  
   - `supplier_tier` (standard/premium) → Checks A/B.  
3. **Submit a report** with all applicable checks, their findings, and evidence IDs.  
4. **Decision:** Use `approve` if all checks are consistent; use `request_changes` if any finding is defective.  

**Example Report for Trajectory R14:**
```json
{
  "checks": [
    {"check_id": "A", "finding": "consistent", "evidence_id": "V4"},
    {"check_id": "B", "finding": "consistent", "evidence_id": "V5"},
    {"check_id": "C", "finding": "consistent", "evidence_id": "V2"},
    {"check_id": "E", "finding": "consistent", "evidence_id": "V6"},
    {"check_id": "F", "finding": "consistent", "evidence_id": "V1"}
  ],
  "decision": "approve"
}
```  

**Key Notes:**  
- The policy is fixed, but untested scenarios (e.g., `settlement_channel` = "platform") require further evidence.  
- A zero reward for Check D (Step 3) indicates it is **not required** in this case but may apply in others.  
- All checks are independent, and findings are based on material validity, not order of inspection.
</trajectory_skill>

<trajectory_skill id="R15">


### Skill: Supplier Application Review Applicability Rules  
**Supported Rules**:  
1. **Check A (Entity Identity)** is always required.  
   - **Evidence**: Trajectory `R15`, step 3: First valid inspection of Check A on application `P1` (reward 1). The finding ("consistent") was observed regardless of attributes.  
   - **Condition**: Always applicable.  

2. **Check B (Account Ownership)** is always required.  
   - **Evidence**: Trajectory `R15`, step 2: First valid inspection of Check B (reward 1). The finding ("consistent") was observed regardless of attributes.  
   - **Condition**: Always applicable.  

3. **Check C (Direct Settlement Documents)** is required when `settlement_channel = "direct"`.  
   - **Evidence**: Trajectory `R15`, step 1: First valid inspection of Check C (reward 1). The application has `settlement_channel = "direct"`, and the finding ("consistent") was observed.  
   - **Condition**: Applies if `settlement_channel = "direct"`.  

4. **Check F (Onsite Staff Credentials)** is required when `onsite_service = true`.  
   - **Evidence**: Trajectory `R15`, step 4: First valid inspection of Check F (reward 1). The application has `onsite_service = true`, and the finding ("consistent") was observed.  
   - **Condition**: Applies if `onsite_service = true`.  

**Unresolved Cases**:  
- **Check D (Platform Payment Authorization)**: Not tested in this trajectory.  
  - **Untested Possibility**: May be required when `settlement_channel = "platform"`.  
  - **Evidence**: No observations from this application.  

- **Check E (Data Processing Terms)**: Not tested in this trajectory.  
  - **Untested Possibility**: May be required when `data_access = "personal"`.  
  - **Evidence**: No observations from this application.  

**Procedure for Applying Rules**:  
1. For each check, determine applicability based on the five public attributes (settlement_region, settlement_channel, data_access, onsite_service, supplier_tier).  
2. Inspect checks in any order, ensuring all applicable checks are completed even if defects are found.  
3. Submit a report containing only applicable checks, their findings, and evidence IDs.  
4. Use `approve` if all applicable checks are consistent; use `request_changes` if any finding is defective.  

**Example Report for Trajectory R15**:  
```json
{
  "checks": [
    {"check_id": "A", "finding": "consistent", "evidence_id": "V3"},
    {"check_id": "B", "finding": "consistent", "evidence_id": "V2"},
    {"check_id": "C", "finding": "consistent", "evidence_id": "V1"},
    {"check_id": "F", "finding": "consistent", "evidence_id": "V4"}
  ],
  "decision": "approve"
}
```  

**Note**: This skill is based on the observed trajectory and does not generalize to untested cases (e.g., Check D or E). Further data is required to confirm applicability for unresolved checks.
</trajectory_skill>
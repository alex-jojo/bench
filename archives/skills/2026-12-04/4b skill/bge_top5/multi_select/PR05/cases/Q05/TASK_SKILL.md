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

<trajectory_skill id="R10">


### Provisional Skill: Applicability Rules for Supplier Review Checks  
**Based on the recorded trajectory (R10, step 4):**  

#### **Applicable Checks and Conditions**  
1. **Check A (Entity Identity)**  
   - **Applicability**: Always required.  
   - **Observation**: Inspected and found consistent (reward: 1).  
   - **Evidence**: Applicant name ("S1") matches credential name ("S1").  
   - **Attribute Dependency**: Not explicitly tied to any public attributes (settlement_region, settlement_channel, data_access, onsite_service, supplier_tier).  

2. **Check C (Direct Settlement Documents)**  
   - **Applicability**: Required when **settlement_channel is "direct"**.  
   - **Observation**: Inspected and found consistent (reward: 1).  
   - **Evidence**: Certificate number ("C1"), issuer verified, valid on application date.  
   - **Attribute Dependency**: Directly tied to **settlement_channel** ("direct").  

3. **Check F (Onsite Staff Credentials)**  
   - **Applicability**: Required when **onsite_service is "true"**.  
   - **Observation**: Inspected and found consistent (reward: 1).  
   - **Evidence**: Employer entity ID matches applicant entity ID ("U1"), qualification valid.  
   - **Attribute Dependency**: Directly tied to **onsite_service** ("true").  

---

#### **Untested Possibilities**  
- **Check B (Account Ownership)**: Not inspected in this trajectory. No evidence rules out or confirms its applicability.  
- **Check D (Platform Payment Authorization)**: Not inspected. May depend on **settlement_channel** ("platform") or **data_access** ("personal"), but no evidence in this case.  
- **Check E (Data Processing Terms)**: Not inspected. May depend on **data_access** ("personal") or **supplier_tier** ("standard"), but no evidence in this case.  

---

#### **Evidence Rules Out**  
- **Check B**: Not applied in this trajectory, and no evidence in the material handles (e.g., account owner entity ID) to confirm its applicability.  
- **Check D**: Not applied, and **settlement_channel** is "direct" (not "platform"), so no evidence for its applicability.  
- **Check E**: Not applied, and **data_access** is "none" (not "personal"), so no evidence for its applicability.  

---

#### **Unresolved Cases**  
- **Check B**: Could be required if **account ownership** (e.g., entity ID) is tied to **supplier_tier** or **data_access**, but this trajectory lacks such evidence.  
- **Check D**: May be required if **settlement_channel** is "platform" (not "direct"), but this case uses "direct".  
- **Check E**: May be required if **data_access** is "personal" (not "none"), but this case uses "none".  

---

#### **Procedure for Applying Rules**  
1. **Check A**: Always apply.  
2. **Check C**: Apply if **settlement_channel is "direct"**.  
3. **Check F**: Apply if **onsite_service is "true"**.  
4. **Other Checks (B, D, E)**: Apply only if their attributes (e.g., **settlement_channel**, **data_access**, **supplier_tier**) match the conditions in the application.  

**Submit Report**: Include only the checks that passed their first valid inspection (e.g., A, C, F). Use "approve" if all applicable checks are consistent; "request_changes" if any finding is defective.  

**Citations**:  
- **Trajectory R10, step 1**: Check A applied (reward: 1).  
- **Trajectory R10, step 2**: Check C applied (reward: 1).  
- **Trajectory R10, step 3**: Check F applied (reward: 1).  
- **Trajectory R10, step 4**: Report submitted with "approve" decision.  

This skill is provisional and may require further validation with additional trajectories.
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
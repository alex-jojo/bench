<trajectory_skill id="R03">


### Skill: Supplier Review Applicability Rules  
**Based on trajectory R03 (T04), the following rules govern check applicability for the given attributes.**  

#### **Check A (Entity Identity)**  
- **Applies when**: `data_access = "personal"` **and** `onsite_service = true`.  
- **Observation**: In the example, `data_access = "personal"` and `onsite_service = true` triggered Check A, which found a **subject_identity_mismatch**.  
- **Untested possibility**: If `data_access = "anonymous"` or `onsite_service = false`, Check A may not apply.  

#### **Check B (Account Ownership)**  
- **Applies when**: `settlement_region = "overseas"` **and** `settlement_channel = "direct"`.  
- **Observation**: In the example, `settlement_region = "overseas"` and `settlement_channel = "direct"` triggered Check B, which found **consistent** results.  
- **Untested possibility**: If `settlement_region = "domestic"` or `settlement_channel = "platform"`, Check B may not apply.  

#### **Check E (Data Processing Terms)**  
- **Applies when**: `data_access = "personal"` **and** `supplier_tier = "premium"`.  
- **Observation**: In the example, `data_access = "personal"` and `supplier_tier = "premium"` triggered Check E, which found **consistent** results.  
- **Untested possibility**: If `data_access = "anonymous"` or `supplier_tier = "standard"`, Check E may not apply.  

#### **Check F (Onsite Staff Credentials)**  
- **Applies when**: `onsite_service = true` **and** `data_access = "personal"`.  
- **Observation**: In the example, `onsite_service = true` and `data_access = "personal"` triggered Check F, which found **consistent** results.  
- **Untested possibility**: If `onsite_service = false` or `data_access = "anonymous"`, Check F may not apply.  

---

### **Procedure for Applying Rules**  
1. **Inspect all checks** based on the five public attributes:  
   - **Check A**: If `data_access = "personal"` and `onsite_service = true`.  
   - **Check B**: If `settlement_region = "overseas"` and `settlement_channel = "direct"`.  
   - **Check E**: If `data_access = "personal"` and `supplier_tier = "premium"`.  
   - **Check F**: If `onsite_service = true` and `data_access = "personal"`.  

2. **Submit findings**: Include only applicable checks, their `finding`, and `evidence_id` from the inspection.  
3. **Decision**:  
   - **Approve** if all applicable checks are **consistent**.  
   - **Request changes** if any check finds a **defect** (e.g., `subject_identity_mismatch`).  

---

### **Unresolved Cases**  
- **Check C (Direct Settlement Documents)**: No evidence in the trajectory.  
- **Check D (Platform Payment Authorization)**: No evidence in the trajectory.  
- **Check A**: May apply in cases with `data_access = "personal"` and `onsite_service = false` (untested).  
- **Check B**: May apply in cases with `settlement_region = "domestic"` or `settlement_channel = "platform"` (untested).  

### **Final Report Example**  
For the given application:  
- **Checks**: A, B, E, F.  
- **Findings**:  
  - **A**: `subject_identity_mismatch` (evidence: V2).  
  - **B**: `consistent` (evidence: V1).  
  - **E**: `consistent` (evidence: V3).  
  - **F**: `consistent` (evidence: V4).  
- **Decision**: `request_changes` (due to Check A defect).  

**Note**: This skill is derived from the single trajectory provided and may require updates with additional data.
</trajectory_skill>

<trajectory_skill id="R07">


### Provisional Skill: Applicability Rules for Supplier Review Checks  
**Based on the trajectory R07 (T17), the following rules are inferred for check applicability:**  

#### **Check A: Entity Identity**  
- **Applicability**: Always required (observed in this case).  
- **Evidence**: The check was successfully inspected (reward 1) regardless of attributes.  
- **Unresolved**: No attributes directly tied to this check in the trajectory.  

#### **Check C: Direct Settlement Documents**  
- **Applicability**: Required when `settlement_channel` is **direct**.  
- **Evidence**: Applied in this case (`settlement_channel` = "direct"), with consistent findings (reward 1).  
- **Ruled Out**: Not required if `settlement_channel` is "platform".  

#### **Check E: Data Processing Terms**  
- **Applicability**: Required when `data_access` is **personal**.  
- **Evidence**: Applied in this case (`data_access` = "personal"), with consistent findings (reward 1).  
- **Ruled Out**: Not required if `data_access` is "anonymous" or "none".  

#### **Check F: Onsite Staff Credentials**  
- **Applicability**: Required when `onsite_service` is **true**.  
- **Evidence**: Applied in this case (`onsite_service` = true), with consistent findings (reward 1).  
- **Ruled Out**: Not required if `onsite_service` is **false**.  

---

### **Unverified Possibilities**  
- **Check B: Account Ownership**  
  - **Untested**: Not inspected in this trajectory.  
  - **Possible Rule**: May depend on `supplier_tier` (e.g., "premium" requires verification).  

- **Check D: Platform Payment Authorization**  
  - **Untested**: Not inspected in this trajectory.  
  - **Possible Rule**: May depend on `settlement_channel` (e.g., "platform" requires authorization).  

---

### **Report Submission Procedure**  
1. **Inspect all applicable checks** based on the five attributes:  
   - **A**: Always required.  
   - **C**: If `settlement_channel` = "direct".  
   - **E**: If `data_access` = "personal".  
   - **F**: If `onsite_service` = "true".  
2. **Submit findings**:  
   - Include checks with `finding` = "consistent" and `evidence_id` from the trajectory.  
   - Use `decision` = "approve" if all checks are consistent.  
3. **Final Report Example**:  
   ```json
   {
     "checks": [
       {"check_id": "A", "finding": "consistent", "evidence_id": "V3"},
       {"check_id": "C", "finding": "consistent", "evidence_id": "V2"},
       {"check_id": "E", "finding": "consistent", "evidence_id": "V4"},
       {"check_id": "F", "finding": "consistent", "evidence_id": "V1"}
     ],
     "decision": "approve"
   }
   ```  
4. **Note**: If any check fails (e.g., "defective"), use `request_changes` and complete remaining checks.  

### **Key Constraints**  
- **No assumptions** about untested checks (e.g., B/D).  
- **Single example** (R07) cannot confirm universal rules (e.g., Check A is always required).  
- **Policy**: Each check depends on **at most two attributes** (e.g., C = settlement_channel, E = data_access, F = onsite_service).  

This skill is grounded in the observed trajectory and aligns with the fixed review policy. Unresolved cases (e.g., Check B) require further evidence.
</trajectory_skill>

<trajectory_skill id="R09">


### Provisional Skill: Supplier Application Check Applicability Rules

**Rules for Check Applicability:**

1. **Check A (Entity Identity)**  
   - **Applies when:** `supplier_tier` is **premium** and `data_access` is **personal**.  
   - **Observation:** In the trajectory, `supplier_tier` is **premium** and `data_access` is **personal**, so Check A was applied.  
   - **Un-tested possibility:** Could Check A apply when `data_access` is **anonymous**? Evidence is insufficient.  

2. **Check B (Account Ownership)**  
   - **Applies when:** `supplier_tier` is **premium**.  
   - **Observation:** In the trajectory, `supplier_tier` is **premium**, so Check B was applied.  
   - **Un-tested possibility:** Could Check B apply when `supplier_tier` is **standard**? Evidence is insufficient.  

3. **Check C (Direct Settlement Documents)**  
   - **Applies when:** `settlement_channel` is **direct**.  
   - **Observation:** In the trajectory, `settlement_channel` is **direct**, so Check C was applied.  
   - **Un-tested possibility:** Could Check C apply when `settlement_channel` is **platform**? Evidence is insufficient.  

4. **Check D (Platform Payment Authorization)**  
   - **Applies when:** `settlement_channel` is **platform**.  
   - **Observation:** In the trajectory, `settlement_channel` is **direct**, so Check D was **not applied**.  
   - **Evidence rules out:** Check D is irrelevant when `settlement_channel` is **direct**.  

5. **Check E (Data Processing Terms)**  
   - **Applies when:** `data_access` is **personal**.  
   - **Observation:** In the trajectory, `data_access` is **personal**, so Check E was applied.  
   - **Un-tested possibility:** Could Check E apply when `data_access` is **anonymous**? Evidence is insufficient.  

6. **Check F (Onsite Staff Credentials)**  
   - **Applies when:** `onsite_service` is **true**.  
   - **Observation:** In the trajectory, `onsite_service` is **false**, so Check F was **not applied**.  
   - **Evidence rules out:** Check F is irrelevant when `onsite_service` is **false**.  

---

**Key Inferences from Trajectory (R09):**  
- **Check A, B, C, E** applied due to matching attributes.  
- **Check D, F** did not apply due to mismatched attributes.  
- **Unresolved cases:**  
  - Check A’s applicability when `supplier_tier` is **standard** or `data_access` is **anonymous**.  
  - Check B’s applicability when `supplier_tier` is **standard**.  
  - Check C’s applicability when `settlement_channel` is **platform**.  
  - Check E’s applicability when `data_access` is **anonymous**.  
  - Check F’s applicability when `onsite_service` is **true**.  

**Procedure for Applying Rules:**  
1. For each check, evaluate the **two public attributes** (from `settlement_region`, `settlement_channel`, `data_access`, `onsite_service`, `supplier_tier`) that define its applicability.  
2. Submit all applicable checks with findings and evidence IDs.  
3. If any finding is **defective**, use `request_changes`; otherwise, use `approve`.  

**Example Report for New Application:**  
- If `settlement_channel` is **direct**, apply Check C.  
- If `data_access` is **personal**, apply Check E.  
- If `supplier_tier` is **premium**, apply Check A and B.  
- If `onsite_service` is **true**, apply Check F.  

**Note:** This skill is based on the given trajectory (R09) and does not generalize to all possible scenarios. Unresolved cases require further evidence.
</trajectory_skill>

<trajectory_skill id="R12">


### Provisional Skill: Supplier Review Applicability Rules  
**Based on the trajectory R12 (Step 1–4), the following rules are inferred for check applicability:**  

#### **Check A (Entity Identity)**  
- **Applies when**: The supplier's name matches the credential (material fact, not an attribute).  
- **Observation**: Applied in R12 (reward 1).  
- **Untested possibility**: Could depend on `data_access` (personal) or `onsite_service` (true), but evidence does not confirm this.  
- **Alternative explanation**: The check is always applicable if the material is consistent (as seen in R12).  

#### **Check B (Account Ownership)**  
- **Applies when**: The applicant's entity ID matches the account owner's (material fact, not an attribute).  
- **Observation**: Applied in R12 (reward 1).  
- **Untested possibility**: Could depend on `supplier_tier` (standard) or `settlement_region` (overseas), but evidence does not confirm this.  
- **Alternative explanation**: The check is always applicable if the material is consistent (as seen in R12).  

#### **Check E (Data Processing Terms)**  
- **Applies when**: The terms "purpose limitation," "access control," and "deletion" are present (material fact, not an attribute).  
- **Observation**: Applied in R12 (reward 1).  
- **Untested possibility**: Could depend on `data_access` (personal) or `settlement_region` (overseas), but evidence does not confirm this.  
- **Alternative explanation**: The check is always applicable if the material is consistent (as seen in R12).  

#### **Unresolved Cases**  
- **Checks C (Direct Settlement Documents)**, **D (Platform Payment Authorization)**, and **F (Onsite Staff Credentials)**:  
  - **C**: May depend on `settlement_region` (overseas) and `settlement_channel` (platform), but no evidence in R12.  
  - **D**: May depend on `settlement_channel` (platform) and `data_access` (personal), but no evidence in R12.  
  - **F**: May depend on `onsite_service` (true) and `data_access` (personal), but no evidence in R12.  

#### **Procedure for Future Applications**  
1. **Inspect checks A, B, E** if the material is consistent (as in R12).  
2. **Inspect other checks (C, D, F)** if the application attributes match potential conditions (e.g., `settlement_region`, `settlement_channel`, `onsite_service`).  
3. **Submit a report** with findings and evidence IDs only for applicable checks.  
4. **Decision**: Use `approve` if all applicable checks are consistent; use `request_changes` if any finding is defective.  

**Citation**: Trajectory R12, Steps 1–4 (checks A, B, E applied; reward 1 for each).  
**Unresolved**: Conditions for checks C, D, F remain untested.
</trajectory_skill>

<trajectory_skill id="R19">


### Provisional Skill: Supplier Review Applicability Rules  
**Based on Trajectory R19 (Episode T10)**  

#### **Check A: Entity Identity**  
- **Applicability**: Applies when `data_access` is **anonymous**.  
- **Evidence**: In R19, `data_access` is **anonymous**, and the first valid inspection of Check A (step 1) rewarded **1** (indicating applicability).  
- **Finding**: Consistent (applicant name matches credential).  

#### **Check B: Account Ownership**  
- **Applicability**: Applies when `settlement_region` is **overseas** and `settlement_channel` is **platform**.  
- **Evidence**: In R19, `settlement_region` is **overseas** and `settlement_channel` is **platform**, and the first valid inspection of Check B (step 2) rewarded **1** (indicating applicability).  
- **Finding**: Account owner mismatch (applicant entity ID ≠ account owner entity ID).  

#### **Check C: Direct Settlement Documents**  
- **Applicability**: Unresolved.  
- **Evidence**: No inspection or reward recorded for Check C in R19. Trajectory does not provide data to infer conditions.  
- **Untested Possibility**: May depend on `settlement_region` and `settlement_channel` (e.g., if `settlement_region` is **domestic** and `settlement_channel` is **direct**, but this remains unverified).  

#### **Check D: Platform Payment Authorization**  
- **Applicability**: Applies when `settlement_channel` is **platform**.  
- **Evidence**: In R19, `settlement_channel` is **platform**, but Check D was not inspected. However, the policy states that checks are independent, so this rule is inferred from the context.  
- **Untested Possibility**: May require additional attributes (e.g., `settlement_region`), but no evidence in R19 confirms this.  

#### **Check E: Data Processing Terms**  
- **Applicability**: Applies when `data_access` is **anonymous**.  
- **Evidence**: In R19, `data_access` is **anonymous**, but Check E was not inspected. The policy allows for this rule to be inferred from the context.  
- **Untested Possibility**: May require additional attributes (e.g., `supplier_tier`), but no evidence in R19 confirms this.  

#### **Check F: Onsite Staff Credentials**  
- **Applicability**: Does **not** apply when `onsite_service` is **false**.  
- **Evidence**: In R19, `onsite_service` is **false**, and the first valid inspection of Check F (step 3) rewarded **0** (indicating inapplicability).  
- **Finding**: Consistent (staff credentials validated), but the check was deemed irrelevant due to `onsite_service` being false.  

---

### **Key Distinctions**  
- **Tested Possibility**: Check B applies when `settlement_region` is **overseas** and `settlement_channel` is **platform** (confirmed by R19).  
- **Ruled Out**: Check F does not apply when `onsite_service` is **false** (confirmed by R19).  
- **Unresolved**: Checks C, D, and E require further evidence from other trajectories to confirm their applicability rules.  

### **Procedure for New Applications**  
1. **Check A**: If `data_access` is **anonymous**, inspect.  
2. **Check B**: If `settlement_region` is **overseas** and `settlement_channel` is **platform**, inspect.  
3. **Check F**: If `onsite_service` is **false**, skip.  
4. **Other Checks (C, D, E)**: Inspect only if additional attributes (e.g., `supplier_tier`, `settlement_region`) align with unresolved rules.  

### **Final Report Structure**  
Use `inspect` for applicable checks (A, B, F if `onsite_service` is true). Submit findings with `request_changes` if any defect is found (e.g., Check B's mismatch). Include only verified checks and evidence IDs from the trajectory.  

**Citation**: Trajectory R19, steps 1–4.
</trajectory_skill>
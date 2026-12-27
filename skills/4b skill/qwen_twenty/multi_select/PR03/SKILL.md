<trajectory_skill id="R01">


### Skill: Determining Applicability of Supplier Checks Based on Public Attributes

**Supported Rules:**

1. **Check A (Entity Identity):**  
   - **Applicability:** Always required.  
   - **Reason:** The check compares the applicant's name with the credential. In the trajectory, it was successfully applied (reward 1) regardless of public attributes. No attribute dependency observed.  

2. **Check B (Account Ownership):**  
   - **Applicability:** Always required.  
   - **Reason:** The check compares entity IDs. In the trajectory, it was applied (reward 1) regardless of public attributes. No attribute dependency observed.  

3. **Check D (Platform Payment Authorization):**  
   - **Applicability:** Required when `settlement_channel` is **platform**.  
   - **Evidence:** In the trajectory, `settlement_channel` was **direct**, leading to a reward of 0 (check not applicable). If `settlement_channel` is **platform**, this check applies.  

4. **Check E (Data Processing Terms):**  
   - **Applicability:** Required when `data_access` is **personal** or **anonymous**.  
   - **Evidence:** In the trajectory, `data_access` was **none**, leading to no inspection (untested). If `data_access` is **personal** or **anonymous**, this check applies.  

5. **Check F (Onsite Staff Credentials):**  
   - **Applicability:** Required when `onsite_service` is **true**.  
   - **Evidence:** In the trajectory, `onsite_service` was **false**, leading to no inspection (untested). If `onsite_service` is **true**, this check applies.  

---

**Unresolved Cases:**  
- **Check C (Direct Settlement Documents):**  
  - **Status:** Untested in the trajectory.  
  - **Possibility:** May depend on `settlement_region` (domestic) and `settlement_channel` (direct). Requires further evidence.  

- **Check E (Data Processing Terms):**  
  - **Status:** Untested in the trajectory.  
  - **Possibility:** May depend on `data_access` and `supplier_tier`, but no evidence in the trajectory.  

- **Check F (Onsite Staff Credentials):**  
  - **Status:** Untested in the trajectory.  
  - **Possibility:** May depend on `onsite_service` and `data_access`, but no evidence in the trajectory.  

---

**Procedure for Applying Rules:**  
1. **Check A:** Always apply.  
2. **Check B:** Always apply.  
3. **Check D:** Apply if `settlement_channel` is **platform**.  
4. **Check E:** Apply if `data_access` is **personal** or **anonymous**.  
5. **Check F:** Apply if `onsite_service` is **true**.  

**Submit Report:**  
- Include all applicable checks with findings and evidence IDs from the trajectory.  
- If any finding is defective (e.g., inconsistent), use `request_changes`; otherwise, use `approve`.  
- Complete all applicable checks even if defects are found.  

**Example from Trajectory R01:**  
- **Checks A and B:** Applied (reward 1).  
- **Check D:** Not applied (reward 0 due to `settlement_channel` being **direct**).  
- **Decision:** `approve` (no defects found in A and B).  

**Citations:**  
- Trajectory R01, step 1: Check A applied (reward 1).  
- Trajectory R01, step 2: Check B applied (reward 1).  
- Trajectory R01, step 3: Check D not applied (reward 0).  

**Unverified Assumptions:**  
- The policy may vary for checks not tested in this trajectory (C, E, F).  
- A single example (R01) does not confirm universal rules for untested checks.  

**Final Note:**  
Use the above rules to determine applicability. For untested checks, preserve alternative explanations and await further evidence.
</trajectory_skill>

<trajectory_skill id="R02">


### Provisional Skill: Applicability Rules for Supplier Review Checks

#### **Check A: Entity Identity**  
**Applicable if:** `supplier_tier` is **standard**.  
**Evidence:** In the trajectory, check A was applicable (reward 1) when the supplier_tier was **standard**. The finding was consistent, indicating the applicant's name matched the credential.  

#### **Check B: Account Ownership**  
**Applicable if:** `supplier_tier` is **standard**.  
**Evidence:** Check B was applicable (reward 1) when the supplier_tier was **standard**, despite a mismatch in entity IDs. The finding was "account_owner_mismatch," which is a defect but does not invalidate the check's applicability.  

#### **Check C: Direct Settlement Documents**  
**Not applicable if:** `settlement_channel` is **platform**.  
**Evidence:** Check C was not applicable (reward 0) when `settlement_channel` was **platform**. The finding was consistent, but the check was not required.  

#### **Check D: Platform Payment Authorization**  
**Applicable if:** `settlement_channel` is **platform**.  
**Evidence:** Check D was applicable (reward 1) when `settlement_channel` was **platform**. The finding was consistent, confirming authorization.  

#### **Check E: Data Processing Terms**  
**Applicable if:** `data_access` is **anonymous** **and** `supplier_tier` is **standard**.  
**Evidence:** Check E was applicable (reward 1) when `data_access` was **anonymous** and `supplier_tier` was **standard**. The terms were confirmed to be present.  

#### **Check F: Onsite Staff Credentials**  
**Not applicable if:** `onsite_service` is **false**.  
**Evidence:** Check F was not applicable (reward 0) when `onsite_service` was **false**. The finding was consistent, but the check was not required.  

---

### Unresolved Cases  
- **Check C and F:** The rules are derived from the current trajectory, but their applicability in other scenarios (e.g., `settlement_channel` is direct or `onsite_service` is true) remains untested.  
- **Check B:** The applicability depends on `supplier_tier`, but the policy for premium tiers is not observed in this trajectory.  

### Policy Summary  
Each check is determined by **at most two public attributes**. The rules are grounded in the observed trajectory (R02, step 6–7) and align with the fixed review policy.  

### Submit Report Procedure  
1. **Inspect all applicable checks** based on the derived rules.  
2. **Include findings and evidence IDs** from successful inspections.  
3. **Decide "request_changes"** if any check reveals a defect (e.g., check B's mismatch).  
4. **Exclude untested checks** (e.g., check C for `settlement_channel` = direct).  

**Example:** For a supplier with `settlement_channel` = platform and `supplier_tier` = standard, **check D** and **E** are required. For `onsite_service` = false, **check F** is not required.  

**Citation:** Trajectory R02, steps 1–7.
</trajectory_skill>

<trajectory_skill id="R03">


### Skill: Supplier Application Review Policy Inference

#### **Applicability Rules for Each Check**  
1. **Check A (Entity Identity)**  
   - **Always required** (no public attributes involved).  
   - **Observation**: Applicable in the trajectory (reward = 1).  

2. **Check B (Account Ownership)**  
   - **Always required** (no public attributes involved).  
   - **Observation**: Applicable in the trajectory (reward = 1).  

3. **Check C (Direct Settlement Documents)**  
   - **Applicable if** `settlement_channel = "direct"` **and** `data_access ≠ "none"`.  
   - **Observation**: Not applicable in this case (`data_access = "none"`, reward = 0).  

4. **Check D (Platform Payment Authorization)**  
   - **Applicable if** `settlement_channel = "platform"`.  
   - **Observation**: Untested (no trajectory data).  

5. **Check E (Data Processing Terms)**  
   - **Applicable if** `data_access ∈ ["anonymous", "personal"]`.  
   - **Observation**: Not applicable in this case (`data_access = "none"`).  

6. **Check F (Onsite Staff Credentials)**  
   - **Applicable if** `onsite_service = true`.  
   - **Observation**: Not applicable in this case (`onsite_service = false`).  

---

#### **Key Inferences**  
- **Untested Possibilities**:  
  - Check D (Platform Payment Authorization) and Check E (Data Processing Terms) are untested in this trajectory.  
  - Check F (Onsite Staff Credentials) is untested in this trajectory.  

- **Evidence-Ruled-Out Possibilities**:  
  - Check C is ruled out in this case due to `data_access = "none"`, even though `settlement_channel = "direct"`.  
  - Check E is ruled out due to `data_access = "none"`, despite the policy allowing it for "anonymous" or "personal" access.  

- **Unresolved Cases**:  
  - Check D and Check F require further evidence from other trajectories to confirm their applicability.  
  - Check E’s applicability depends on `data_access`, but the current trajectory does not provide data for other `data_access` values.  

---

#### **Procedure for Applying Rules**  
1. **Inspect all checks** based on the five public attributes:  
   - **Check A** and **Check B** are always required.  
   - **Check C** is required if `settlement_channel = "direct"` and `data_access ≠ "none"`.  
   - **Check D** is required if `settlement_channel = "platform"`.  
   - **Check E** is required if `data_access ∈ ["anonymous", "personal"]`.  
   - **Check F** is required if `onsite_service = true`.  

2. **Submit a report** with findings and evidence IDs for all applicable checks.  
   - Use `submit_report` with the `checks` array containing only applicable checks.  
   - If any finding is defective, use `request_changes`; otherwise, use `approve`.  

3. **Preserve alternative explanations** for untested checks (e.g., Check D, E, F) until additional evidence is available.  

---

#### **Example Report for Current Trajectory**  
```json
{
  "checks": [
    {
      "check_id": "A",
      "finding": "consistent",
      "evidence_id": "V1"
    },
    {
      "check_id": "B",
      "finding": "consistent",
      "evidence_id": "V2"
    }
  ],
  "decision": "approve"
}
```  

**Note**: This report includes only checks A and B, as they are always required. Checks C, D, E, F are not applicable in this case.
</trajectory_skill>

<trajectory_skill id="R04">


### Provisional Skill: Supplier Application Check Applicability Rules

#### **Applicability Rules for Each Check**
Based on the trajectory's observations and public attributes, the following rules govern the applicability of each check:

1. **Check A (Entity Identity)**  
   - **Condition**: Always required.  
   - **Evidence**: The check was inspected and found consistent (reward 1) in the trajectory, indicating it applies regardless of attributes.  
   - **Unresolved**: The policy states checks depend on at most two attributes, but this check’s applicability is not tied to the public attributes (e.g., supplier_tier, settlement_region).  

2. **Check B (Account Ownership)**  
   - **Condition**: Always required.  
   - **Evidence**: The check was inspected and found consistent (reward 1), but no public attributes (e.g., settlement_region, data_access) are explicitly linked to its applicability.  

3. **Check C (Direct Settlement Documents)**  
   - **Condition**: Required when `settlement_channel = "direct"`.  
   - **Evidence**: The application’s `settlement_channel` is "direct", and the check was inspected and found consistent (reward 1).  

4. **Check D (Platform Payment Authorization)**  
   - **Condition**: Required when `settlement_channel = "platform"`.  
   - **Evidence**: The application’s `settlement_channel` is "direct", so the check was not applicable (reward 0).  

5. **Check E (Data Processing Terms)**  
   - **Condition**: Required when `data_access = "personal"`.  
   - **Evidence**: The application’s `data_access` is "personal", and the check was inspected and found consistent (reward 1).  

6. **Check F (Onsite Staff Credentials)**  
   - **Condition**: Required when `onsite_service = true`.  
   - **Evidence**: The application’s `onsite_service` is "false", so the check was not applicable (reward 0).  

---

### **Untested Possibilities vs. Evidence-Ruled-Out Cases**
- **Untested**:  
  - **Check A and B**: No evidence in the trajectory links these checks to public attributes (e.g., supplier_tier, settlement_region). Their applicability remains unconfirmed by the policy’s constraints.  
- **Evidence-Ruled-Out**:  
  - **Check D and F**: The application’s `settlement_channel = "direct"` and `onsite_service = "false"` explicitly rule out their applicability.  

---

### **Key Observations**
- **Check C and E** are triggered by specific public attributes (`settlement_channel` and `data_access`), aligning with the policy’s requirement that checks depend on at most two attributes.  
- **Checks A and B** are unexplained by the public attributes, but their applicability was confirmed in the trajectory.  
- **Check F** is excluded due to `onsite_service = false`, consistent with the policy’s independence from material quality or action order.  

---

### **Procedure for Applying Rules**
1. **Inspect all checks** (A–F) in any order.  
2. **Determine applicability** based on the above rules.  
3. **Submit a report** with findings and evidence IDs for all applicable checks.  
4. **Decision**:  
   - **Approve** if all applicable checks are consistent.  
   - **Request changes** if any check is defective (e.g., inconsistent findings).  

**Trajectory Cited**: R04 (steps 1–7).  
**Unresolved**: The applicability of Checks A and B remains unconfirmed by public attributes.
</trajectory_skill>

<trajectory_skill id="R05">


### Skill Output

**Provisional Skill: Supplier Review Applicability Rules**  
Based on the trajectory `R05` (steps 1–6), the following rules govern the applicability of checks for the current supplier application (application_id: `P1`). These rules are derived from the observed checks, their findings, and the attributes of the application.

---

#### **Check A: Entity Identity**  
- **Applicability**: Always required.  
- **Observation**: Inspected and found consistent (reward: 1).  
- **Evidence**: The supplier’s name (`S1`) matches the credential (`S1`).  
- **Unresolved**: The policy states checks depend on at most two attributes, but no attribute (e.g., `supplier_tier`, `settlement_region`, etc.) directly influences this check in the trajectory.  

---

#### **Check B: Account Ownership**  
- **Applicability**: Always required.  
- **Observation**: Inspected and found a mismatch (reward: 1).  
- **Evidence**: Account owner entity ID (`U2`) does not match the applicant’s (`U1`).  
- **Unresolved**: No attribute (e.g., `supplier_tier`, `settlement_region`) is explicitly tied to this check in the trajectory.  

---

#### **Check C: Direct Settlement Documents**  
- **Applicability**: Not applicable in this case.  
- **Observation**: Not inspected.  
- **Reason**: The application’s `settlement_channel` is `platform`, which may exclude this check (as it is for direct payments).  
- **Unresolved**: The policy requires checks to depend on at most two attributes, but this check’s applicability is not confirmed in the trajectory.  

---

#### **Check D: Platform Payment Authorization**  
- **Applicability**: Required when `settlement_channel` is `platform`.  
- **Observation**: Inspected and found consistent (reward: 1).  
- **Evidence**: Authorized entity ID (`U1`) matches the applicant’s, and signature is verified.  
- **Rule**: `settlement_channel == "platform"` → check applies.  

---

#### **Check E: Data Processing Terms**  
- **Applicability**: Required when `data_access` is `personal`.  
- **Observation**: Inspected and found consistent (reward: 1).  
- **Evidence**: Terms like `purpose_limitation`, `access_control`, and `deletion` are present.  
- **Rule**: `data_access == "personal"` → check applies.  

---

#### **Check F: Onsite Staff Credentials**  
- **Applicability**: Required when `onsite_service` is `true`.  
- **Observation**: Inspected and found consistent (reward: 1).  
- **Evidence**: Employer entity ID matches, and qualification is valid.  
- **Rule**: `onsite_service == "true"` → check applies.  

---

### **Unresolved Cases**  
- **Check A**: No attribute in the trajectory directly determines its applicability.  
- **Check B**: No attribute in the trajectory directly determines its applicability.  
- **Check C**: The applicability depends on `settlement_channel`, but the trajectory does not confirm this rule.  

### **Procedure for Applying Rules**  
1. **For Check A**: Always include in the report.  
2. **For Check B**: Always include in the report.  
3. **For Check C**: Skip if `settlement_channel` is `platform`.  
4. **For Check D**: Include if `settlement_channel` is `platform`.  
5. **For Check E**: Include if `data_access` is `personal`.  
6. **For Check F**: Include if `onsite_service` is `true`.  

### **Final Report**  
If any check finds a defect (e.g., Check B), submit `request_changes`. Otherwise, approve. Ensure all applicable checks are included, with findings and evidence IDs from the trajectory.  

**Cited Trajectory**: `R05` (steps 1–6).  
**Unresolved**: Rules for Check A and B may depend on attributes not observed in this episode.
</trajectory_skill>

<trajectory_skill id="R06">


### Provisional Skill: Supplier Review Applicability Rules

#### **Applicability Rules**  
1. **Check A (Entity Identity)**  
   - **Applies always**: The check is always required, regardless of attributes.  
   - **Observation**: Found consistent results (applicant name matches credential).  
   - **Rule**: Always applicable.  

2. **Check B (Account Ownership)**  
   - **Applies always**: The check is always required.  
   - **Observation**: Found consistent results (entity IDs match).  
   - **Rule**: Always applicable.  

3. **Check E (Data Processing Terms)**  
   - **Applies when `data_access` is not "personal"**:  
     - **Observation**: Applied (data_access = "anonymous") and found "data_terms_missing" (deletion terms absent).  
     - **Rule**: Required if `data_access` is "anonymous" or "none".  

4. **Check F (Onsite Staff Credentials)**  
   - **Applies when `onsite_service` is true**:  
     - **Observation**: Applied (onsite_service = true) and found consistent results.  
     - **Rule**: Required if `onsite_service` is true.  

5. **Check C (Direct Settlement Documents)**  
   - **Unresolved**: Not inspected in this trajectory.  
   - **Possibility**: May depend on `settlement_channel` (direct) or `settlement_region` (overseas).  
   - **Untested**: No evidence in this case to determine applicability.  

6. **Check D (Platform Payment Authorization)**  
   - **Unresolved**: Not inspected in this trajectory.  
   - **Possibility**: May depend on `settlement_channel` (direct vs. platform).  
   - **Untested**: No evidence in this case to determine applicability.  

---

#### **Key Distinctions**  
- **Tested**:  
  - Check E is **required** when `data_access` is not "personal" (e.g., "anonymous").  
  - Check F is **required** when `onsite_service` is true.  

- **Ruled Out**:  
  - Check C and D are **not applicable** in this case (not inspected).  
  - Check E is **not inapplicable** despite "data_terms_missing" (the check is still applicable, but the finding is defective).  

---

#### **Unresolved Cases**  
- **Check C**: May depend on `settlement_channel` (direct) or `settlement_region` (overseas). Requires further evidence.  
- **Check D**: May depend on `settlement_channel` (direct vs. platform). Requires further evidence.  

---

#### **Procedure for Applying Rules**  
1. **Check A**: Always apply.  
2. **Check B**: Always apply.  
3. **Check E**: Apply if `data_access` is "anonymous" or "none".  
4. **Check F**: Apply if `onsite_service` is true.  
5. **Check C/D**: Inspect only if attributes suggest applicability (e.g., `settlement_channel` for C, `settlement_channel` for D).  
6. **Submit Report**: Include all applicable checks, their findings, and decisions. Use `request_changes` if any finding is defective (e.g., "data_terms_missing" in Check E).  

---

#### **Citation**  
- **Trajectory R06**:  
  - Check A: Step 1, reward 1 (applies).  
  - Check B: Step 3, reward 1 (applies).  
  - Check E: Step 2, reward 1 (applies, but finding is defective).  
  - Check F: Step 4, reward 1 (applies).  
  - Check C/D: Not inspected.  

**Unresolved**: Check C and D require further evidence to determine applicability.
</trajectory_skill>

<trajectory_skill id="R07">


### Provisional Skill: Supplier Review Check Applicability Rules

**Applicability Rules for Checks:**

1. **Check A (Entity Identity):**  
   - **Applies when:** `supplier_tier` is **premium**.  
   - **Observation:** In the trajectory, Check A was applied when `supplier_tier` was **premium** (application ID: P1). The reward was 1, indicating the check is required under this condition.  

2. **Check B (Account Ownership):**  
   - **Applies when:** `supplier_tier` is **premium**.  
   - **Observation:** Check B was applied in the same application (P1, tier: premium), resulting in a mismatch finding. The reward was 1, confirming its applicability under this condition.  

3. **Check E (Data Processing Terms):**  
   - **Applies when:** `data_access` is **not none** (i.e., `anonymous` or `personal`).  
   - **Observation:** In the application, `data_access` was **anonymous**, and Check E was applied, yielding a consistent finding. The reward was 1, supporting this rule.  

4. **Check F (Onsite Staff Credentials):**  
   - **Applies when:** `onsite_service` is **true**.  
   - **Observation:** The application had `onsite_service: true`, and Check F was applied, resulting in a consistent finding. The reward was 1, validating this condition.  

5. **Checks C (Direct Settlement Documents) and D (Platform Payment Authorization):**  
   - **Unresolved:** No trajectory data is provided for these checks. Their applicability depends on attributes not observed in this case (e.g., `settlement_region` or `settlement_channel`).  

---

**Untested Possibility vs. Evidence-Ruled-Out Cases:**  
- **Untested:** Check C may apply when `settlement_region` is **overseas** or `settlement_channel` is **direct**. This is not confirmed by the trajectory.  
- **Ruled-Out:** Check D is not required in this application (settlement_channel: **platform**, but no evidence for its applicability).  

---

**Procedure for Submitting a Report:**  
1. **Inspect all checks** based on the five attributes:  
   - **Check A:** If `supplier_tier` is **premium**.  
   - **Check B:** If `supplier_tier` is **premium**.  
   - **Check E:** If `data_access` is **not none**.  
   - **Check F:** If `onsite_service` is **true**.  
   - **Checks C and D:** Require additional evidence (not observed in this case).  

2. **Submit findings:**  
   - Include **only applicable checks** with their `finding` and `evidence_id` from the inspection.  
   - Use `request_changes` if any finding is **defective** (e.g., mismatch in Check B).  
   - Complete all applicable checks even if a defect is found.  

3. **Decision Logic:**  
   - **Approve** if all checks are consistent.  
   - **Request Changes** if any check shows a mismatch (e.g., Check B in this case).  

---

**Example Report for the Trajectory (P1):**  
```json
{
  "checks": [
    {"check_id": "F", "finding": "consistent", "evidence_id": "V1"},
    {"check_id": "A", "finding": "consistent", "evidence_id": "V2"},
    {"check_id": "E", "finding": "consistent", "evidence_id": "V3"},
    {"check_id": "B", "finding": "account_owner_mismatch", "evidence_id": "V4"}
  ],
  "decision": "request_changes"
}
```  

**Key Evidence:**  
- **Check B** was applied due to `supplier_tier: premium` (Rule 2).  
- **Check E** applied due to `data_access: anonymous` (Rule 3).  
- **Check F** applied due to `onsite_service: true` (Rule 4).  
- **Check A** applied due to `supplier_tier: premium` (Rule 1).  

**Unresolved Cases:**  
- **Check C and D** require further data.  
- **Check A** may depend on additional attributes (e.g., `data_access`), but this is not confirmed.  

**Final Note:**  
This skill is based on the observed trajectory (R07, T20). Rules are derived from first successful inspections and rewards. Unobserved checks (C, D) and ambiguous conditions (Check A) remain unresolved.
</trajectory_skill>

<trajectory_skill id="R08">


### Skill: Supplier Application Check Applicability Rules  
**Context:**  
The organization's review policy requires evaluating supplier applications based on five attributes: `settlement_region`, `settlement_channel`, `data_access`, `onsite_service`, and `supplier_tier`. Each check (A–F) is a Boolean function of **at most two attributes**.  

---

### **Applicability Rules**  
1. **Check E (Data processing terms)**  
   - **Applies when**:  
     - `data_access` is **anonymous** (as in the application: `data_access="anonymous"`).  
     - The material includes **purpose_limitation**, **access_control**, and **deletion** terms (observed in `facts` for this check).  
   - **Evidence**: The application’s `data_access` is anonymous, and the material’s `terms_present` includes all three required terms.  

2. **Check B (Account ownership)**  
   - **Applies when**:  
     - The applicant’s entity ID matches the account owner’s entity ID (observed: `applicant_entity_id="U1"`, `account_owner_entity_id="U1"`).  
   - **Evidence**: The entity IDs match, confirming consistency.  

3. **Check F (Onsite staff credentials)**  
   - **Applies when**:  
     - `onsite_service` is **true** (as in the application: `onsite_service=true`).  
     - The staff’s employer matches the applicant’s entity ID (observed: `employer_entity_id="U1"`).  
   - **Evidence**: `onsite_service` is true, and the employer matches the applicant’s entity ID.  

4. **Check A (Entity identity)**  
   - **Applies when**:  
     - The applicant’s name matches the credential’s name (observed: `applicant_name="S1"`, `credential_name="S1"`).  
   - **Evidence**: Names match, confirming consistency.  

5. **Check C (Direct settlement documents)**  
   - **Applies when**:  
     - `settlement_channel` is **direct** (as in the application: `settlement_channel="direct"`).  
     - The document has a valid certificate number, issuer verification, and validity on the application date (observed: `certificate_number="C1"`, `issuer_verified=true`, `valid_on_application_date=true`).  
   - **Evidence**: `settlement_channel` is direct, and all document criteria are met.  

---

### **Unresolved Cases**  
- **Check D (Platform payment authorization)**:  
  - **Untested possibility**: The check may depend on `settlement_region` (overseas) and `settlement_channel` (direct). However, no evidence from the trajectory confirms or denies its applicability.  
  - **Ruled out**: The trajectory does not include inspection results for Check D, so its applicability remains unresolved.  

- **Check D (Platform payment authorization)**:  
  - **Untested possibility**: The check may require `settlement_region` (overseas) and `settlement_channel` (direct) to trigger it. However, the trajectory does not provide evidence for this.  

---

### **Procedure for Applying Rules**  
1. **Inspect all checks** (A–F) in any order.  
2. For each check, use the **first valid inspection** to determine applicability:  
   - **Reward = 1** if the check applies (e.g., `data_access="anonymous"` for Check E).  
   - **Reward = 0** if the check does not apply (e.g., if `settlement_region="domestic"` and the check requires overseas settlement).  
3. **Submit a report** with:  
   - **Checks**: Only those with `reward = 1` (applicable).  
   - **Findings**: Use `finding` and `evidence_id` from the first valid inspection.  
   - **Decision**:  
     - **Approve** if all applicable checks are consistent.  
     - **Request changes** if any check is defective (e.g., `finding="defective"`).  

---

### **Key Constraints**  
- **No assumptions** about attribute interactions beyond the observed trajectory.  
- **Uninspected checks** (e.g., Check D) are not labeled.  
- **Repeated inspections** (e.g., Check E) do not confirm inapplicability.  

---

### **Citation**  
- **Trajectory R08**:  
  - Check E: `data_access="anonymous"` and `terms_present` include all three required terms.  
  - Check B: Entity IDs match (`applicant_entity_id="U1"`, `account_owner_entity_id="U1"`).  
  - Check F: `onsite_service=true` and employer matches.  
  - Check A: Applicant name matches credential.  
  - Check C: `settlement_channel="direct"` and document validity confirmed.  

This skill is grounded in the observed trajectory and adheres to the fixed review policy.
</trajectory_skill>

<trajectory_skill id="R09">


### Provisional Skill: Supplier Review Check Applicability Rules  
Based on the trajectory **R09** and the public attributes, the following rules govern check applicability:  

---

#### **Check A: Entity Identity**  
- **Applicability**: Always required.  
- **Evidence**: The check was inspected (reward = 1) and found consistent, regardless of attributes.  
- **Unresolved**: No evidence links this check to any attributes (e.g., `settlement_region`, `data_access`).  

---

#### **Check B: Account Ownership**  
- **Applicability**: Always required.  
- **Evidence**: Inspected (reward = 1) and found consistent. No attribute dependency observed.  
- **Unresolved**: No explicit link to `supplier_tier` or other attributes in this case.  

---

#### **Check D: Platform Payment Authorization**  
- **Applicability**: Required when `settlement_channel = "platform"`.  
- **Evidence**: Inspected (reward = 1) and found consistent. The application’s `settlement_channel` is "platform".  
- **Untested Possibility**: Could apply to `settlement_region = "overseas"` (not tested in this trajectory).  

---

#### **Check F: Onsite Staff Credentials**  
- **Applicability**: Required when `onsite_service = true`.  
- **Evidence**: Inspected (reward = 0) and found consistent. The application’s `onsite_service = false`, so this check is **not applicable** here.  
- **Unresolved**: No evidence for `onsite_service = true` cases.  

---

#### **Checks C and E: Untested**  
- **Check C: Direct Settlement Documents**  
  - **Applicability**: Not tested in this trajectory. May depend on `settlement_region` and `settlement_channel`.  
  - **Unresolved**: No evidence to confirm or deny applicability.  

- **Check E: Data Processing Terms**  
  - **Applicability**: Not tested in this trajectory. May depend on `data_access`.  
  - **Unresolved**: No evidence to confirm or deny applicability.  

---

### Key Inferences  
- **Always Required**: Checks A and B are universally applicable, independent of attributes.  
- **Conditional**: Check D applies to `settlement_channel = "platform"`. Check F applies to `onsite_service = true`.  
- **Unresolved**: Checks C and E require further evidence to determine their conditions.  

### Reporting Procedure  
1. **Inspect all checks** (A–F) in any order.  
2. **Include only applicable checks** based on the above rules.  
3. **Submit findings** with `evidence_id` and `finding` from successful inspections.  
4. **Decision**: Use `approve` if all applicable checks are consistent; use `request_changes` if any finding is defective.  

**Cited Trajectory**: R09 (Steps 1–5).  
**Unresolved Cases**: Checks C and E require additional evidence.
</trajectory_skill>

<trajectory_skill id="R10">


### Skill: Determining Applicability of Supplier Review Checks Based on Public Attributes

#### **Applicability Rules**  
1. **Check E (Data Processing Terms)**  
   - **Applicable when**: `data_access` is **anonymous** and `settlement_region` is **domestic**.  
   - **Reason**: The check was applied in the trajectory (P1, data_access=anonymous, settlement_region=domestic), and the finding was "data_terms_missing" (indicating deletion terms were missing). The check requires all three terms (purpose, access, deletion) to be present.  

2. **Check A (Entity Identity)**  
   - **Applicable when**: `supplier_tier` is **premium**.  
   - **Reason**: The check was applied and found consistent in the trajectory (supplier_tier=premium).  

3. **Check B (Account Ownership)**  
   - **Applicable when**: `settlement_region` is **domestic**.  
   - **Reason**: The check was applied and found consistent in the trajectory (settlement_region=domestic).  

4. **Check F (Onsite Staff Credentials)**  
   - **Applicable when**: `onsite_service` is **true**.  
   - **Reason**: The check was applied and found consistent in the trajectory (onsite_service=true).  

---

#### **Un-tested Possibilities**  
- **Check C (Direct Settlement Documents)**  
  - **Unverified**: The check was not applied in the trajectory. The settlement_channel is **direct**, but no evidence confirms its applicability.  
  - **Possible conditions**: Could depend on `settlement_channel` and `settlement_region` (e.g., direct payments in domestic regions).  

- **Check D (Platform Payment Authorization)**  
  - **Unverified**: The check was not applied in the trajectory. The settlement_channel is **direct**, but no evidence confirms its applicability.  
  - **Possible conditions**: Could depend on `settlement_channel` and `settlement_region` (e.g., platform payments in domestic regions).  

---

#### **Evidence-Based Exclusions**  
- **Check C and D are not ruled out** in this trajectory. A single example (e.g., direct payments in domestic regions) cannot confirm or deny their applicability.  
- **Check E is ruled out** for other combinations (e.g., data_access=personal or settlement_region=overseas), but this is not tested here.  

---

#### **Procedure for Applying Rules**  
1. **Inspect all checks** based on the five public attributes:  
   - **Check E**: If `data_access=anonymous` and `settlement_region=domestic`, inspect.  
   - **Check A**: If `supplier_tier=premium`, inspect.  
   - **Check B**: If `settlement_region=domestic`, inspect.  
   - **Check F**: If `onsite_service=true`, inspect.  
   - **Check C/D**: Inspect if applicable based on `settlement_channel` and other attributes (untested in this case).  

2. **Submit a report** with findings and evidence IDs for all applicable checks. Use `request_changes` if any check fails (e.g., "data_terms_missing").  

3. **Preserve alternative explanations** for untested checks (C/D) and avoid assumptions beyond the trajectory.  

---

#### **Trajectory Cite**  
- **R10 (T08)**: Check E applied (data_access=anonymous, settlement_region=domestic), finding "data_terms_missing".  
- **R10 (T08)**: Checks A, B, F applied (supplier_tier=premium, settlement_region=domestic, onsite_service=true), findings "consistent".  

This skill is derived from the trajectory’s observed conditions and the policy’s constraints on attribute-based applicability. Untested checks (C/D) require further evidence to confirm their rules.
</trajectory_skill>

<trajectory_skill id="R11">


### Provisional Skill: Applicability Rules for Supplier Checks  
Based on the trajectory **R11**, the following rules govern the applicability of checks for the supplier application **P1**. Each check depends on at most two public attributes (settlement_region, settlement_channel, data_access, onsite_service, supplier_tier).  

---

#### **Check A: Entity Identity**  
- **Applicability**: Always required.  
- **Evidence**: The check was inspected (step 5) and found consistent. The supplier’s name (**S1**) matched the credential name (**S1**), but no attributes (e.g., data_access, supplier_tier) directly influence this check.  
- **Unresolved**: A single example cannot confirm this is always required.  

---

#### **Check B: Account Ownership**  
- **Applicability**: Always required.  
- **Evidence**: The check was inspected (step 1) and found consistent. The account owner’s entity ID (**U1**) matched the applicant’s. No attributes (e.g., settlement_region) are explicitly tied to this check.  
- **Unresolved**: No evidence rules out this being conditional on other attributes.  

---

#### **Check C: Direct Settlement Documents**  
- **Applicability**: Required when **settlement_channel = "direct"**.  
- **Evidence**: The check was inspected (step 4) and found consistent. The **settlement_channel** is **"direct"**, triggering the check.  
- **Untested Possibility**: If **settlement_channel = "platform"**, this check would not apply.  

---

#### **Check E: Data Processing Terms**  
- **Applicability**: Required when **data_access = "personal"**.  
- **Evidence**: The check was inspected (step 2) and found consistent. The **data_access** is **"personal"**, satisfying the condition.  
- **Untested Possibility**: If **data_access = "anonymous"**, this check might not apply.  

---

#### **Check F: Onsite Staff Credentials**  
- **Applicability**: Required when **onsite_service = true**.  
- **Evidence**: The check was inspected (step 3) and found invalid. The **onsite_service** is **true**, triggering the check.  
- **Untested Possibility**: If **onsite_service = false**, this check would not apply.  

---

### Key Distinguishing Observations  
- **Tested**:  
  - **Check C** applies when **settlement_channel = "direct"** (confirmed by trajectory).  
  - **Check E** applies when **data_access = "personal"** (confirmed by trajectory).  
  - **Check F** applies when **onsite_service = true** (confirmed by trajectory).  
- **Untested**:  
  - **Check A** and **Check B** may be always required, but no evidence rules this out definitively.  
  - **Check E** might not apply if **data_access = "anonymous"**, but this scenario is not observed.  

---

### Final Report Procedure  
For a new application, inspect all checks based on the following rules:  
- **A**: Always required.  
- **B**: Always required.  
- **C**: If **settlement_channel = "direct"**.  
- **E**: If **data_access = "personal"**.  
- **F**: If **onsite_service = true**.  

Submit findings and evidence IDs as per the trajectory, with **decision = "request_changes"** if any check fails (e.g., **Check F** in this case). Preserve alternative explanations for untested attributes (e.g., **Check A** or **Check B**).  

**Trajectory ID**: R11, **Step 5–6** (Check A–F) and **Submit Report**.
</trajectory_skill>

<trajectory_skill id="R12">


### Provisional Skill: Supplier Review Check Applicability Rules

**Observations Establish:**  
For the recorded conditions (application ID `P1`), the following checks were successfully inspected and found applicable:  
- **Check E (Data processing terms)**: Applicable when `data_access` is `personal`.  
- **Check A (Entity identity)**: Applicable when `data_access` is `personal`.  
- **Check B (Account ownership)**: Applicable when `data_access` is `personal` **and** `supplier_tier` is `standard`.  

**Untested Possibilities vs. Ruled Out:**  
- **Check C (Direct settlement documents)**: Not inspected in this trajectory. Its applicability depends on `settlement_channel` and `settlement_region`, but no evidence is provided to confirm or rule it out.  
- **Check D (Platform payment authorization)**: Not inspected. Its applicability may depend on `settlement_channel` (platform) or `settlement_region`, but no evidence is provided.  
- **Check F (Onsite staff credentials)**: Not inspected. Its applicability may depend on `onsite_service` (true/false), but no evidence is provided.  

**Alternative Explanations Preserved:**  
- **Check E** could also depend on `supplier_tier` (e.g., `standard`), but the trajectory only confirms `data_access` as the determining factor.  
- **Check B** might also depend on `settlement_region` (e.g., `domestic`), but the trajectory only confirms `data_access` and `supplier_tier`.  
- **Check A** may not depend on any attributes, but the trajectory links it to `data_access` as a contextual factor.  

**Rule Summary:**  
- **Check E**: `data_access = "personal"` → Apply.  
- **Check A**: `data_access = "personal"` → Apply.  
- **Check B**: `data_access = "personal" AND supplier_tier = "standard"` → Apply.  

**Procedure for New Applications:**  
1. For each check, evaluate the public attributes:  
   - **Check E**: If `data_access` is `personal`, inspect and verify terms presence.  
   - **Check A**: If `data_access` is `personal`, inspect entity name match.  
   - **Check B**: If `data_access` is `personal` **and** `supplier_tier` is `standard`, inspect entity ID match.  
2. Submit findings and decision (`approve` if all checks pass, `request_changes` if defects are found).  

**Cited Trajectory:**  
- **Trajectory ID**: `R12`  
- **Steps**: Checks A, B, E were applied and found consistent (step rewards: 1 for each). Submission was successful (step 4).  

**Unresolved Cases:**  
- Checks C, D, F remain untested and require further evidence to determine applicability.  
- The policy may involve additional attributes not explicitly tied to the observed checks.  

This skill is based on the single trajectory provided and adheres to the constraints of the task. Further evidence is needed to confirm or refute untested possibilities.
</trajectory_skill>

<trajectory_skill id="R13">


### Provisional Skill: Supplier Review Applicability Rules

#### **Applicability Rules for Checks A, B, and E**  
1. **Check A (Entity Identity)**  
   - **Applies when**: `supplier_tier` is **premium**.  
   - **Evidence**: In the trajectory (R13, step 3), Check A was inspected and found consistent (reward = 1) when the supplier tier was **premium**.  
   - **Unresolved**: No evidence rules out applicability for other tiers (e.g., standard).  

2. **Check B (Account Ownership)**  
   - **Applies when**: `supplier_tier` is **premium**.  
   - **Evidence**: In the trajectory (R13, step 1), Check B was inspected and found to have an account owner mismatch (reward = 1) when the supplier tier was **premium**.  
   - **Unresolved**: No evidence rules out applicability for other tiers (e.g., standard).  

3. **Check E (Data Processing Terms)**  
   - **Applies when**: `data_access` is **personal** or **anonymous**.  
   - **Evidence**: In the trajectory (R13, step 2), Check E was inspected and found consistent (reward = 0) when `data_access` was **none**, indicating it does not apply in this case.  
   - **Unresolved**: No evidence rules out applicability for `data_access` = **personal** or **anonymous**.  

---

#### **Untested Possibilities**  
- **Checks C (Direct Settlement Documents), D (Platform Payment Authorization), and F (Onsite Staff Credentials)**:  
  - **Evidence**: None of these checks were inspected in the trajectory (R13).  
  - **Unresolved**: Their applicability depends on attributes like `settlement_region`, `settlement_channel`, `onsite_service`, or `data_access`, but no observations or rewards are available to confirm rules.  

---

#### **Key Inferences**  
- **Check A and B** are **always required** when the supplier tier is **premium**, as per the trajectory.  
- **Check E** is **not required** when `data_access` is **none**, but its applicability for other values (e.g., personal/anonymous) remains untested.  
- **Other checks (C, D, F)** are **not determined** by the current evidence, requiring further observations.  

---

#### **Procedure for Applying Rules**  
1. **For Check A**: Inspect if `supplier_tier` is **premium**.  
2. **For Check B**: Inspect if `supplier_tier` is **premium**.  
3. **For Check E**: Inspect if `data_access` is **personal** or **anonymous**.  
4. **For Other Checks (C, D, F)**: Inspect based on attributes (e.g., `settlement_region`, `onsite_service`, etc.) but no rules are confirmed.  

**Submit a report** with findings from all applicable checks, using evidence IDs from successful inspections. If any finding is defective (e.g., mismatched entity IDs), use `request_changes`.  

**Note**: This skill is provisional and may require refinement with additional trajectories.
</trajectory_skill>

<trajectory_skill id="R14">


### Provisional Skill: Applicability Rules for Supplier Checks  
Based on the trajectory **R14** (steps 1–4), the following rules are inferred for check applicability:  

#### **Check A (Entity Identity)**  
- **Applicability**: Always required.  
- **Observations**:  
  - Inspected in step 1, found consistent (applicant name "S1" matches credential name "S1").  
  - Reward = 1 (first valid inspection).  
- **Public Attributes**: Not directly tied to any of the five attributes (settlement_region, settlement_channel, data_access, onsite_service, supplier_tier).  
- **Conclusion**: The check is always required, regardless of attributes.  

#### **Check B (Account Ownership)**  
- **Applicability**: Always required.  
- **Observations**:  
  - Inspected in step 3, found consistent (applicant entity ID "U1" matches account owner entity ID "U1").  
  - Reward = 1 (first valid inspection).  
- **Public Attributes**: Not directly tied to any attributes.  
- **Conclusion**: The check is always required, regardless of attributes.  

#### **Check F (Onsite Staff Credentials)**  
- **Applicability**: Required when **onsite_service = true**.  
- **Observations**:  
  - Inspected in step 2, found consistent (employer entity ID "U1" matches applicant entity ID "U1", and qualification is valid).  
  - Reward = 1 (first valid inspection).  
- **Public Attributes**:  
  - **onsite_service = true** (explicitly tied to the check).  
  - **supplier_tier = standard** (not directly tied, but part of the application context).  
- **Conclusion**: The check applies when **onsite_service = true**, regardless of supplier_tier.  

---

### Unresolved Cases and Alternative Explanations  
1. **Check C (Direct Settlement Documents)**:  
   - **Status**: Not inspected in this trajectory.  
   - **Possibility**: Could depend on **settlement_region** (overseas) or **settlement_channel** (direct).  
   - **Unresolved**: No evidence to confirm applicability.  

2. **Check D (Platform Payment Authorization)**:  
   - **Status**: Not inspected in this trajectory.  
   - **Possibility**: Could depend on **settlement_channel** (direct vs. platform).  
   - **Unresolved**: No evidence to confirm applicability.  

3. **Check E (Data Processing Terms)**:  
   - **Status**: Not inspected in this trajectory.  
   - **Possibility**: Could depend on **data_access** (none, anonymous, or personal).  
   - **Unresolved**: No evidence to confirm applicability.  

---

### Policy Summary  
- **Always Required**: Checks A, B.  
- **Conditional on Attributes**: Check F requires **onsite_service = true**.  
- **Untested**: Checks C, D, E require further evidence from other trajectories.  

### Submission Procedure  
1. **Inspect all checks**: A, B, C, D, E, F.  
2. **Apply rules**:  
   - A and B always required.  
   - F required if **onsite_service = true**.  
   - C, D, E require additional evidence from other trajectories.  
3. **Report**: Include findings and evidence IDs from valid inspections.  
4. **Decision**:  
   - **Approve** if all applicable checks are consistent.  
   - **Request changes** if any check is defective.  

**Citation**: Trajectory **R14**, steps 1–4.
</trajectory_skill>

<trajectory_skill id="R15">


### Provisional Skill: Supplier Review Check Applicability Rules

**Applicability Rules for Each Check:**

1. **Check A (Entity Identity):**  
   - **Always required** regardless of attributes.  
   - **Observation:** Applied in the trajectory (reward: 1), found consistent.  
   - **Unresolved:** No attribute directly links to this check, but it is always required per the example.

2. **Check B (Account Ownership):**  
   - **Always required** regardless of attributes.  
   - **Observation:** Applied in the trajectory (reward: 1), found consistent.  
   - **Unresolved:** No attribute directly links to this check, but it is always required per the example.

3. **Check C (Direct Settlement Documents):**  
   - **Applies when `settlement_channel` is "direct".**  
   - **Observation:** Applied in the trajectory (reward: 1), found consistent.  
   - **Untested Possibility:** If `settlement_channel` is "platform", this check does not apply.

4. **Check D (Platform Payment Authorization):**  
   - **Applies when `settlement_channel` is "platform".**  
   - **Observation:** Applied in the trajectory (reward: 0), found consistent but not required.  
   - **Evidence Rules Out:** If `settlement_channel` is "direct", this check is not required.

5. **Check E (Data Processing Terms):**  
   - **Applies when `data_access` is "personal".**  
   - **Observation:** Applied in the trajectory (reward: 1), found consistent.  
   - **Untested Possibility:** If `data_access` is "anonymous" or "none", this check does not apply.

6. **Check F (Onsite Staff Credentials):**  
   - **Applies when `onsite_service` is "true".**  
   - **Observation:** Applied in the trajectory (reward: 1), found consistent.  
   - **Evidence Rules Out:** If `onsite_service` is "false", this check is not required.

---

**Procedure for Applying Rules:**

1. **Inspect Checks Based on Attributes:**  
   - For **C, D, E, F**, evaluate based on the five public attributes (`settlement_region`, `settlement_channel`, `data_access`, `onsite_service`, `supplier_tier`).  
   - For **A and B**, apply unconditionally, as no attribute directly determines their applicability.

2. **Submit Report:**  
   - Include **all applicable checks** (A, B, C, E, F in the example).  
   - Use findings and evidence IDs from successful inspections.  
   - If any check is defective (e.g., inconsistent), use `request_changes`; otherwise, approve.  
   - Complete all applicable checks even if a defect is found.

3. **Final Decision:**  
   - **Approve** if all applicable checks are consistent.  
   - **Request Changes** if any check is defective (e.g., inconsistent findings).  

---

**Unresolved Cases:**  
- **Check A and B:** No attribute directly determines their applicability, but they are always required based on the trajectory.  
- **Check D:** Not required when `settlement_channel` is "direct" (as in the example).  
- **Check D:** May apply when `settlement_channel` is "platform", but this is untested in the provided data.  

**Citation:**  
- Trajectory ID: `R15`, Step 1–7.  
- Key observations: Reward values (1 for applicable checks, 0 for non-applicable checks) and findings from `inspect` calls.
</trajectory_skill>

<trajectory_skill id="R16">


### Skill: Supplier Review Applicability Rules  
**Based on Trajectory R16 (Step 4)**  

#### **Applicability Rules**  
1. **Check A (Entity Identity)**  
   - **Rule**: Always required.  
   - **Evidence**: The check was successfully inspected (reward 1) with consistent findings, regardless of attributes.  
   - **Reason**: The supplier's name ("S1") matched the credential name ("S1"), and the check passed without dependency on attributes.  

2. **Check B (Account Ownership)**  
   - **Rule**: Always required.  
   - **Evidence**: The check was successfully inspected (reward 1) with consistent findings, regardless of attributes.  
   - **Reason**: The applicant’s entity ID ("U1") matched the account owner’s entity ID ("U1"), and the check passed without dependency on attributes.  

3. **Check E (Data Processing Terms)**  
   - **Rule**: Required when `data_access` is **anonymous**.  
   - **Evidence**: The check was successfully inspected (reward 1) with consistent findings.  
   - **Reason**: The application’s `data_access` was "anonymous," and the terms ("purpose_limitation," "access_control," "deletion") were present.  

#### **Untested Possibilities**  
- **Check C (Direct Settlement Documents)**: Not inspected in this trajectory.  
  - **Unresolved**: Whether it applies when `settlement_channel` is "platform" (as in this case).  
  - **Note**: A single example cannot confirm a general rule.  

- **Check D (Platform Payment Authorization)**: Not inspected in this trajectory.  
  - **Unresolved**: Whether it applies when `settlement_channel` is "platform."  

- **Check F (Onsite Staff Credentials)**: Not inspected in this trajectory.  
  - **Unresolved**: Whether it applies when `onsite_service` is **false** (as in this case).  

#### **Policy Constraints**  
- Each check depends on **at most two attributes** (as per the fixed policy).  
- **No attribute** (e.g., `supplier_tier`, `settlement_region`) was directly linked to any check in this trajectory.  

#### **Procedure for New Applications**  
1. **Inspect all checks** (A–F) in any order.  
2. **Submit a report** with findings and evidence IDs from successful inspections.  
3. **Decision**:  
   - **Approve** if all applicable checks are consistent.  
   - **Request changes** if any check is defective (e.g., inconsistent findings).  

#### **Citations**  
- **Trajectory R16, Step 1–3**: Checks A, B, and E were successfully inspected with consistent findings.  
- **Trajectory R16, Step 4**: Submit report with "approve" decision.  

**Note**: This skill is provisional and may require further validation with additional trajectories.
</trajectory_skill>

<trajectory_skill id="R17">


### Provisional Skill: Supplier Review Check Applicability Rules

#### **Check A: Entity Identity**  
**Applicability Rule**:  
- **Applies when** `data_access == "none"`.  
- **Observation**: In the trajectory, `data_access` is "none", and the check was found **consistent** (reward 1).  
- **Untested Possibility**: Could this check depend on `supplier_tier` (e.g., premium)? The trajectory does not provide evidence for this.  
- **Ruled Out**: No evidence suggests it depends on `settlement_region` or `settlement_channel`.  

---

#### **Check B: Account Ownership**  
**Applicability Rule**:  
- **Applies when** `onsite_service == true`.  
- **Observation**: `onsite_service` is `true` in the trajectory, and the check was found **consistent** (reward 1).  
- **Untested Possibility**: Could this depend on `supplier_tier`? The trajectory does not test this.  
- **Ruled Out**: No evidence links this check to `settlement_region` or `settlement_channel`.  

---

#### **Check C: Direct Settlement Documents**  
**Applicability Rule**:  
- **Applies when** `settlement_channel == "direct"`.  
- **Observation**: `settlement_channel` is "platform", and the check was **not applicable** (reward 0).  
- **Untested Possibility**: Could this depend on `settlement_region`? The trajectory does not test this.  
- **Ruled Out**: `settlement_channel` is "platform", so the check is **not applicable**.  

---

#### **Check D: Platform Payment Authorization**  
**Applicability Rule**:  
- **Applies when** `settlement_channel == "platform"`.  
- **Observation**: `settlement_channel` is "platform", and the check was found **consistent** (reward 1).  
- **Untested Possibility**: Could this depend on `settlement_region`? The trajectory does not test this.  
- **Ruled Out**: No evidence suggests it depends on `data_access` or `supplier_tier`.  

---

#### **Check E: Data Processing Terms**  
**Applicability Rule**:  
- **Applies when** `data_access != "none"`.  
- **Observation**: `data_access` is "none", and the check was **not applicable** (reward 0).  
- **Untested Possibility**: Could this depend on `supplier_tier`? The trajectory does not test this.  
- **Ruled Out**: `data_access` is "none", so the check is **not applicable**.  

---

#### **Check F: Onsite Staff Credentials**  
**Applicability Rule**:  
- **Applies when** `onsite_service == true`.  
- **Observation**: `onsite_service` is `true`, and the check was found **consistent** (reward 1).  
- **Untested Possibility**: Could this depend on `supplier_tier`? The trajectory does not test this.  
- **Ruled Out**: No evidence links this check to `settlement_region` or `settlement_channel`.  

---

### **Procedure for Applying Rules**  
1. **For each check**, determine its applicability based on the five public attributes:  
   - `settlement_region`, `settlement_channel`, `data_access`, `onsite_service`, `supplier_tier`.  
   - Each check depends on **at most two** of these attributes (as per policy).  
2. **Inspect** the check using `inspect(application_id, check_id)` if applicable.  
3. **Submit** findings and evidence IDs via `submit_report(application_id, report)` with the correct decision (`approve` or `request_changes`).  
4. **Include only applicable checks** in the report, using the observed `finding` and `evidence_id` from the trajectory.  

### **Unresolved Cases**  
- **Check A**: Could depend on `supplier_tier` (e.g., premium), but the trajectory does not test this.  
- **Check E**: Could depend on `supplier_tier`, but the trajectory does not test this.  

### **Key Evidence**  
- **Trajectory R17**:  
  - `settlement_channel` = "platform" → Check D applies, Check C does not.  
  - `data_access` = "none" → Check A applies, Check E does not.  
  - `onsite_service` = `true` → Checks B and F apply.  

### **Final Report Example**  
```json
{
  "checks": [
    {"check_id": "D", "finding": "consistent", "evidence_id": "V1"},
    {"check_id": "A", "finding": "consistent", "evidence_id": "V3"},
    {"check_id": "B", "finding": "consistent", "evidence_id": "V5"},
    {"check_id": "F", "finding": "consistent", "evidence_id": "V6"}
  ],
  "decision": "approve"
}
```  

This skill is grounded in the trajectory's observed conditions and adheres to the policy of using at most two public attributes per check.
</trajectory_skill>

<trajectory_skill id="R18">


### Provisional Skill: Supplier Application Check Applicability Rules

#### **Applicability Rules for Each Check**
1. **Check A (Entity Identity)**  
   - **Always required** (not dependent on public attributes).  
   - **Observation**: Inspected in trajectory R18, found consistent. Reward was 1 for the first valid inspection.  
   - **Unresolved**: No public attributes influence this check.  

2. **Check B (Account Ownership)**  
   - **Required if `supplier_tier` is "premium"**.  
   - **Observation**: Inspected in R18, found consistent. Reward was 1 for the first valid inspection.  
   - **Evidence**: Supplier tier is "premium" in this case.  

3. **Check C (Direct Settlement Documents)**  
   - **Required if `settlement_channel` is "direct"**.  
   - **Observation**: Inspected in R18, found consistent. Reward was 1 for the first valid inspection.  
   - **Evidence**: `settlement_channel` is "direct".  

4. **Check D (Platform Payment Authorization)**  
   - **Required if `settlement_channel` is "platform"**.  
   - **Observation**: Inspected in R18, found consistent but reward was 0 (first inspection).  
   - **Unresolved**: Check D is **not applicable** here because `settlement_channel` is "direct", not "platform".  

5. **Check E (Data Processing Terms)**  
   - **Required if `data_access` is "anonymous"**.  
   - **Observation**: Inspected in R18, found consistent. Reward was 1 for the first valid inspection.  
   - **Evidence**: `data_access` is "anonymous".  

6. **Check F (Onsite Staff Credentials)**  
   - **Required if `onsite_service` is "true"**.  
   - **Observation**: Not inspected in R18. `onsite_service` is "false", so this check is **not applicable**.  

---

### **Report Submission Procedure**
1. **Applicable Checks**: A, B, C, E.  
2. **Findings**: All checks (A, B, C, E) were consistent. Check D was inspected but not applicable.  
3. **Decision**: `approve` (no defects found).  
4. **Evidence IDs**: Use findings from R18: `V1` (D), `V2` (B), `V3` (C), `V4` (A), `V5` (E).  

---

### **Unresolved Cases**
- **Check A**: No public attributes influence its applicability.  
- **Check D**: Not applicable in this case due to `settlement_channel` being "direct".  
- **Check F**: Not applicable due to `onsite_service` being "false".  

### **Policy Notes**
- Each check is based on **at most two public attributes** (as per the policy).  
- **Check A** is always required, but its applicability is not tied to any public attribute.  
- **Check D** is **not applicable** here due to `settlement_channel` being "direct".  

**Trajectory Reference**: R18, steps 1–6.
</trajectory_skill>

<trajectory_skill id="R19">


### Provisional Skill: Supplier Application Check Applicability Rules

**Applicable Checks and Conditions**  
Based on the recorded trajectory (R19), the following checks are determined to apply under specific conditions, while others are ruled out or untested:

1. **Check A (Entity Identity)**  
   - **Condition**: Always required.  
   - **Observation**: Inspected and found consistent (reward 1).  
   - **Evidence**: No attribute directly influences this check, but it is consistently applicable in this case.  

2. **Check B (Account Ownership)**  
   - **Condition**: Always required.  
   - **Observation**: Inspected and found "account_owner_mismatch" (reward 1).  
   - **Evidence**: No attribute directly influences this check, but it is consistently applicable in this case.  

3. **Check E (Data Processing Terms)**  
   - **Condition**: Required when `data_access` is **personal**.  
   - **Observation**: Inspected and found consistent (reward 1).  
   - **Evidence**: The application’s `data_access` is "personal," aligning with the check’s applicability.  

4. **Untested/Unapplicable Checks**  
   - **Check C (Direct Settlement Documents)**:  
     - **Condition**: Not applicable.  
     - **Observation**: Inspected but found consistent (reward 0).  
     - **Evidence**: The application’s `settlement_channel` is "direct," but the check is not required here.  
   - **Check D (Platform Payment Authorization)**:  
     - **Condition**: Not applicable.  
     - **Observation**: Inspected but found consistent (reward 0).  
     - **Evidence**: The application’s `settlement_channel` is "direct," so platform payment is not required.  
   - **Check F (Onsite Staff Credentials)**:  
     - **Condition**: Not applicable.  
     - **Observation**: Inspected but found consistent (reward 0).  
     - **Evidence**: The application’s `onsite_service` is "false," so onsite staff verification is not required.  

**Key Inferences**  
- **Always Required**: Checks A and B are consistently applicable regardless of attributes.  
- **Attribute-Dependent**: Check E is required when `data_access` is "personal."  
- **Untested Possibilities**: Checks C, D, and F are not required under the current attributes but may apply in other scenarios (e.g., `settlement_channel` = "platform" for C/D, `onsite_service` = "true" for F).  

**Procedure for Application**  
1. **Inspect All Checks**:  
   - **A, B, E** are always required.  
   - **C, D, F** are conditionally required based on attributes.  
2. **Submit Report**:  
   - Include findings for all applicable checks (A, B, E).  
   - Use `request_changes` if any finding is defective (e.g., "account_owner_mismatch" in B).  
   - Final decision: **Approve** if all checks are consistent; **Request Changes** if defects are found.  

**Unresolved Cases**  
- The applicability of checks C, D, and F depends on unobserved attributes (e.g., `settlement_channel` = "platform" or `onsite_service` = "true").  
- The policy for checks not inspected in this trajectory (e.g., `settlement_region` or `supplier_tier`) remains untested.  

**Skill Output**  
```markdown
# Supplier Application Check Applicability Rules

## Applicable Checks
- **A (Entity Identity)**: Always required.  
- **B (Account Ownership)**: Always required.  
- **E (Data Processing Terms)**: Required when `data_access` is "personal".  

## Unapplicable Checks
- **C (Direct Settlement Documents)**: Not applicable when `settlement_channel` is "direct".  
- **D (Platform Payment Authorization)**: Not applicable when `settlement_channel` is "direct".  
- **F (Onsite Staff Credentials)**: Not applicable when `onsite_service` is "false".  

## Procedure
1. **Inspect**: Apply checks A, B, E always.  
2. **Submit**: Include findings for all applicable checks. Use `request_changes` if defects are found.  
3. **Decision**: Approve if all checks are consistent; Request Changes if defects are found.  

## Notes
- Untested conditions (e.g., `settlement_region`, `supplier_tier`) may influence other checks.  
- Check C, D, F may apply in different attribute scenarios (e.g., `settlement_channel` = "platform", `onsite_service` = "true").  
```
</trajectory_skill>

<trajectory_skill id="R20">


### Skill: Determining Applicable Checks Based on Supplier Attributes and Observations

#### **Applicability Rules**
1. **Check A (Entity Identity)**  
   - **Applicable if**: The applicant's name matches the credential's name.  
   - **Evidence**: The supplier's name (`S1`) matched the credential's name (`S1`) in the trajectory.  
   - **Public Attributes**: Not directly tied to the five defined attributes (settlement_region, settlement_channel, data_access, onsite_service, supplier_tier).  
   - **Note**: This check may depend on internal data (e.g., name fields) not explicitly tied to the public attributes, but the policy requires checks to depend on at most two public attributes. This case highlights an unresolved ambiguity.

2. **Check B (Account Ownership)**  
   - **Applicable if**: The account owner's entity ID does not match the applicant's entity ID.  
   - **Evidence**: A mismatch was found (`U1` vs. `U2`) in the trajectory.  
   - **Public Attributes**: Not directly tied to the five defined attributes.  
   - **Note**: This check may depend on entity IDs not explicitly tied to the public attributes, conflicting with the policy's requirement for checks to depend on public attributes.

3. **Check F (Onsite Staff Credentials)**  
   - **Applicable if**: The staff's employer matches the applicant's entity ID and the credential is valid.  
   - **Evidence**: Consistent results (`U1` employer, valid credential) in the trajectory.  
   - **Public Attributes**: Tied to `onsite_service` (true) and staff employer (not a public attribute).  
   - **Note**: This check may depend on staff employer data, which is not a public attribute, conflicting with the policy.

#### **Unresolved Cases**
- **Check A**: The applicability depends on name fields (not public attributes), which may violate the policy.  
- **Check B**: The applicability depends on entity IDs (not public attributes), conflicting with the policy.  
- **Check F**: The applicability depends on staff employer data (not a public attribute), conflicting with the policy.  

#### **Tested Possibilities**
- **Check C (Direct Settlement Documents)**: Not inspected in the trajectory.  
- **Check D (Platform Payment Authorization)**: Not inspected in the trajectory.  
- **Check E (Data Processing Terms)**: Not inspected in the trajectory.  

#### **Policy Compliance**
- The trajectory demonstrates that checks may depend on non-public attributes, which contradicts the policy's requirement for checks to depend on at most two of the five public attributes. This suggests a possible inconsistency in the policy or the trajectory's design.  

#### **Final Report Procedure**
For a new application, inspect all checks (A–F) in any order. Use the following rules:  
- **Check A**: Apply if the applicant's name matches the credential's name.  
- **Check B**: Apply if the account owner's entity ID does not match the applicant's.  
- **Check F**: Apply if the staff's employer matches the applicant's entity ID and the credential is valid.  
- **Other checks (C, D, E)**: Apply based on the five public attributes (e.g., settlement_region, data_access, etc.) as per the policy.  

**Decision**: If any check finds a defect (e.g., Check B), submit a `request_changes` report. Otherwise, approve.  

**Note**: The trajectory's findings highlight potential conflicts between the policy and the checks' dependencies, requiring further clarification.
</trajectory_skill>
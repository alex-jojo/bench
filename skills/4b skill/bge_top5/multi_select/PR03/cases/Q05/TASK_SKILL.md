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
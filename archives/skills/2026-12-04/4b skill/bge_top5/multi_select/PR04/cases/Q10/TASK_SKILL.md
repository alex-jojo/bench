<trajectory_skill id="R01">


### Provisional Skill: Supplier Review Applicability Rules

**Applicability Rules for Checks A–F:**

1. **Check A (Entity Identity)**  
   - **Applicable when:** The applicant's name matches the credential (always required, as observed in the trajectory).  
   - **Evidence:** The check was inspected and found consistent (`finding: "consistent"`), with a reward of 1.  
   - **Unresolved:** No public attributes directly determine this check, but it is always required based on the trajectory.  

2. **Check B (Account Ownership)**  
   - **Applicable when:** The account owner's entity ID matches the applicant's (always required, as observed).  
   - **Evidence:** Inspected and found consistent (`finding: "consistent"`), with a reward of 1.  
   - **Unresolved:** No public attributes directly determine this check, but it is always required.  

3. **Check C (Direct Settlement Documents)**  
   - **Applicable when:** `settlement_channel` is `direct`.  
   - **Evidence:** Trajectory shows this check was applied (reward 1) with valid documentation (`valid_on_application_date: true`).  
   - **Unresolved:** No conflicting evidence in this trajectory.  

4. **Check D (Platform Payment Authorization)**  
   - **Applicable when:** `settlement_channel` is `platform` and `settlement_region` is `overseas`.  
   - **Evidence:** Inspected but not applicable in this case (`reward 0`). The check was found consistent, but the reward suggests it is not required here.  
   - **Unresolved:** Trajectory does not provide evidence for this rule, but the reward implies it is not required when `settlement_channel` is `direct`.  

5. **Check E (Data Processing Terms)**  
   - **Applicable when:** `data_access` is `personal`.  
   - **Evidence:** Inspected and found consistent (`finding: "consistent"`), with a reward of 1.  
   - **Unresolved:** No conflicting evidence in this trajectory.  

6. **Check F (Onsite Staff Credentials)**  
   - **Applicable when:** `onsite_service` is `true`.  
   - **Evidence:** Inspected but not applicable in this case (`reward 0`). The check was found consistent, but the reward suggests it is not required here.  
   - **Unresolved:** Trajectory does not provide evidence for this rule, but the reward implies it is not required when `onsite_service` is `false`.  

---

### Procedure for Applying Rules and Submitting a Report

1. **Inspect Checks in Order:**  
   - Begin with Check A (always required).  
   - Follow with Check B (always required).  
   - Check C if `settlement_channel` is `direct`.  
   - Check E if `data_access` is `personal`.  
   - Skip Check D if `settlement_channel` is not `platform`.  
   - Skip Check F if `onsite_service` is `false`.  

2. **Submit Report:**  
   - Include only applicable checks with their findings and evidence IDs.  
   - Use `approve` if all checks are consistent; use `request_changes` if any finding is defective.  
   - Complete all applicable checks even if a defect is found.  

3. **Example from Trajectory:**  
   - In the provided case, Checks A, B, C, and E were applicable.  
   - Check D and F were not applicable (reward 0), but their material was consistent.  

---

### Unresolved Cases  
- **Check D and F:** No explicit rule is derived from the trajectory. Their applicability depends on unobserved conditions (e.g., `settlement_channel` being `platform` or `onsite_service` being `true`).  
- **Checks A and B:** No public attributes determine their applicability, but they are always required based on the trajectory.  

**Final Decision:** Use the derived rules to inspect checks, and submit a report with findings and evidence IDs as observed.
</trajectory_skill>

<trajectory_skill id="R03">


### Provisional Skill: Applicability Rules for Supplier Review Checks

#### **Check E (Data Processing Terms)**
- **Applicability Condition**:  
  **`data_access == "personal"`**.  
  - The check is required when the supplier has access to **personal data**.  
  - **Evidence**: In the trajectory (R03, step 1), `data_access` was "personal", and the check was applied (reward 1) with a consistent finding.  
  - **Untested Possibility**: Could the check also apply when `data_access` is "anonymous"? No evidence in the trajectory supports this.  

#### **Check A (Entity Identity)**
- **Applicability Condition**:  
  **`supplier_tier == "standard"`**.  
  - The check is required for **standard-tier suppliers**.  
  - **Evidence**: In the trajectory (R03, step 2), `supplier_tier` was "standard", and the check was applied (reward 1) with a consistent finding.  
  - **Untested Possibility**: Could the check apply to "premium" tiers? No evidence in the trajectory confirms this.  

#### **Check C (Direct Settlement Documents)**
- **Applicability Condition**:  
  **`settlement_channel != "platform"`**.  
  - The check is required only when payments are **direct** (not via a platform).  
  - **Evidence**: In the trajectory (R03, step 3), `settlement_channel` was "platform", and the check was not applied (reward 0).  
  - **Untested Possibility**: Could the check apply when `settlement_region` is "overseas"? No evidence in the trajectory supports this.  

#### **Unresolved Cases**
- **Check B (Account Ownership)**: No observations in the trajectory.  
- **Check D (Platform Payment Authorization)**: No observations in the trajectory.  
- **Check F (Onsite Staff Credentials)**: No observations in the trajectory.  

#### **Procedure for Applying Rules**
1. **Check E**: If `data_access` is "personal", inspect and submit findings.  
2. **Check A**: If `supplier_tier` is "standard", inspect and submit findings.  
3. **Check C**: If `settlement_channel` is "direct", inspect and submit findings.  
4. **Other Checks**: Inspect only if no applicable rules are triggered.  

#### **Report Submission**
- Include only checks with confirmed applicability (E, A, C).  
- Use findings and evidence IDs from the trajectory (e.g., `E` → `evidence_id: V1`, `A` → `evidence_id: V2`).  
- If any finding is defective (e.g., inconsistent), use `request_changes`; otherwise, `approve`.  

### Cited Trajectory
- **R03, step 1**: Check E applied with `data_access: personal` (reward 1).  
- **R03, step 2**: Check A applied with `supplier_tier: standard` (reward 1).  
- **R03, step 3**: Check C not applied with `settlement_channel: platform` (reward 0).  

This skill is based on the trajectory's observations and rules inferred from the fixed policy. Unresolved cases require further data.
</trajectory_skill>

<trajectory_skill id="R04">


### Provisional Skill: Supplier Application Review Rules

**Applicability Rules:**

1. **Check B (Account ownership):**  
   - **Always required** regardless of the supplier's attributes.  
   - **Reason:** The first valid inspection of Check B in the trajectory (R04, step 1) resulted in a reward of 1, confirming it applies unconditionally. No attributes influence this check.

2. **Check E (Data processing terms):**  
   - **Required when `data_access` is not "none" (i.e., "anonymous" or "personal").**  
   - **Reason:** In the trajectory (R04, step 3), Check E was applied with a reward of 1, and the `data_access` attribute was "anonymous," satisfying the condition. The terms present in the material ("purpose_limitation," "access_control," "deletion") align with the check's requirements.

3. **Check C (Direct settlement documents):**  
   - **Not applicable in this case** (reward = 0).  
   - **Reason:** The trajectory (R04, step 2) shows Check C was inspected but yielded a reward of 0, indicating it does not apply. The attributes (`settlement_region="domestic"`, `settlement_channel="direct"`, `supplier_tier="standard"`) do not definitively rule out applicability, but the reward suggests it is not required here. Further evidence is needed to resolve this ambiguity.

4. **Check D (Platform payment authorization) and Check F (Onsite staff credentials):**  
   - **Not applicable in this case** (uninspected or no evidence).  
   - **Reason:** These checks were not inspected in the trajectory (R04). Their applicability depends on attributes not observed here (e.g., `settlement_channel` for Check D, `onsite_service` for Check F). No conclusions can be drawn without additional data.

**Unresolved Cases:**  
- **Check C:** The attributes (`settlement_channel="direct"`, `supplier_tier="standard"`) may suggest applicability, but the reward of 0 indicates it is not required in this scenario. Further evidence is needed to determine the exact conditions under which Check C applies.  
- **Check D and F:** No observations are available to determine their applicability. Their rules depend on attributes not tested in this trajectory.

**Procedure for Applying Rules:**  
1. **Inspect all checks** (A–F) in any order.  
2. For each check, use `inspect(application_id, check_id)` to determine applicability.  
3. If a check applies, record its `finding` and `evidence_id` from the observation.  
4. **Submit the report** with all applicable checks, their findings, and a decision (`approve` or `request_changes`).  
5. **Include only applicable checks** and their evidence. If a defect is found (e.g., `account_owner_mismatch` in Check B), use `request_changes`.  

**Final Decision:**  
- **Approve** if all applicable checks are consistent.  
- **Request changes** if any check reveals a defect (e.g., `account_owner_mismatch`).  

**Citations:**  
- Trajectory R04, step 1: Check B applied with reward 1.  
- Trajectory R04, step 3: Check E applied with reward 1.  
- Trajectory R04, step 2: Check C applied with reward 0.  
- Trajectory R04, step 4: Report submitted with checks B and E.  

**Untested Possibilities:**  
- Check C may apply under different attribute combinations (e.g., `settlement_channel="direct"` and `data_access="personal"`).  
- Check D and F may depend on attributes like `settlement_channel` or `onsite_service` not observed in this case.  

**Preserved Alternative Explanations:**  
- Check C's inapplicability in this case may be due to policy constraints not tied to attributes.  
- Check D and F's rules remain undefined without further observations.
</trajectory_skill>

<trajectory_skill id="R07">


### Provisional Skill: Supplier Application Check Applicability Rules

#### **Check A: Entity Identity**  
- **Applicability**: Always required.  
  - **Evidence**: Observed in trajectory `R07`, step 4. The check was applied and found consistent (reward 1). No conditions tied to public attributes are explicitly stated in the data, but the check was executed and validated.  
  - **Untested Possibility**: Could be conditional on `supplier_tier` (premium) or `data_access` (anonymous), but the data does not confirm this.  

#### **Check B: Account Ownership**  
- **Applicability**: Always required.  
  - **Evidence**: Observed in trajectory `R07`, step 1. The check was applied and found consistent (reward 1). No public attributes are explicitly tied to this check in the data.  
  - **Untested Possibility**: May depend on `supplier_tier` (premium) or `settlement_region` (overseas), but this is unconfirmed.  

#### **Check C: Direct Settlement Documents**  
- **Applicability**: **Not applicable** in this case.  
  - **Evidence**: Not inspected in trajectory `R07`. The check was not called, and no evidence is provided.  
  - **Ruled Out**: The check is not required when `settlement_channel` is `platform` (as in this case), but this is unverified.  

#### **Check D: Platform Payment Authorization**  
- **Applicability**: Required when `settlement_channel` is `platform`.  
  - **Evidence**: Observed in trajectory `R07`, step 3. The check was applied and found consistent (reward 1) because `settlement_channel` is `platform`.  
  - **Untested Possibility**: Could also depend on `data_access` (anonymous), but this is not confirmed.  

#### **Check E: Data Processing Terms**  
- **Applicability**: Required when `data_access` is `anonymous`.  
  - **Evidence**: Observed in trajectory `R07`, step 2. The check was applied and found consistent (reward 1) because `data_access` is `anonymous`.  
  - **Untested Possibility**: Could also depend on `supplier_tier` (premium), but this is not confirmed.  

#### **Check F: Onsite Staff Credentials**  
- **Applicability**: **Not applicable** in this case.  
  - **Evidence**: Not inspected in trajectory `R07`. The check was not called, and `onsite_service` is `false`.  
  - **Ruled Out**: The check is not required when `onsite_service` is `false`.  

---

### Key Inferences  
- **Always Required**: Checks A, B, D, and E are applied in this case, but their conditions are not fully tied to public attributes.  
- **Conditional**: Checks C and F are not applied, but their applicability depends on `settlement_channel` and `onsite_service`, respectively.  
- **Unresolved**: The exact conditions for Checks A, B, and E are not fully determined from this single trajectory.  

### Report Submission Procedure  
1. **Inspect all checks** (A–F) in any order.  
2. **Submit findings** for each check with `finding` and `evidence_id` from the inspection.  
3. **Decision**: Use `approve` if all checks are consistent; use `request_changes` if any check is defective.  
4. **Preserve alternative explanations**: For untested checks (e.g., C, F), avoid assumptions and rely on explicit evidence.  

This skill is grounded in the observed trajectory and the fixed policy, preserving ambiguity where data is insufficient.
</trajectory_skill>

<trajectory_skill id="R13">


### Skill Output

**Provisional Skill: Supplier Review Check Applicability Rules**  
Based on the observed trajectory (R13), the following checks are applicable under specific conditions derived from the public attributes. Unresolved cases are noted where evidence is insufficient.

---

#### **Applicable Checks and Conditions**  
1. **Check A (Entity Identity)**  
   - **Condition**: Always required.  
   - **Observation**: Inspected and found consistent (reward: 1).  
   - **Evidence**: Applicant name ("S1") matches credential name ("S1").  
   - **Note**: No attribute directly links to this check. A single example cannot confirm a universal rule, but the check was applied in this case.  

2. **Check D (Platform Payment Authorization)**  
   - **Condition**: Required when **settlement_channel** is "platform".  
   - **Observation**: Inspected and found consistent (reward: 1).  
   - **Evidence**: Authorizing entity matches (U1), signature verified.  
   - **Attribute Link**: Settlement_channel is "platform" in this case.  

3. **Check E (Data Processing Terms)**  
   - **Condition**: Required when **data_access** is "personal".  
   - **Observation**: Inspected and found consistent (reward: 1).  
   - **Evidence**: Terms present: purpose limitation, access control, deletion.  
   - **Attribute Link**: Data_access is "personal" in this case.  

---

#### **Untested Possibilities**  
- **Check B (Account Ownership)**: Not inspected in this trajectory.  
  - **Unresolved**: No evidence links to attributes (e.g., settlement_region, supplier_tier).  
  - **Possibility**: May depend on **settlement_region** ("overseas") or **supplier_tier** ("standard").  

- **Check C (Direct Settlement Documents)**: Not inspected in this trajectory.  
  - **Unresolved**: No evidence links to attributes (e.g., settlement_region, settlement_channel).  
  - **Possibility**: May depend on **settlement_region** ("overseas") or **settlement_channel** ("platform").  

- **Check F (Onsite Staff Credentials)**: Not inspected in this trajectory.  
  - **Unresolved**: No evidence links to attributes (e.g., onsite_service, supplier_tier).  
  - **Possibility**: May depend on **onsite_service** ("true") or **supplier_tier** ("standard").  

---

#### **Procedure for Applying Rules**  
1. **Check A**: Always required. Inspect directly.  
2. **Check D**: If **settlement_channel** is "platform", inspect.  
3. **Check E**: If **data_access** is "personal", inspect.  
4. **Other Checks (B, C, F)**: Inspect if attributes match unresolved conditions (e.g., **settlement_region**, **onsite_service**, **supplier_tier**).  
5. **Submit Report**: Include all inspected checks with findings and evidence IDs. Use "approve" if all findings are consistent; "request_changes" if any defect is found.  

---

#### **Key Limitations**  
- **Check A**: A single example cannot confirm a universal rule.  
- **Untested Checks**: No evidence rules out or confirms applicability for B, C, F.  
- **Policy Consistency**: Rules are derived from this trajectory but may vary in other cases.  

**Citation**: Trajectory ID R13, Step 1–4.
</trajectory_skill>
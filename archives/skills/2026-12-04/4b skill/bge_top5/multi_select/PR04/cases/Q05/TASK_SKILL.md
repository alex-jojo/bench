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

<trajectory_skill id="R08">


### Provisional Skill: Supplier Application Review Rules

#### **Applicability Rules for Each Check**  
1. **Check A (Entity Identity)**  
   - **Applies when**: `supplier_tier` is **premium**.  
   - **Observation**: In the trajectory, the supplier tier is **premium**, and Check A was applied (reward: 1). The check verified consistency between the applicant's name and credential.  
   - **Unresolved**: No explicit attribute links to Check A, but its application aligns with the premium tier.  

2. **Check B (Account Ownership)**  
   - **Applies when**: `supplier_tier` is **premium**.  
   - **Observation**: The supplier tier is **premium**, and Check B was applied (reward: 1). The check confirmed matching entity IDs between applicant and account owner.  
   - **Unresolved**: No direct attribute link, but its application coincides with the premium tier.  

3. **Check F (Onsite Staff Credentials)**  
   - **Applies when**: `onsite_service` is **true**.  
   - **Observation**: `onsite_service` is **true**, and Check F was applied (reward: 1). The check validated staff credentials and employer matches.  
   - **Unresolved**: No other attributes link to Check F, but its application depends solely on `onsite_service`.  

4. **Check C (Direct Settlement Documents)**  
   - **Applies when**: `settlement_channel` is **direct** and `data_access` is **none**.  
   - **Observation**: `settlement_channel` is **direct**, but `data_access` is **none**. Check C was **not inspected** (no evidence).  
   - **Unresolved**: No explicit rule derived from the trajectory.  

5. **Check D (Platform Payment Authorization)**  
   - **Applies when**: `settlement_channel` is **platform**.  
   - **Observation**: `settlement_channel` is **direct**, so Check D is **not applicable** (no evidence).  

6. **Check E (Data Processing Terms)**  
   - **Applies when**: `data_access` is **personal** or **anonymous**.  
   - **Observation**: `data_access` is **none**, so Check E is **not applicable** (no evidence).  

---

### **Key Inferences**  
- **Check F** is definitively tied to `onsite_service`.  
- **Checks A and B** are applied when the supplier tier is **premium**, though no direct attribute links are explicitly stated.  
- **Check C** may require further evidence to confirm its applicability under `settlement_channel` = **direct** and `data_access` = **none**.  
- **Checks D and E** are not applicable in this case due to attribute mismatches.  

### **Procedure for Applying Rules**  
1. **Inspect all checks** based on the five attributes:  
   - **Check A**: If `supplier_tier` is **premium**, inspect.  
   - **Check B**: If `supplier_tier` is **premium**, inspect.  
   - **Check F**: If `onsite_service` is **true**, inspect.  
   - **Check C**: If `settlement_channel` is **direct** and `data_access` is **none**, inspect.  
   - **Check D/E**: Only if `settlement_channel` is **platform** or `data_access` is **personal/anonymous**, respectively.  
2. **Submit findings** for all applicable checks, including **defective materials** if identified.  
3. **Decision**:  
   - **Approve** if all checks pass (no defects).  
   - **Request changes** if any check fails (e.g., inconsistent data, missing evidence).  

### **Unresolved Cases**  
- **Check C** remains untested in this trajectory. Its applicability under `settlement_channel` = **direct** and `data_access` = **none** requires further validation.  
- **Checks A and B** may depend on the **premium tier**, but no explicit attribute rules are confirmed.  

### **Tool Usage Example**  
```python
# Example for Check F (Onsite Service)
inspect("P1", "F")  # Returns evidence if onsite_service is true
```

This skill is grounded in the trajectory's observed conditions and adheres to the policy of using at most two attributes per check. Unresolved cases are preserved for further analysis.
</trajectory_skill>

<trajectory_skill id="R10">


### Skill Output

**Provisional Skill: Determining Applicable Checks Based on Supplier Attributes**

**Applicability Rules:**

1. **Check A (Entity Identity):**  
   - **Applies when** `data_access` is not `none` (i.e., `anonymous` or `personal`).  
   - **Evidence:** In the trajectory, `data_access` was `anonymous`, and the first valid inspection of Check A (step 2) had a reward of `1`, confirming it applies.  

2. **Check B (Account Ownership):**  
   - **Applies when** `supplier_tier` is `standard`.  
   - **Evidence:** The trajectory shows `supplier_tier` was `standard`, and the first valid inspection of Check B (step 6) had a reward of `1`, confirming it applies.  

3. **Check E (Data Processing Terms):**  
   - **Applies when** `data_access` is not `none` (i.e., `anonymous` or `personal`).  
   - **Evidence:** `data_access` was `anonymous`, and the first valid inspection of Check E (step 4) had a reward of `1`, confirming it applies.  

**Untested Possibilities vs. Evidence-Ruled Out Cases:**  
- **Check C (Direct Settlement Documents):**  
  - **Ruled out** by evidence: The trajectory shows `settlement_channel` was `platform`, and the first valid inspection of Check C (step 1) had a reward of `0`, indicating it does not apply.  
  - **Alternative Explanation:** Check C may apply when `settlement_channel` is `direct`, but the given attributes (platform) negate this.  

- **Check D (Platform Payment Authorization):**  
  - **Ruled out** by evidence: The trajectory shows `settlement_channel` was `platform`, but the first valid inspection of Check D (step 3) had a reward of `0`, indicating it does not apply.  
  - **Alternative Explanation:** Check D may apply when `settlement_channel` is `platform`, but the evidence suggests other factors (e.g., missing authorization records) invalidate it.  

- **Check F (Onsite Staff Credentials):**  
  - **Ruled out** by evidence: The trajectory shows `onsite_service` was `false`, and the first valid inspection of Check F (step 5) had a reward of `0`, indicating it does not apply.  
  - **Alternative Explanation:** Check F may apply when `onsite_service` is `true`, but the given attributes (false) negate this.  

**Procedure for Applying Rules:**  
1. **Inspect Checks A, B, E** based on the attributes:  
   - Check A: If `data_access` is not `none`.  
   - Check B: If `supplier_tier` is `standard`.  
   - Check E: If `data_access` is not `none`.  
2. **Submit a report** including all applicable checks with their findings and evidence IDs.  
3. **Decision:** If all applicable checks are consistent (as in the trajectory), decide `approve`. If any check is defective, decide `request_changes`.  

**Cited Trajectory:**  
- **Trajectory ID:** R10, **Step 2 (Check A):** Reward `1` (applies).  
- **Trajectory ID:** R10, **Step 6 (Check B):** Reward `1` (applies).  
- **Trajectory ID:** R10, **Step 4 (Check E):** Reward `1` (applies).  

**Unresolved Cases:**  
- The applicability of Check D and Check C depends on additional factors not fully captured in the trajectory.  
- The reward for Check F (step 5) was `0`, but its applicability could be re-evaluated if `onsite_service` were `true`.  

**Final Report Example (for a new application):**  
- **Checks to Include:** A, B, E (if `data_access` is not `none` and `supplier_tier` is `standard`).  
- **Evidence IDs:** Use `V2` (Check A), `V6` (Check B), `V4` (Check E).  
- **Decision:** `approve` if all checks are consistent.
</trajectory_skill>
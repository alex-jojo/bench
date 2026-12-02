<trajectory_skill id="R01">


### Provisional Skill: Supplier Review Check Applicability Rules  

#### **Applicability Rules for Each Check**  
1. **Check A (Entity Identity)**  
   - **Condition**: Supplier tier is **premium**.  
   - **Observation**: Applied (reward 1). The application has `supplier_tier: premium`.  
   - **Evidence**: Consistent match between applicant name and credential.  

2. **Check B (Account Ownership)**  
   - **Condition**: Supplier tier is **premium**.  
   - **Observation**: Applied (reward 1). The application has `supplier_tier: premium`.  
   - **Evidence**: Applicant entity ID matches account owner entity ID.  

3. **Check C (Direct Settlement Documents)**  
   - **Condition**: Settlement channel is **direct** **and** settlement region is **domestic**.  
   - **Observation**: Applied (reward 1). The application has `settlement_channel: direct` and `settlement_region: domestic`.  
   - **Evidence**: Document invalid (valid_on_application_date: false).  

4. **Check D (Platform Payment Authorization)**  
   - **Condition**: Settlement channel is **platform**.  
   - **Observation**: Not applied (reward 0). The application has `settlement_channel: direct`.  
   - **Evidence**: Consistent, but irrelevant due to channel mismatch.  

5. **Check E (Data Processing Terms)**  
   - **Condition**: Data access is **personal**.  
   - **Observation**: Applied (reward 1). The application has `data_access: personal`.  
   - **Evidence**: Terms present (purpose limitation, access control, deletion).  

6. **Check F (Onsite Staff Credentials)**  
   - **Condition**: Onsite service is **true**.  
   - **Observation**: Not applied (reward 0). The application has `onsite_service: false`.  
   - **Evidence**: Consistent, but irrelevant due to onsite service mismatch.  

---

#### **Untested Possibilities vs. Ruled-Out Cases**  
- **Untested**:  
  - **Check A**: Could depend on `data_access` (e.g., personal). However, the trajectory shows it applies regardless of `data_access`, suggesting it is **always required** for premium tiers.  
  - **Check B**: Could depend on `settlement_region`, but the trajectory shows it applies for `settlement_region: domestic`.  

- **Ruled-Out**:  
  - **Check D**: Not applicable because the channel is **direct**, not **platform**.  
  - **Check F**: Not applicable because `onsite_service` is **false**, not **true**.  

---

#### **Unresolved Cases**  
- **Check A**: The policy states checks depend on at most two attributes. While `supplier_tier` is a key factor, the trajectory does not confirm if `data_access` or `settlement_region` also influence this check.  
- **Check B**: The trajectory does not clarify if `settlement_region` or `data_access` affects this check, though the application has `settlement_region: domestic` and `data_access: personal`.  

---

#### **Procedure for Applying Rules**  
1. **Check A**: Apply if `supplier_tier: premium`.  
2. **Check B**: Apply if `supplier_tier: premium`.  
3. **Check C**: Apply if `settlement_channel: direct` **and** `settlement_region: domestic`.  
4. **Check D**: Apply if `settlement_channel: platform`.  
5. **Check E**: Apply if `data_access: personal`.  
6. **Check F**: Apply if `onsite_service: true`.  

**Submit Report**: Include only applicable checks with findings and evidence IDs. If any finding is defective, decide `request_changes`; otherwise, `approve`.  

**Citation**: Trajectory `R01`, steps 1–7.
</trajectory_skill>

<trajectory_skill id="R10">


### Provisional Skill: Supplier Review Check Applicability Rules

**Applicability Rules for Each Check**  
Based on the observed trajectory (ID: R10, Step 7), the following rules define when each check applies, grounded in the five public attributes: `settlement_region`, `settlement_channel`, `data_access`, `onsite_service`, and `supplier_tier`.

---

#### **Check A: Entity Identity**  
- **Applies when**: `supplier_tier` is "premium" (observed in trajectory R10).  
- **Evidence**: The applicant's name ("S1") matched the credential ("S1") in the material (evidence ID: V5).  
- **Untested possibility**: Could this check apply to non-premium tiers? The trajectory does not include data for non-premium tiers, so this remains unresolved.  
- **Ruled out**: Not applicable when `supplier_tier` is "standard" (no evidence in this trajectory).  

---

#### **Check B: Account Ownership**  
- **Applies when**: `supplier_tier` is "premium" (observed in trajectory R10).  
- **Evidence**: The account owner's entity ID ("U1") matched the applicant's entity ID ("U1") (evidence ID: V4).  
- **Untested possibility**: Could this check apply to non-premium tiers? No evidence in this trajectory.  
- **Ruled out**: Not applicable when `supplier_tier` is "standard" (no evidence).  

---

#### **Check C: Direct Settlement Documents**  
- **Applies when**: `settlement_channel` is "direct" (not observed in this trajectory).  
- **Evidence**: The check was not applied (reward: 0). The application's `settlement_channel` is "platform", so the condition for this check is not met.  
- **Untested possibility**: Could this check apply to "platform" channels? No evidence in this trajectory.  
- **Ruled out**: Not applicable when `settlement_channel` is "platform" (observed in this trajectory).  

---

#### **Check D: Platform Payment Authorization**  
- **Applies when**: `settlement_channel` is "platform" (observed in trajectory R10).  
- **Evidence**: The authorized entity ID ("U1") matched the applicant's entity ID ("U1") (evidence ID: V6).  
- **Untested possibility**: Could this check apply to "direct" channels? No evidence.  
- **Ruled out**: Not applicable when `settlement_channel` is "direct" (no evidence).  

---

#### **Check E: Data Processing Terms**  
- **Applies when**: `data_access` is "anonymous" (observed in trajectory R10).  
- **Evidence**: The terms "purpose_limitation", "access_control", and "deletion" were all present (evidence ID: V2).  
- **Untested possibility**: Could this check apply to "personal" or "none" data access? No evidence.  
- **Ruled out**: Not applicable when `data_access` is "personal" or "none" (no evidence).  

---

#### **Check F: Onsite Staff Credentials**  
- **Applies when**: `onsite_service` is "true" (observed in trajectory R10).  
- **Evidence**: The staff member's employer ID ("U1") matched the applicant's entity ID ("U1") (evidence ID: V3).  
- **Untested possibility**: Could this check apply to "false" onsite_service? No evidence.  
- **Ruled out**: Not applicable when `onsite_service` is "false" (no evidence).  

---

### Key Unresolved Cases  
- **Check A and B**: The applicability depends on `supplier_tier` being "premium", but this rule has not been tested for "standard" tiers.  
- **Check C**: The condition (`settlement_channel` = "direct") is not met in this trajectory, but no evidence exists for "platform" channels.  
- **Check D**: The condition (`settlement_channel` = "platform") is met, but no evidence exists for "direct" channels.  

### Procedure for Applying Rules  
1. **Check C**: If `settlement_channel` is "direct", apply. Else, skip.  
2. **Check D**: If `settlement_channel` is "platform", apply. Else, skip.  
3. **Check E**: If `data_access` is "anonymous", apply. Else, skip.  
4. **Check F**: If `onsite_service` is "true", apply. Else, skip.  
5. **Check A and B**: If `supplier_tier` is "premium", apply. Else, skip.  

### Final Report Submission  
- **Checks to include**: A, B, D, E, F (all applicable based on attributes).  
- **Decision**: `approve` (no defective findings in this trajectory).  
- **Evidence IDs**: Use the observed evidence IDs (V1–V6) for each check.  

This skill is derived from the observed trajectory and adheres to the policy of using at most two attributes per check. Unresolved cases require further testing with different supplier tiers and settlement channels.
</trajectory_skill>

<trajectory_skill id="R12">


### Provisional Skill: Supplier Review Check Applicability Rules  
Based on the recorded trajectory (R12, step 1–4), the following rules are inferred for check applicability:  

#### **Check E (Data processing terms)**  
- **Applicable when**: `data_access` is **anonymous**.  
  - The application has `data_access: anonymous`, and check E was successfully inspected (reward 1) with findings consistent.  
  - **Evidence**: The check requires `data_access` to be anonymous (as per the application's profile).  

#### **Check A (Entity identity)**  
- **Always required** (no attribute dependency observed).  
  - The check was successfully inspected (reward 1) regardless of attributes.  
  - **Evidence**: The check passes when the applicant's name matches the credential (e.g., `supplier_name: S1` and `credential_name: S1`).  

#### **Check C (Direct settlement documents)**  
- **Applicable when**: `settlement_channel` is **direct**.  
  - The application has `settlement_channel: direct`, and check C was successfully inspected (reward 1).  
  - **Evidence**: The check validates document details (e.g., `certificate_number: C1`, `issuer_verified: true`).  

#### **Unresolved Cases**  
- **Check B (Account ownership)**: No observations in the trajectory. Could depend on `supplier_tier` (premium) or `settlement_region` (overseas), but no evidence is provided.  
- **Check D (Platform payment authorization)**: No observations. May depend on `settlement_region` (overseas) or `settlement_channel` (direct), but no data is available.  
- **Check F (Onsite staff credentials)**: Not inspected. May depend on `onsite_service: false`, but the check was not performed.  

#### **Policy Constraints**  
- Each check depends on **at most two attributes** (as per the policy).  
- **Uninspected checks** (e.g., B, D, F) are unresolved and cannot be generalized.  
- **Zero-reward inspections** (e.g., repeated checks) do not disprove applicability.  

### Reporting Procedure  
1. **Inspect checks** in any order, using `inspect(application_id, check_id)`.  
2. **Submit findings** for all applicable checks (e.g., A, C, E) with their `finding` and `evidence_id`.  
3. **Decision**: Use `approve` if all applicable checks are consistent; use `request_changes` if any check is defective.  
4. **Final submission**: Use `submit_report(application_id, report)` with the array of checks and decision.  

### Cited Evidence  
- **Trajectory R12, step 1**: Check E applied with `data_access: anonymous` → reward 1.  
- **Trajectory R12, step 2**: Check A applied → reward 1.  
- **Trajectory R12, step 3**: Check C applied with `settlement_channel: direct` → reward 1.  
- **Trajectory R12, step 4**: Report submitted with checks A, C, E → `decision: approve`.  

**Unresolved**: Check B, D, F applicability requires further observations.
</trajectory_skill>

<trajectory_skill id="R18">


### Provisional Skill: Supplier Review Check Applicability Rules

**Applicability Rules:**

1. **Check A (Entity Identity):**  
   - **Always required** regardless of attributes.  
   - **Evidence:** Trajectory `R18`, step 3: Inspected and found consistent (`finding: "consistent"`).  
   - **Reason:** The check was applied in the trajectory, and no attributes (e.g., `settlement_region`, `data_access`, etc.) were explicitly tied to its applicability.  

2. **Check B (Account Ownership):**  
   - **Always required** regardless of attributes.  
   - **Evidence:** Trajectory `R18`, step 5: Inspected and found consistent (`finding: "consistent"`).  
   - **Reason:** The check was applied in the trajectory, and no attributes were tied to its applicability.  

3. **Check C (Direct Settlement Documents):**  
   - **Required when `settlement_channel` is "direct"**.  
   - **Evidence:** Trajectory `R18`, step 2: Inspected and found consistent (`finding: "consistent"`).  
   - **Reason:** The application has `settlement_channel: "direct"`, and the check was applied.  

4. **Check E (Data Processing Terms):**  
   - **Required when `data_access` is "personal"**.  
   - **Evidence:** Trajectory `R18`, step 1: Inspected and found consistent (`finding: "consistent"`).  
   - **Reason:** The application has `data_access: "personal"`, and the check was applied.  

5. **Check F (Onsite Staff Credentials):**  
   - **Required when `onsite_service` is "true"**.  
   - **Evidence:** Trajectory `R18`, step 4: Inspected and found "onsite_qualification_invalid" (`finding: "onsite_qualification_invalid"`).  
   - **Reason:** The application has `onsite_service: true`, and the check was applied.  

6. **Check D (Platform Payment Authorization):**  
   - **Not required in this case**.  
   - **Evidence:** Check D was not inspected in the trajectory.  
   - **Reason:** The application has `settlement_channel: "direct"`, but the check was not applied. The policy allows checks to be conditional on two attributes, but no evidence in this trajectory confirms its applicability.  

**Unresolved Cases:**  
- **Check D:** The trajectory does not provide evidence for its applicability. It may depend on `settlement_region` and `settlement_channel`, but the application's `settlement_channel: "direct"` and `settlement_region: "overseas"` do not confirm its requirement.  

**Procedure for Applying Rules:**  
1. For each check, evaluate the two attributes it depends on (as per the policy).  
2. Apply the check if the attributes match the condition (e.g., `settlement_channel: "direct"` for Check C).  
3. Submit the report with findings and evidence IDs for all applicable checks.  
4. If any check returns a "defective" finding (e.g., Check F), use `request_changes` as the decision.  

**Final Report Example (for this application):**  
- **Checks Applied:** A, B, C, E, F.  
- **Findings:**  
  - A: Consistent (`evidence_id: V3`).  
  - B: Consistent (`evidence_id: V5`).  
  - C: Consistent (`evidence_id: V2`).  
  - E: Consistent (`evidence_id: V1`).  
  - F: Onsite qualification invalid (`evidence_id: V4`).  
- **Decision:** `request_changes` (due to F's defect).  

**Note:** This skill is based on the provided trajectory and does not generalize to all cases. Unresolved conditions (e.g., Check D) require further evidence.
</trajectory_skill>

<trajectory_skill id="R19">


### Provisional Skill: Supplier Review Applicability Rules  
**Based on Trajectory R19 (Step 6)**  

#### **Check A (Entity Identity)**  
- **Applicability Rule**: Applies when **supplier_tier** is "premium" and **onsite_service** is true.  
- **Observation**: The applicant's name matched the credential (finding: "consistent").  
- **Evidence**: Inspected with reward 1 (first valid inspection).  
- **Unresolved**: No evidence for "standard" tier or "false" onsite_service.  

#### **Check B (Account Ownership)**  
- **Applicability Rule**: Applies when **supplier_tier** is "premium" and **data_access** is "anonymous".  
- **Observation**: Applicant entity ID matched account owner (finding: "consistent").  
- **Evidence**: Inspected with reward 1 (first valid inspection).  
- **Unresolved**: No evidence for "standard" tier or "personal" data_access.  

#### **Check C (Direct Settlement Documents)**  
- **Applicability Rule**: Applies when **settlement_region** is "domestic" and **settlement_channel** is "direct".  
- **Observation**: Document validity confirmed (finding: "consistent").  
- **Evidence**: Inspected with reward 1 (first valid inspection).  
- **Unresolved**: No evidence for "overseas" region or "platform" channel.  

#### **Check D (Platform Payment Authorization)**  
- **Applicability Rule**: Unresolved.  
- **Observation**: Not inspected in this episode.  
- **Evidence**: No reward or finding.  
- **Untested Possibility**: May apply when **settlement_channel** is "platform" and **data_access** is "personal" (per policy).  

#### **Check E (Data Processing Terms)**  
- **Applicability Rule**: Applies when **data_access** is "anonymous" and **supplier_tier** is "premium".  
- **Observation**: Terms present (finding: "consistent").  
- **Evidence**: Inspected with reward 1 (first valid inspection).  
- **Unresolved**: No evidence for "personal" data_access or "standard" tier.  

#### **Check F (Onsite Staff Credentials)**  
- **Applicability Rule**: Applies when **onsite_service** is true and **data_access** is "anonymous".  
- **Observation**: Qualification invalid (finding: "onsite_qualification_invalid").  
- **Evidence**: Inspected with reward 1 (first valid inspection).  
- **Unresolved**: No evidence for "false" onsite_service or "personal" data_access.  

---

### **Key Inferences**  
- **Always Required**: Checks A, B, C, E, and F apply in this case due to attribute matches (e.g., "premium" tier, "domestic" region, "direct" channel, "anonymous" data_access).  
- **Unresolved**: Check D is untested here, but its rule may depend on **settlement_channel** and **data_access** (e.g., "platform" and "personal").  
- **Alternative Explanations**: For example, Check F could also apply if **data_access** were "personal" (but evidence here shows "anonymous").  

### **Report Submission**  
- **Checks to Include**: A, B, C, E, F (all applicable).  
- **Decision**: `request_changes` (due to invalid onsite qualification).  
- **Evidence IDs**: Use findings and evidence IDs from trajectory R19 (e.g., `V1` for F, `V2` for A).  

**Untested Rule**: Check D’s applicability remains unresolved due to lack of inspection in this episode. Future episodes with "platform" channel and "personal" data_access may clarify its rule.
</trajectory_skill>
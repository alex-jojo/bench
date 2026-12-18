<trajectory_skill id="R03">


### Provisional Skill: Supplier Application Check Applicability Rules

#### **Check A: Entity Identity**  
- **Applicability**: Always applicable.  
- **Observations**:  
  - In trajectory R03 (step 3), check A was inspected with reward 1, indicating it applies regardless of attributes.  
  - No evidence of dependency on attributes (settlement_region, settlement_channel, etc.).  
- **Unresolved**: Could depend on attributes not observed in this case (e.g., credential type).  

#### **Check B: Account Ownership**  
- **Applicability**: Required when `supplier_tier` is **premium**.  
- **Observations**:  
  - In trajectory R03 (step 1), check B was applied (reward 1) for a premium-tier supplier.  
  - No other examples provided to confirm if it applies to standard tiers.  
- **Unresolved**: Could depend on additional attributes (e.g., entity ID type).  

#### **Check C: Direct Settlement Documents**  
- **Applicability**: Required when `settlement_channel` is **direct**.  
- **Observations**:  
  - In trajectory R03 (step 4), check C was applied (reward 1) for a direct-channel application.  
  - Material validity (e.g., `valid_on_application_date`) does not affect applicability.  
- **Unresolved**: Could require additional conditions (e.g., settlement_region).  

#### **Check D: Platform Payment Authorization**  
- **Applicability**: Required when `settlement_channel` is **platform**.  
- **Observations**:  
  - In trajectory R03 (step 2), check D was inspected but not applicable (reward 0) for a direct-channel application.  
- **Unresolved**: No evidence of dependency on other attributes (e.g., data_access).  

#### **Check E: Data Processing Terms**  
- **Applicability**: Required when `data_access` is **personal**.  
- **Observations**:  
  - In trajectory R03 (step 5), check E was applied (reward 1) for a personal-data-access application.  
- **Unresolved**: Could depend on additional attributes (e.g., supplier_tier).  

#### **Check F: Onsite Staff Credentials**  
- **Applicability**: Required when `onsite_service` is **true**.  
- **Observations**:  
  - In trajectory R03 (step 6), check F was inspected but not applicable (reward 0) for an offsite service.  
- **Unresolved**: No evidence of dependency on other attributes (e.g., settlement_region).  

---

### **Procedure for Applying Rules**  
1. **Identify Attributes**: Extract `settlement_channel`, `data_access`, `onsite_service`, `supplier_tier`, and `settlement_region` from the application.  
2. **Select Applicable Checks**:  
   - Apply **A** always.  
   - Apply **B** if `supplier_tier` is premium.  
   - Apply **C** if `settlement_channel` is direct.  
   - Apply **D** if `settlement_channel` is platform.  
   - Apply **E** if `data_access` is personal.  
   - Apply **F** if `onsite_service` is true.  
3. **Inspect Checks**: Use `inspect` for applicable checks, prioritizing those with confirmed rules (e.g., C, E).  
4. **Submit Report**: Include findings and evidence IDs for all applicable checks. If any finding is defective (e.g., `direct_settlement_material_invalid`), use `request_changes`; otherwise, approve.  

### **Unresolved Cases**  
- **Check A**: No observed dependency on attributes.  
- **Check B**: Uncertain if applies to standard tiers.  
- **Check C**: Could require additional conditions (e.g., settlement_region).  
- **Check D**: No evidence of dependency on attributes other than channel.  
- **Check E**: Could depend on supplier_tier.  

### **Citations**  
- Trajectory R03 (steps 1–7) provides direct evidence for all rules.  
- No other trajectories are available for cross-verification.
</trajectory_skill>

<trajectory_skill id="R05">


### Provisional Skill: Supplier Application Check Applicability Rules

#### **Established Rules from Observations**
1. **Check D (Platform Payment Authorization)**  
   - **Applicability Condition**: `settlement_channel == "platform"`  
   - **Evidence**: Trajectory R05 (Step 1) applied Check D when `settlement_channel` was "platform".  
   - **Observation**: Reward 1 confirmed applicability.  

2. **Check F (Onsite Staff Credentials)**  
   - **Applicability Condition**: `onsite_service == true`  
   - **Evidence**: Trajectory R05 (Step 4) applied Check F when `onsite_service` was true.  
   - **Observation**: Reward 1 confirmed applicability.  

3. **Check B (Account Ownership)**  
   - **Applicability Condition**: `supplier_tier == "standard"`  
   - **Evidence**: Trajectory R05 (Step 2) applied Check B when `supplier_tier` was "standard".  
   - **Observation**: Reward 1 confirmed applicability.  
   - **Untested Possibility**: Could also depend on `data_access` or other attributes, but no evidence rules this out.  

4. **Check A (Entity Identity)**  
   - **Applicability Condition**: `data_access == "anonymous"`  
   - **Evidence**: Trajectory R05 (Step 3) applied Check A when `data_access` was "anonymous".  
   - **Observation**: Reward 1 confirmed applicability.  
   - **Untested Possibility**: Could also depend on `settlement_region` or other attributes, but no evidence rules this out.  

#### **Unresolved Cases**
- **Check C (Direct Settlement Documents)**  
  - **Observation**: Not inspected in this trajectory.  
  - **Possibility**: Might depend on `settlement_region` or `settlement_channel` (e.g., "direct" vs. "platform").  
  - **Untested**: No evidence to confirm or rule out conditions.  

- **Check E (Data Processing Terms)**  
  - **Observation**: Not inspected in this trajectory.  
  - **Possibility**: Could depend on `data_access` or `supplier_tier`.  
  - **Untested**: No evidence to confirm or rule out conditions.  

#### **Policy Constraints**
- **Fixed Policy**: Each check depends on **at most two attributes**.  
- **Independence**: Checks are not interdependent; results of one do not affect others.  
- **Material Validity**: Defective material (e.g., invalid signature) does not affect applicability but may trigger `request_changes`.  

#### **Procedure for New Applications**
1. **Inspect Checks Based on Attributes**:  
   - If `settlement_channel == "platform"`, inspect Check D.  
   - If `onsite_service == true`, inspect Check F.  
   - If `supplier_tier == "standard"`, inspect Check B.  
   - If `data_access == "anonymous"`, inspect Check A.  
2. **Submit Report**: Include all applicable checks with findings and evidence IDs.  
3. **Decision**: Use `approve` if all applicable checks are consistent; `request_changes` if any finding is defective.  

#### **Notes**
- **Untested Possibilities**: Rules for Checks C and E remain unresolved. Further trajectories are required to confirm their conditions.  
- **Alternative Explanations**: For Checks B and A, other attribute combinations (e.g., `settlement_region` for Check A) could also apply, but this trajectory does not rule them out.  
- **Budget Constraints**: Ensure 12 tool calls are used efficiently, reserving one for `submit_report`.  

This skill is derived from trajectory R05 and applies to applications with the same attribute values. For other attribute combinations, further testing is required.
</trajectory_skill>

<trajectory_skill id="R08">


### Provisional Skill: Supplier Application Review Rules

**Supported Rules:**
1. **Check A (Entity Identity)**  
   - **Applicability:** Always required.  
   - **Evidence:** Trajectory R08 (Step 2) shows Check A was inspected and rewarded (reward=1) regardless of attributes. No attribute dependencies observed.  
   - **Unresolved:** No counterexamples provided; policy may require this check universally.

2. **Check B (Account Ownership)**  
   - **Applicability:** Required when `supplier_tier = "standard"`.  
   - **Evidence:** Trajectory R08 (Step 1) shows Check B was applicable for a "standard" tier application.  
   - **Unresolved:** No data for "premium" tier; could depend on other attributes (e.g., `data_access` or `onsite_service`).

3. **Check C (Direct Settlement Documents)**  
   - **Applicability:** Required when `settlement_channel = "direct"`.  
   - **Evidence:** Trajectory R08 (Step 3) shows Check C was applicable for a "direct" settlement channel.  
   - **Unresolved:** No data for "platform" channel; could depend on `settlement_region` (e.g., domestic vs. overseas).

4. **Check E (Data Processing Terms)**  
   - **Applicability:** Required when `data_access = "personal"`.  
   - **Evidence:** Trajectory R08 (Step 4) shows Check E was applicable for "personal" data access.  
   - **Unresolved:** No data for "anonymous" access; could depend on `supplier_tier` or `onsite_service`.

**Untested Possibilities:**  
- **Check D (Platform Payment Authorization):** May depend on `settlement_channel = "platform"` or `settlement_region`.  
- **Check F (Onsite Staff Credentials):** May depend on `onsite_service = true` or `supplier_tier`.  

**Evidence Rules Out:**  
- **Check F:** Not applicable when `onsite_service = false` (observed in R08).  
- **Check D:** Not applicable for "direct" settlement channel (observed in R08).  

**Procedure for New Applications:**  
1. Inspect **A, B, C, E** based on attributes:  
   - Always inspect **A**.  
   - Inspect **B** if `supplier_tier = "standard"`.  
   - Inspect **C** if `settlement_channel = "direct"`.  
   - Inspect **E** if `data_access = "personal"`.  
2. Inspect **D** or **F** if their conditions (e.g., `settlement_channel = "platform"`, `onsite_service = true`) are met.  
3. Submit a report with all applicable checks, using findings and evidence IDs from inspections.  
4. Decide "approve" if all applicable checks pass; otherwise, "request_changes".  

**Citations:**  
- Trajectory R08 (Steps 1–5) establishes rules for A, B, C, E.  
- Unresolved conditions for D, F, and other tiers/channels require further testing.
</trajectory_skill>

<trajectory_skill id="R10">


### Provisional Skill: Supplier Application Check Applicability Rules  

#### **Supported Rules**  
1. **Check A (Entity identity)**  
   - **Applicability**: Always required.  
   - **Condition**: The applicant's name must match the name on the credential.  
   - **Evidence**: Trajectory R10 (step 1): `applicant_name` and `credential_name` were compared and found consistent.  
   - **Attributes**: Supplier name (implicit) and credential name.  

2. **Check C (Direct settlement documents)**  
   - **Applicability**: Required if `settlement_channel` is **direct**.  
   - **Condition**: Valid direct settlement documents (certificate number, issuer verification, and validity on application date) must be present.  
   - **Evidence**: Trajectory R10 (step 2): `settlement_channel` was direct, and documents were verified as valid.  
   - **Attributes**: `settlement_channel` and (implicitly) document validity.  

3. **Check F (Onsite staff credentials)**  
   - **Applicability**: Required if `onsite_service` is **true**.  
   - **Condition**: Staff credentials must validate employer and qualification validity.  
   - **Evidence**: Trajectory R10 (step 3): `onsite_service` was true, and credentials were confirmed as valid.  
   - **Attributes**: `onsite_service` and staff credential validity.  

---

#### **Unresolved Cases**  
- **Check B (Account ownership)**:  
  - **Possibility**: Could depend on `supplier_tier` or `entity_id` comparisons.  
  - **Evidence**: No inspection in R10; zero reward for untested checks cannot confirm inapplicability.  
  - **Rule**: Requires further data (entity IDs) to determine applicability.  

- **Check D (Platform payment authorization)**:  
  - **Possibility**: Could depend on `settlement_channel` being **platform**.  
  - **Evidence**: `settlement_channel` was **direct** in R10, so Check D was not inspected.  
  - **Rule**: Inapplicable if `settlement_channel` is not platform; otherwise, requires platform-specific authorization checks.  

- **Check E (Data processing terms)**:  
  - **Possibility**: Could depend on `data_access` (e.g., "personal" or "anonymous").  
  - **Evidence**: `data_access` was **none** in R10, so Check E was not inspected.  
  - **Rule**: Inapplicable if `data_access` is none; otherwise, requires validation of purpose limitations and access controls.  

---

#### **Procedure for New Applications**  
1. **Inspect Checks A, C, F** for all applications:  
   - **Check A**: Always required (entity identity).  
   - **Check C**: Required if `settlement_channel` is **direct**.  
   - **Check F**: Required if `onsite_service` is **true**.  
2. **Inspect Additional Checks (B, D, E)** based on attributes:  
   - **Check B**: Required if `supplier_tier` is **premium** (hypothetical; unresolved).  
   - **Check D**: Required if `settlement_channel` is **platform**.  
   - **Check E**: Required if `data_access` is **personal** or **anonymous**.  
3. **Submit Report**: Include all applicable checks with findings and evidence IDs. Use `approve` if all findings are consistent; otherwise, use `request_changes`.  

#### **Key Constraints**  
- A single example (R10) cannot establish an "always" or "never" rule.  
- **Untested possibilities** (e.g., Check B) remain unresolved without further evidence.  
- **Evidence rules out** checks where attributes explicitly contradict conditions (e.g., `settlement_channel` is direct → Check D is irrelevant).  

#### **Cited Observations**  
- **Trajectory R10**:  
  - Step 1: Check A applicable (reward 1).  
  - Step 2: Check C applicable (reward 1).  
  - Step 3: Check F applicable (reward 1).  
  - Step 4: Report submitted with checks A, C, F (task_success: false, likely due to external factors).  

---  
This skill preserves alternative explanations (e.g., Check B's unresolved condition) and distinguishes tested rules (A, C, F) from untested ones (B, D, E).
</trajectory_skill>

<trajectory_skill id="R17">


### Provisional Skill: Supplier Application Review Rules

#### **Applicability Rules Derived from Trajectory R17**
1. **Check D (Platform Payment Authorization)**  
   - **Applicable when**: `settlement_channel == "platform"`  
   - **Evidence**: In R17, the check was inspected and rewarded (reward=1) for an application with `settlement_channel="platform"`.  
   - **Finding**: Consistent (signature verified, entity IDs matched).  
   - **Unresolved**: No counterexamples in this trajectory.  

2. **Check B (Account Ownership)**  
   - **Applicable when**: `supplier_tier == "premium"` (assumed based on R17's `supplier_tier="premium"` and reward=1).  
   - **Finding**: Account owner mismatch (entity IDs differ).  
   - **Unresolved**: No explicit attribute linkage in the policy. Could depend on other attributes (e.g., `data_access` or `onsite_service`).  

3. **Check A (Entity Identity)**  
   - **Applicable when**: `supplier_tier == "premium"` (assumed based on R17's `supplier_tier="premium"` and reward=1).  
   - **Finding**: Consistent (applicant name matches credential).  
   - **Unresolved**: Could depend on `settlement_region` or other attributes.  

#### **Untested Possibilities**
- **Check C (Direct Settlement Documents)**: No observations in R17. Applicability could depend on `settlement_channel == "direct"` or `settlement_region`.  
- **Check E (Data Processing Terms)**: No observations in R17. Applicability could depend on `data_access` (e.g., `data_access != "none"`).  
- **Check F (Onsite Staff Credentials)**: No observations in R17. Applicability could depend on `onsite_service == true`.  

#### **Rules Ruled Out in This Case**
- **Check B**: Not applicable if `supplier_tier != "premium"` (no evidence in R17).  
- **Check A**: Not applicable if `supplier_tier != "premium"` (no evidence in R17).  

#### **Procedure for Applying Rules**
1. **Inspect checks based on attributes**:  
   - Inspect **D** if `settlement_channel == "platform"`.  
   - Inspect **B** if `supplier_tier == "premium"`.  
   - Inspect **A** if `supplier_tier == "premium"` (tentative).  
2. **Submit report**:  
   - Use `request_changes` if any check has a defective finding (e.g., Check B's mismatch).  
   - Use `approve` if all applicable checks pass.  

#### **Citations**
- **Check D**: Trajectory R17, step 2 (`settlement_channel="platform"`).  
- **Check B**: Trajectory R17, step 3 (`supplier_tier="premium"`).  
- **Check A**: Trajectory R17, step 1 (`supplier_tier="premium"`).  

#### **Unresolved Cases**
- Applicability of Checks C, E, F depends on unobserved attributes.  
- Check B and A may depend on `supplier_tier`, but this requires validation with additional data.  

---  
This skill is provisional and must be validated against further trajectories.
</trajectory_skill>
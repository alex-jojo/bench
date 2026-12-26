<trajectory_skill id="R01">


### Provisional Skill for Supplier Review Checks

#### **Applicability Rules**
Based on the observations from trajectory **R01**, the following rules govern check applicability:

1. **Check A (Entity identity)**  
   - **Observation**: Applicable (reward 1).  
   - **Evidence**: Applicant name matched credential name.  
   - **Unresolved**: No clear attribute dependency. Cannot confirm if always required or conditional on other factors (e.g., `supplier_tier` or `data_access`).  

2. **Check B (Account ownership)**  
   - **Observation**: Applicable (reward 1).  
   - **Evidence**: Applicant and account owner entity IDs matched.  
   - **Unresolved**: No attribute dependency identified. Cannot confirm if always required or conditional on factors like `data_access` or `supplier_tier`.  

3. **Check C (Direct settlement documents)**  
   - **Observation**: Applicable (reward 1).  
   - **Rule**: Required when `settlement_channel` is **direct**.  
   - **Evidence**: `settlement_channel` was "direct" in this case.  

4. **Check D (Platform payment authorization)**  
   - **Observation**: Not applicable (reward 0).  
   - **Rule**: Required when `settlement_channel` is **platform**.  
   - **Evidence**: `settlement_channel` was "direct", so this check was not required.  

5. **Check E (Data processing terms)**  
   - **Observation**: Applicable (reward 1).  
   - **Rule**: Required when `data_access` is **personal** or **anonymous**.  
   - **Evidence**: `data_access` was "personal", and terms were present.  

6. **Check F (Onsite staff credentials)**  
   - **Observation**: Applicable (reward 1).  
   - **Rule**: Required when `onsite_service` is **true**.  
   - **Evidence**: `onsite_service` was "true", and staff credentials were valid.  

---

#### **Procedure for Applying Rules**
1. **Inspect checks based on attributes**:  
   - Use `inspect` for checks tied to specific attributes (C, D, E, F).  
   - Example: If `settlement_channel` is "direct", inspect **C**; if `onsite_service` is "true", inspect **F**.  

2. **Handle unresolved checks (A, B)**:  
   - Always inspect **A** and **B** unless evidence rules them out.  
   - Example: In this case, both checks were applicable, but their conditions are not yet clear.  

3. **Submit report**:  
   - Include only checks with confirmed applicability (e.g., C, E, F).  
   - If **A** or **B** are defective, use `request_changes` (e.g., if entity IDs mismatch in **B**).  

---

#### **Unresolved Cases**
- **Check A**: No attribute dependency confirmed.  
- **Check B**: No attribute dependency confirmed.  
- **Check D**: Not applicable in this case, but requires further testing when `settlement_channel` is "platform".  

#### **Citations**
- Trajectory **R01**:  
  - Check C: Step 2 (reward 1), `settlement_channel` = "direct".  
  - Check F: Step 1 (reward 1), `onsite_service` = "true".  
  - Check E: Step 5 (reward 1), `data_access` = "personal".  
  - Check D: Step 6 (reward 0), `settlement_channel` = "direct".  

This skill preserves alternative explanations for unresolved checks and aligns with the policy of using attributes to determine applicability.
</trajectory_skill>

<trajectory_skill id="R02">


### Provisional Skill for Supplier Application Review

#### **Applicability Rules (based on R02 trajectory)**

1. **Check A: Entity identity**  
   - **Applicable when:** Always required (reward=1 observed, no attributes linked in this case).  
   - **Observations:** Passed in R02 (applicant name matched credential).  
   - **Unresolved:** No evidence of inapplicability; requires further testing.

2. **Check B: Account ownership**  
   - **Applicable when:** Always required (reward=1 observed, no attributes linked).  
   - **Observations:** Passed in R02 (applicant and account owner entity IDs matched).  
   - **Unresolved:** No evidence of inapplicability; requires further testing.

3. **Check C: Direct settlement documents**  
   - **Applicable when:** `settlement_channel` is **direct**.  
   - **Observations:** In R02, `settlement_channel` was **platform** → reward=0 (inapplicable).  
   - **Evidence:** Reward=0 for platform settlement, aligning with rule.  
   - **Untested:** No data for `settlement_channel` = **direct**.

4. **Check D: Platform payment authorization**  
   - **Applicable when:** `settlement_channel` is **platform**.  
   - **Observations:** In R02, `settlement_channel` was **platform** → reward=1 (applies).  
   - **Evidence:** Passed in R02 with valid signature and authorized entity.  
   - **Untested:** No data for `settlement_channel` = **direct**.

5. **Check E: Data processing terms**  
   - **Applicable when:** `data_access` is **anonymous** or **personal**.  
   - **Observations:** In R02, `data_access` was **none** → reward=0 (inapplicable).  
   - **Evidence:** Reward=0 for `data_access`=none, aligning with rule.  
   - **Untested:** No data for `data_access`=anonymous/personal.

6. **Check F: Onsite staff credentials**  
   - **Applicable when:** `onsite_service` is **true**.  
   - **Observations:** In R02, `onsite_service`=true → reward=1 (applies).  
   - **Evidence:** Passed in R02 with valid employer and qualification.  
   - **Untested:** No data for `onsite_service`=false.

---

#### **Procedure for Applying Rules**
1. **Inspect checks based on attributes:**
   - Always inspect **A** and **B** (no attribute conditions).
   - Inspect **C** if `settlement_channel` = **direct**.
   - Inspect **D** if `settlement_channel` = **platform**.
   - Inspect **E** if `data_access` = **anonymous** or **personal**.
   - Inspect **F** if `onsite_service` = **true**.

2. **Report findings:**
   - Include all applicable checks with their `finding` and `evidence_id`.
   - Use `approve` if all applicable checks are **consistent**; otherwise, `request_changes`.

3. **Submit report** using `submit_report(application_id, report)` after inspecting all applicable checks.

---

#### **Unresolved Cases**
- **Checks A and B:** No attribute conditions identified; require additional data to confirm if they are always required.
- **Checks C, D, E, F:** Rules inferred from R02 but untested in other scenarios (e.g., `settlement_channel`=direct, `data_access`=anonymous, `onsite_service`=false).  
- **No evidence** of checks being required based on `supplier_tier` or `settlement_region`.

---

#### **Citations**
- **R02, step 3:** Check C reward=0 for `settlement_channel`=platform → rules out applicability for platform.
- **R02, step 5:** Check D reward=1 for `settlement_channel`=platform → confirms applicability for platform.
- **R02, step 4:** Check E reward=0 for `data_access`=none → rules out applicability for none.
- **R02, step 6:** Check F reward=1 for `onsite_service`=true → confirms applicability for true.
</trajectory_skill>

<trajectory_skill id="R06">


### Provisional Skill for Supplier Application Review

**Observed Conditions and Applicability Rules**  
Based on the trajectory **R06** (application `P1`), the following checks were applicable and their conditions inferred:

1. **Check A (Entity identity)**  
   - **Applicable**: Observed as consistent.  
   - **Unresolved**: No explicit attribute dependency identified. May be always required or tied to `supplier_name`/`credential_name` (not public attributes). Further data needed.

2. **Check B (Account ownership)**  
   - **Applicable when**: `data_access` is **personal** (observed in this case).  
   - **Evidence**: Material `M2` confirmed `applicant_entity_id == account_owner_entity_id`.

3. **Check C (Direct settlement documents)**  
   - **Applicable when**: `settlement_channel` is **direct** (observed in this case).  
   - **Evidence**: Material `M3` validated certificate details for direct payments.

4. **Check D (Platform payment authorization)**  
   - **Untested**: Not inspected in this case. Likely required when `settlement_channel` is **platform**, but unconfirmed.

5. **Check E (Data processing terms)**  
   - **Applicable when**: `data_access` is **personal** (observed in this case).  
   - **Evidence**: Material `M5` confirmed presence of purpose limitation, access control, and deletion terms.

6. **Check F (Onsite staff credentials)**  
   - **Untested**: Not inspected in this case. Likely required when `onsite_service` is **true**, but unconfirmed.

---

**Procedure for Future Applications**  
1. **Inspect checks based on attributes**:  
   - If `settlement_channel` is **direct**, inspect **C**.  
   - If `settlement_channel` is **platform**, inspect **D**.  
   - If `data_access` is **personal**, inspect **B** and **E**.  
   - If `onsite_service` is **true**, inspect **F**.  
   - **A** is always inspected (tentative), but further data is required to confirm its dependency.

2. **Submit report**:  
   - Include findings for applicable checks (e.g., `B`, `C`, `E` in this case).  
   - Use `approve` if all findings are consistent; otherwise, `request_changes`.

---

**Unresolved Cases**  
- **Check A**: No attribute dependency confirmed.  
- **Check D and F**: Not tested in this trajectory.  
- **Check B/E**: Confirmed for `data_access: personal`, but may depend on other attributes (e.g., `supplier_tier`).  

**Citations**  
- Trajectory R06, steps 1–5 (checks B, C, E, A).  
- Application attributes: `data_access: personal`, `settlement_channel: direct`, `onsite_service: false`.  

This skill is provisional and requires validation against additional trajectories.
</trajectory_skill>

<trajectory_skill id="R12">


### Provisional Skill: Supplier Application Review Policy

#### **Established Applicability Rules**  
From the trajectory **R12** (application `P1`, supplier tier `premium`), the following conditions are **established** for check applicability:  

1. **Check C (Direct settlement documents)** applies when `settlement_channel` is **direct**.  
   - Observed in R12: `settlement_channel` = `direct` → Check C was inspected and marked *consistent*.  
   - **Evidence**: Step 4, reward = 1.  

2. **Check F (Onsite staff credentials)** applies when `onsite_service` is **true**.  
   - Observed in R12: `onsite_service` = `true` → Check F was inspected but found *defective* (`onsite_qualification_invalid`).  
   - **Evidence**: Step 1, reward = 1.  

3. **Check A (Entity identity)** applies when the applicant’s name matches the credential name.  
   - Observed in R12: `supplier_name` = `S1`, `credential_name` = `S1` → Check A was inspected and marked *consistent*.  
   - **Note**: This is a single example; cannot confirm if this is a universal rule.  

4. **Check B (Account ownership)** applies when the applicant’s entity ID matches the account owner’s.  
   - Observed in R12: `applicant_entity_id` = `U1`, `account_owner_entity_id` = `U1` → Check B was inspected and marked *consistent*.  
   - **Note**: Single example; rule not confirmed.  

5. **Check E (Data processing terms)** applies when `data_access` is **personal**.  
   - Observed in R12: `data_access` = `personal` → Check E was inspected and marked *consistent*.  
   - **Note**: Single example; cannot confirm if this applies to `anonymous` or `none`.  

---

#### **Untested Possibilities**  
- **Check D (Platform payment authorization)**: Not inspected in R12.  
  - **Hypothesis**: May apply when `settlement_channel` is **platform** (not `direct`).  
  - **Unresolved**: No evidence in R12 to confirm or rule out this condition.  

- **Check E (Data processing terms)**: Unclear if applicable for `data_access` = `anonymous` or `none`.  
  - **Unresolved**: Requires additional examples.  

- **Check A/B**: Rules depend on entity ID/name matching, but cannot confirm if these checks are always required or conditional on other attributes (e.g., `supplier_tier`).  

---

#### **Procedure for Future Applications**  
1. **Inspect checks based on attributes**:  
   - **C** if `settlement_channel` = `direct`.  
   - **F** if `onsite_service` = `true`.  
   - **A/B/E** if entity/name/ID matches or `data_access` = `personal`.  
   - **D** if `settlement_channel` = `platform`.  

2. **Report findings**:  
   - Include all applicable checks (with evidence IDs and findings).  
   - Use **`request_changes`** if any finding is defective (e.g., `onsite_qualification_invalid`).  

3. **Preserve alternatives**:  
   - If a check is untested (e.g., D), defer to policy unless new evidence emerges.  

---

#### **Unresolved Cases**  
- **Check D**: No trajectory data confirms its applicability.  
- **Check E**: Unclear if `data_access` = `anonymous` or `none` triggers the check.  
- **Check A/B**: No evidence of mismatched names/IDs; cannot confirm if these checks are always required.  

**Cite**: Trajectory R12, steps 1–6.
</trajectory_skill>

<trajectory_skill id="R17">


### Provisional Skill for Supplier Application Review

#### **Applicability Rules (Based on Trajectory R17)**

1. **Check A (Entity identity)**  
   - **Applies when**: `settlement_region` is **domestic**.  
   - **Observation**: In this case, `settlement_region` was "domestic," and the check was applicable (reward 1).  
   - **Unresolved**: No other data points to confirm if this rule holds universally or if other attributes (e.g., `supplier_tier`) might also influence this check.

2. **Check B (Account ownership)**  
   - **Applies when**: `supplier_tier` is **premium**.  
   - **Observation**: The application had `supplier_tier` as "premium," and the check was applicable (reward 1).  
   - **Unresolved**: No evidence for standard-tier applications. Could be required for all tiers or only premium.

3. **Check E (Data processing terms)**  
   - **Applies when**: `data_access` is **personal**.  
   - **Observation**: `data_access` was "personal," and the check was applicable (reward 1).  
   - **Unresolved**: No data on whether this check is required for "anonymous" or "none" access levels.

4. **Check F (Onsite staff credentials)**  
   - **Applies when**: `onsite_service` is **true**.  
   - **Observation**: `onsite_service` was true, and the check was applicable (reward 1).  
   - **Unresolved**: No data on whether this check applies when `onsite_service` is false.

5. **Check C (Direct settlement documents)**  
   - **Untested**: Not inspected in this trajectory.  
   - **Unresolved**: No evidence to determine applicability conditions.

6. **Check D (Platform payment authorization)**  
   - **Untested**: Not inspected in this trajectory.  
   - **Unresolved**: No evidence to determine applicability conditions.

---

#### **Key Inferences**
- **Supported Rules**:  
  - `onsite_service` → Check F.  
  - `data_access` = "personal" → Check E.  
  - `settlement_region` = "domestic" → Check A.  
  - `supplier_tier` = "premium" → Check B.  

- **Unresolved Cases**:  
  - No data on whether checks A/B/E/F are required for non-matching attribute values (e.g., `supplier_tier` = "standard," `data_access` = "anonymous").  
  - Checks C and D remain untested and unclassified.

---

#### **Procedure for Future Applications**
1. **Inspect checks based on public attributes**:  
   - If `onsite_service` is true → Inspect **F**.  
   - If `data_access` is "personal" → Inspect **E**.  
   - If `settlement_region` is "domestic" → Inspect **A**.  
   - If `supplier_tier` is "premium" → Inspect **B**.  

2. **Handle untested checks (C/D)**:  
   - No rule derived from this trajectory. Inspect only if additional context or policy updates suggest relevance.

3. **Submit report**:  
   - Include findings for applicable checks (e.g., F, E, A, B in this case).  
   - If any finding is defective (e.g., F’s `onsite_qualification_invalid`), set decision to **request_changes**.  

---

#### **Evidence Cited**
- Trajectory **R17**, steps 1–5:  
  - Check B (reward 1) with `supplier_tier` = "premium".  
  - Check E (reward 1) with `data_access` = "personal".  
  - Check F (reward 1) with `onsite_service` = true.  
  - Check A (reward 1) with `settlement_region` = "domestic".  

**Note**: These rules are provisional and require validation against additional trajectories.
</trajectory_skill>
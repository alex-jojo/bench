<trajectory_skill id="R01">


### Provisional Skill for Supplier Review Checks

#### Confirmed Rule
**Check D (Platform payment authorization)** applies **only when** `settlement_channel` is **"platform"**.  
- **Evidence**: In trajectory **R01**, when `settlement_channel` was **"direct"**, inspection of Check D returned **reward 0**, indicating inapplicability. This aligns with the check's name, which targets platform-specific authorization.

---

#### Unresolved Conditions (Based on Limited Data)
For the remaining checks (A–C, E–F), **no definitive rules** can be inferred from the single trajectory **R01**. However, observations and plausible inferences are noted below:

1. **Check A (Entity identity)**  
   - **Applied** in **R01** (reward 1).  
   - **Possible conditions**: No attributes clearly link to this check in the example. Could be **always required** or tied to `supplier_tier` (e.g., "premium") or `settlement_region` ("domestic").  
   - **Unresolved**: Requires more data to confirm dependency on attributes.

2. **Check B (Account ownership)**  
   - **Applied** in **R01** (reward 1).  
   - **Possible conditions**: May be **always required** or linked to `data_access` (e.g., "none" in R01).  
   - **Unresolved**: No attributes definitively rule out applicability.

3. **Check C (Direct settlement documents)**  
   - **Not inspected** in **R01**.  
   - **Possible conditions**: Might apply when `settlement_channel` is **"direct"** and `settlement_region` is **"domestic"** (as in R01).  
   - **Unresolved**: No evidence to confirm or refute this hypothesis.

4. **Check E (Data processing terms)**  
   - **Not inspected** in **R01**.  
   - **Possible conditions**: Likely required when `data_access` is **"personal"** or **"anonymous"** (since "none" in R01 may exempt it).  
   - **Unresolved**: No direct evidence from this trajectory.

5. **Check F (Onsite staff credentials)**  
   - **Not inspected** in **R01**.  
   - **Possible conditions**: Might apply when `onsite_service` is **true** (contrary to R01, where it was **false**).  
   - **Unresolved**: No data to confirm or deny.

---

#### Procedure for Applying Rules
1. **Check D**: Inspect only if `settlement_channel` is **"platform"**.  
2. **Other Checks (A–C, E–F)**:  
   - Inspect all checks **unless** specific attributes (e.g., `data_access` = "none", `onsite_service` = false) **explicitly rule them out** based on further evidence.  
   - **Do not assume** applicability from check names alone (e.g., Check A may not depend on `supplier_name`).  

#### Reporting
- Include **only** checks with confirmed applicability (e.g., Check D in platform cases).  
- For unresolved checks, **inspect them** to gather evidence but **do not assume** their applicability.  
- Use **request_changes** if any inspected check has a **defective finding** (e.g., inconsistent data).  

#### Limitations
- **Single-trajectory bias**: Rules derived from **R01** may not generalize.  
- **Unconfirmed dependencies**: For checks A–C, E–F, further data is required to establish attribute-based conditions.  

**Cited Trajectory**: R01 (steps 1–3).
</trajectory_skill>

<trajectory_skill id="R02">


### Provisional Skill: Supplier Application Review Policy

#### **Applicability Rules**
Based on the trajectory **R02**, the following rules are inferred for each check:

1. **Check A (Entity identity)**  
   - **Applicable always** (reward = 1).  
   - **Observation**: Applied regardless of other attributes (e.g., `supplier_tier` = "standard", `data_access` = "anonymous").  
   - **Unresolved**: No evidence of inapplicability (single example).

2. **Check B (Account ownership)**  
   - **Applicable always** (reward = 1).  
   - **Observation**: Applied even with a mismatch (`account_owner_entity_id` ≠ `applicant_entity_id`).  
   - **Unresolved**: No evidence of inapplicability (single example).

3. **Check C (Direct settlement documents)**  
   - **Applicable only if** `settlement_channel` = **direct** (reward = 0 in this case, where `settlement_channel` = "platform").  
   - **Observation**: Not required for platform settlements.  
   - **Unresolved**: No other examples to confirm this rule.

4. **Check D (Platform payment authorization)**  
   - **Applicable only if** `settlement_channel` = **platform** (reward = 1).  
   - **Observation**: Required for platform settlements (e.g., `settlement_channel` = "platform").  

5. **Check E (Data processing terms)**  
   - **Applicable if** `data_access` is **not "none"** (reward = 1, `data_access` = "anonymous").  
   - **Observation**: Required for anonymous or personal data access.  

6. **Check F (Onsite staff credentials)**  
   - **Applicable only if** `onsite_service` = **true** (reward = 0 in this case, where `onsite_service` = "false").  
   - **Observation**: Not required for offsite services.  

---

#### **Procedure for Applying Rules**
1. **Inspect checks based on attributes**:  
   - **Always inspect**: A, B (no attribute dependencies).  
   - **Conditional checks**:  
     - C if `settlement_channel` = "direct".  
     - D if `settlement_channel` = "platform".  
     - E if `data_access` ≠ "none".  
     - F if `onsite_service` = "true".  

2. **Report only applicable checks**:  
   - Include findings and evidence IDs from valid inspections (e.g., `evidence_id` = "V1" for E).  
   - Exclude checks with reward = 0 (e.g., F in this case, though the report in R02 included it—this may indicate an inconsistency in the data).  

3. **Decision**:  
   - Use `request_changes` if any applicable check has a defective finding (e.g., B in R02 had "account_owner_mismatch").  
   - Use `approve` if all applicable checks are "consistent".  

---

#### **Unresolved Cases**
- **Check B and A**: No evidence of inapplicability (single example).  
- **Check C and F**: Only one example; need more data to confirm rules.  
- **Check F in R02**: Report included it despite reward = 0—conflict with policy (report should include only applicable checks).  

---

#### **Citations**
- **Trajectory R02**:  
  - Step 1 (E): `data_access` = "anonymous" → reward = 1.  
  - Step 2 (F): `onsite_service` = "false" → reward = 0.  
  - Step 5 (B): `account_owner_entity_id` ≠ `applicant_entity_id` → reward = 1.  
  - Step 4 (D): `settlement_channel` = "platform" → reward = 1.  
  - Step 6 (C): `settlement_channel` = "platform" → reward = 0.  

--- 

**Note**: This skill is provisional and requires validation with additional examples to confirm rules for checks B, A, C, and F.
</trajectory_skill>

<trajectory_skill id="R03">


### Provisional Skill for Supplier Application Review

#### **Established Applicability Rules (Based on Trajectory R03)**
1. **Check A (Entity Identity)**  
   - **Applies** when the applicant's name matches the credential name.  
   - Observed in this case: `applicant_name == credential_name` ("S1" == "S1").  
   - **No attributes explicitly tied** to this check in the current data.  

2. **Check B (Account Ownership)**  
   - **Applies** when the applicant's entity ID matches the account owner's entity ID.  
   - Observed in this case: `applicant_entity_id == account_owner_entity_id` ("U1" == "U1").  
   - **No attributes explicitly tied** to this check in the current data.  

3. **Check C (Direct Settlement Documents)**  
   - **Does not apply** when `settlement_region == "domestic"` and `settlement_channel == "direct"`.  
   - Observed reward: `0` for this combination.  

---

#### **Untested Possibilities**
- **Check C** may apply under other combinations, such as:  
  - `settlement_region == "overseas"` and `settlement_channel == "direct"`.  
  - `settlement_channel == "platform"` (not tested in this trajectory).  

- **Checks D–F** remain untested in this trajectory. Their conditions are unknown.  

---

#### **Policy Constraints**
- Each check depends on **at most two attributes** from the set:  
  `settlement_region`, `settlement_channel`, `data_access`, `onsite_service`, `supplier_tier`.  
- No evidence here links checks A/B to any attributes (e.g., `data_access` or `supplier_tier`).  
- **No always/never rules** can be inferred from a single example.  

---

#### **Procedure for New Applications**
1. **Inspect checks A and B** for all applications (no attributes tied to them in this data).  
2. **Inspect check C** only if:  
   - `settlement_channel == "direct"` **and** `settlement_region != "domestic"` (tentative hypothesis).  
3. **Skip checks D–F** unless additional attributes (e.g., `data_access == "personal"`, `onsite_service == true`) are present.  
4. **Submit a report** with findings from applicable checks. If any finding is defective (e.g., inconsistent names), use `request_changes`.  

---

#### **Citations**
- Trajectory R03, steps 1–3:  
  - Check A: reward `1` (applies).  
  - Check B: reward `1` (applies).  
  - Check C: reward `0` (does not apply).  

No further evidence is available to refine these rules.
</trajectory_skill>

<trajectory_skill id="R04">


### Provisional Skill for Supplier Review

#### **Applicability Rules**
Based on the trajectory **R04**, the following checks are inferred to apply under the observed conditions. Each rule depends on **at most two attributes** from the public application profile.

| **Check** | **Applicability Condition** | **Evidence** |
|----------|-----------------------------|--------------|
| **A (Entity identity)** | `supplier_tier == "premium"` | Reward `1` for this check in the trajectory. No other attributes tested. **Unresolved**: Does this apply to `standard` tier? |
| **B (Account ownership)** | `supplier_tier == "premium"` | Reward `1` for this check. **Unresolved**: Does this apply to `standard` tier? |
| **C (Direct settlement documents)** | `settlement_channel == "direct"` | Reward `1` in this case. **Confirmed**: This check applies when the settlement channel is direct. |
| **D (Platform payment authorization)** | `settlement_channel == "platform"` | Reward `0` in this case (channel is `direct`). **Confirmed**: This check is inapplicable for direct settlements. |
| **E (Data processing terms)** | `data_access == "personal"` | Reward `1` in this case. **Confirmed**: This check applies when personal data access is required. |
| **F (Onsite staff credentials)** | `onsite_service == true` | Reward `0` in this case (service is offsite). **Confirmed**: This check is inapplicable for offsite services. |

---

#### **Procedure for Applying Rules**
1. **Identify Application Attributes**: Extract `settlement_region`, `settlement_channel`, `data_access`, `onsite_service`, and `supplier_tier` from the application profile.
2. **Determine Applicable Checks**:
   - **Always Required**:
     - **C** if `settlement_channel == "direct"`.
     - **E** if `data_access == "personal"`.
     - **F** if `onsite_service == true`.
   - **Conditional on Tier**:
     - **A** and **B** if `supplier_tier == "premium"` (untested for `standard`).
   - **Excluded**:
     - **D** if `settlement_channel != "platform"`.
3. **Inspect and Report**:
   - Use `inspect` for each applicable check.
   - Submit a report with findings and evidence IDs for all applicable checks.
   - **Decision**: Use `approve` if all findings are consistent; use `request_changes` if any finding is defective.

---

#### **Unresolved Cases**
- **A and B**: No evidence for `supplier_tier == "standard"`. Could these checks apply to standard-tier suppliers?
- **A and B**: No evidence for other combinations of attributes (e.g., `data_access` or `onsite_service`).

---

#### **Example Application (R04)**
- **Attributes**: `supplier_tier == "premium"`, `settlement_channel == "direct"`, `data_access == "personal"`, `onsite_service == false`.
- **Applicable Checks**: A, B, C, E.
- **Inapplicable Checks**: D (channel is direct), F (service is offsite).
- **Report**: Include checks A, B, C, E with findings and evidence IDs. Decision: `approve` if all findings are consistent.

---

#### **Notes**
- **No assumptions** about untested conditions (e.g., `supplier_tier == "standard"`).
- **Material validity** (e.g., defective documents) is separate from applicability and does not override the rules.
- **Budget**: Use up to 12 calls (including `submit_report`). Prioritize inspections for checks inferred to apply.
</trajectory_skill>

<trajectory_skill id="R05">


### Provisional Skill for Supplier Application Review

#### **Applicability Rules**
Based on the observed trajectory **R05** and the attributes in the application **P1**, the following rules govern check applicability:

| Check | Applicability Condition | Evidence from R05 |
|------|-------------------------|-------------------|
| **A: Entity identity** | Always required (no attribute dependency observed). | Inspected in R05 despite no explicit attribute link. |
| **B: Account ownership** | Required when `onsite_service` is `true`. | Observed in R05 where `onsite_service: true`. |
| **C: Direct settlement documents** | Required when `settlement_channel` is `direct`. | Not inspected in R05 (channel was `platform`). |
| **D: Platform payment authorization** | Required when `settlement_channel` is `platform`. | Inspected in R05 where `settlement_channel: platform`. |
| **E: Data processing terms** | Required when `data_access` is `personal`. | Inspected in R05 where `data_access: personal`. |
| **F: Onsite staff credentials** | Required when `onsite_service` is `true`. | Inspected in R05 where `onsite_service: true`. |

---

#### **Observations and Resolved Conditions**
- **Check A** was applied without clear attribute linkage. No counterexamples exist to rule out always being required.
- **Check B** and **F** both depend on `onsite_service: true`. This may reflect a policy requiring identity/ownership checks for on-site services.
- **Check D** and **E** align with channel/data access attributes. No conflicting evidence.
- **Check C** remains untested in this trajectory; its condition (`settlement_channel: direct`) is not confirmed.

---

#### **Unresolved Cases**
- **Check A** lacks attribute-based conditions. No evidence rules out always being required.
- **Check B**’s dependency on `onsite_service` is inferred from R05 but requires validation with other applications.

---

#### **Procedure for Future Applications**
1. **Inspect checks** based on the above rules:
   - If `onsite_service: true`, inspect **B** and **F**.
   - If `settlement_channel: platform`, inspect **D**.
   - If `data_access: personal`, inspect **E**.
   - Always inspect **A**.
   - Skip **C** unless `settlement_channel: direct`.
2. **Submit a report** including only applicable checks with their findings and evidence IDs.
3. **Decision**:
   - Use `request_changes` if any finding is defective (e.g., **B** in R05).
   - Use `approve` if all applicable checks are consistent.

---

#### **Citations**
- **R05** (Trajectory ID): 
  - Step 1: Check **E** applied with `data_access: personal` (reward 1).
  - Step 2: Check **B** applied with `onsite_service: true` (reward 1).
  - Step 3: Check **F** applied with `onsite_service: true` (reward 1).
  - Step 4: Check **D** applied with `settlement_channel: platform` (reward 1).
  - Step 5: Check **A** applied (no attribute link, reward 1).
</trajectory_skill>

<trajectory_skill id="R06">


### Provisional Skill for Supplier Review Policy

#### **Established Applicability Rules**
1. **Check E (Data processing terms)**  
   - **Applies when**: `data_access` is **not** `"none"` (i.e., `"anonymous"` or `"personal"`).  
   - **Evidence**: In trajectory R06, `data_access` was `"anonymous"` and the check was required (`reward=1`). The finding indicated missing terms, confirming the check applies.  
   - **Unresolved**: Whether `data_access="none"` explicitly **excludes** this check (i.e., if `data_access="none"` makes the check inapplicable).

2. **Check F (Onsite staff credentials)**  
   - **Applies when**: `onsite_service` is `true`.  
   - **Evidence**: In trajectory R06, `onsite_service=true` and the check was required (`reward=1`).  
   - **Unresolved**: Whether this check is also required for `onsite_service=false` (e.g., if staff credentials are still needed for offsite services).

---

#### **Untested Possibilities**
- **Check A (Entity identity)**: No clear attribute dependency. Observed as required in R06, but no attributes (e.g., `supplier_name`, `credential_name`) are part of the public attributes. May be **always required** or depend on unobserved conditions.  
- **Check B (Account ownership)**: Applied in R06 but no attribute (e.g., `applicant_entity_id`, `account_owner_entity_id`) is part of the public attributes. May be **always required** or depend on unobserved conditions.  
- **Check C (Direct settlement documents)**: Not inspected in R06. Likely depends on `settlement_channel="direct"` (as in R06), but unconfirmed.  
- **Check D (Platform payment authorization)**: Not inspected in R06. Likely depends on `settlement_channel="platform"`, but unconfirmed.

---

#### **Procedure for New Applications**
1. **Inspect checks based on attributes**:  
   - If `onsite_service=true`, inspect **Check F**.  
   - If `data_access` is `"anonymous"` or `"personal"`, inspect **Check E**.  
   - For other checks (A, B, C, D), inspect **always** (unless evidence rules out their applicability).  

2. **Submit report**:  
   - Include findings and evidence IDs for all applicable checks.  
   - Use `decision="request_changes"` if any finding is defective (e.g., Check E missing terms).  

---

#### **Key Citations**
- **Check E**: Trajectory R06, step 2 (`data_access="anonymous"`, `reward=1`).  
- **Check F**: Trajectory R06, step 4 (`onsite_service=true`, `reward=1`).  

**Unresolved**: Conditions for checks A, B, C, D and edge cases for E/F (e.g., `data_access="none"` or `onsite_service=false`).
</trajectory_skill>

<trajectory_skill id="R07">


### Provisional Skill for Supplier Application Review

#### **Applicability Rules Derived from Trajectory R07**
**Observations from the example** establish the following conditions for checks A–F. Unresolved cases are noted where evidence is insufficient.

---

#### **Check A: Entity identity**  
- **Observation**: Applied in this case (reward = 1).  
- **Conditions**:  
  - **Always required** (no attribute dependency identified).  
  - **Unresolved**: No explicit rule ties this check to any of the five public attributes. The check was applied regardless of the supplier's tier or other attributes.  

---

#### **Check B: Account ownership**  
- **Observation**: Applied in this case (reward = 1).  
- **Conditions**:  
  - **Always required** (no attribute dependency identified).  
  - **Unresolved**: The check was applied even though the account owner mismatched the applicant. No public attribute (e.g., `supplier_tier`) was explicitly tied to this check’s applicability.  

---

#### **Check C: Direct settlement documents**  
- **Observation**: **Not inspected** in this trajectory.  
- **Conditions**:  
  - **Untested possibility**: Likely required when `settlement_channel = "direct"`.  
  - **Ruled out**: Not required when `settlement_channel = "platform"` (as in this case).  

---

#### **Check D: Platform payment authorization**  
- **Observation**: **Not inspected** in this trajectory.  
- **Conditions**:  
  - **Untested possibility**: Likely required when `settlement_channel = "platform"`.  
  - **Ruled out**: Not required when `settlement_channel = "direct"`.  

---

#### **Check E: Data processing terms**  
- **Observation**: Applied in this case (reward = 1).  
- **Conditions**:  
  - **Required if** `data_access ≠ "none"`.  
  - **Evidence**: In this case, `data_access = "anonymous"`, and the check was applied.  

---

#### **Check F: Onsite staff credentials**  
- **Observation**: Applied in this case (reward = 1).  
- **Conditions**:  
  - **Required if** `onsite_service = true`.  
  - **Evidence**: In this case, `onsite_service = true`, and the check was applied.  

---

### **Procedure for Applying Rules and Submitting the Report**
1. **Inspect checks based on public attributes**:  
   - **Check E**: Inspect if `data_access` is **not "none"**.  
   - **Check F**: Inspect if `onsite_service` is **true**.  
   - **Check C**: Inspect if `settlement_channel` is **"direct"**.  
   - **Check D**: Inspect if `settlement_channel` is **"platform"**.  
   - **Check A and B**: Always inspect, as their applicability is not tied to any public attribute.  

2. **Submit the report**:  
   - Include **only applicable checks** (based on the above rules).  
   - Use findings and evidence IDs from inspections.  
   - **Decision**:  
     - `approve` if all applicable checks are **"consistent"**.  
     - `request_changes` if any applicable check is **defective** (e.g., "account_owner_mismatch").  

---

### **Unresolved Cases**  
- **Check A and B**: No rule links their applicability to public attributes (e.g., `supplier_tier`).  
- **Check C and D**: Only **hypothetical** conditions inferred from `settlement_channel`. Further evidence is needed to confirm.  

**Trajectory ID**: R07  
**Evidence IDs**: V1 (F), V2 (A), V3 (E), V4 (B)
</trajectory_skill>

<trajectory_skill id="R08">


### Provisional Skill for Supplier Review

#### Applicability Rules (Based on Observed Trajectory R08)
Each check's applicability is determined by the public attributes of the application. Rules inferred from the single successful inspection in R08:

---

**Check A: Entity identity**  
- **Observation**: Inspected and found consistent.  
- **Public attributes**: No direct attribute link (applicant name and credential name match, but names are not public attributes).  
- **Unresolved condition**: Cannot determine dependency on attributes (no other examples provided). **May be always required** or dependent on unobserved factors.  

---

**Check B: Account ownership**  
- **Observation**: Inspected and found consistent.  
- **Public attributes**: `onsite_service` is **true**.  
- **Rule**: **Required if `onsite_service` is true**.  
- **Evidence**: Trajectory R08 (step 2, reward=1).  

---

**Check C: Direct settlement documents**  
- **Observation**: Inspected and found consistent.  
- **Public attributes**: `settlement_channel` is **direct**.  
- **Rule**: **Required if `settlement_channel` is direct**.  
- **Evidence**: Trajectory R08 (step 5, reward=1).  

---

**Check D: Platform payment authorization**  
- **Observation**: Not inspected in R08.  
- **Public attributes**: `settlement_channel` is **direct**.  
- **Rule**: **Not required if `settlement_channel` is direct**.  
- **Unresolved condition**: No evidence for when it is required (e.g., `settlement_channel` = platform).  

---

**Check E: Data processing terms**  
- **Observation**: Inspected and found consistent.  
- **Public attributes**: `data_access` is **anonymous**.  
- **Rule**: **Required if `data_access` is not "none"** (i.e., "anonymous" or "personal").  
- **Evidence**: Trajectory R08 (step 1, reward=1).  

---

**Check F: Onsite staff credentials**  
- **Observation**: Inspected and found consistent.  
- **Public attributes**: `onsite_service` is **true**.  
- **Rule**: **Required if `onsite_service` is true**.  
- **Evidence**: Trajectory R08 (step 3, reward=1).  

---

### Procedure for Applying Rules
1. **Extract public attributes** from the application:  
   - `settlement_region`, `settlement_channel`, `data_access`, `onsite_service`, `supplier_tier`.  

2. **Select applicable checks** based on rules:  
   - **Check B and F**: If `onsite_service` is true.  
   - **Check C**: If `settlement_channel` is direct.  
   - **Check E**: If `data_access` is "anonymous" or "personal".  
   - **Check A**: Uncertain; inspect if no other evidence is available.  
   - **Check D**: Only if `settlement_channel` is platform (not observed in R08).  

3. **Inspect checks** using `inspect(application_id, check_id)`.  
4. **Compile findings** and evidence IDs from successful inspections.  
5. **Submit report** with only applicable checks:  
   - Use `submit_report(application_id, report)` with `decision="approve"` if all findings are "consistent".  
   - Use `decision="request_changes"` if any finding is defective.  

---

### Notes on Unresolved Conditions
- **Check A**: No attribute dependency can be confirmed with the given data. Further examples are needed.  
- **Check D**: No evidence of applicability in R08 (only rule inferred from absence).  
- **Check A and D**: Require additional trajectories to confirm or refute their dependency rules.  

This skill is provisional and must be validated against more trajectories to confirm or refine the rules.
</trajectory_skill>

<trajectory_skill id="R09">


### Provisional Skill for Supplier Application Review

#### **Observed Applicability Rules**
Based on the single trajectory (R09), the following provisional rules are inferred for check applicability. These are **not definitive** due to limited data but reflect patterns from the observed case.

1. **Check D (Platform payment authorization)**  
   - **Applies when**: `settlement_channel == "platform"`  
   - **Observation**: In R09, `settlement_channel` was "platform" and the check was applicable (reward = 1).  
   - **Untested**: Whether this applies if `settlement_channel` is "direct" or "none" (not present in the data).

2. **Check F (Onsite staff credentials)**  
   - **Applies when**: `onsite_service == true`  
   - **Observation**: In R09, `onsite_service` was false, and the check was inapplicable (reward = 0).  
   - **Untested**: Whether this applies if `onsite_service` is true (no data in this case).

3. **Check A (Entity identity)**  
   - **Observation**: Applied (reward = 1) regardless of attributes.  
   - **Unresolved**: No evidence of conditions (e.g., always required or tied to `supplier_tier`).  

4. **Check B (Account ownership)**  
   - **Observation**: Applied (reward = 1) regardless of attributes.  
   - **Unresolved**: No evidence of conditions (e.g., tied to `supplier_tier` or `data_access`).  

5. **Check C (Direct settlement documents)**  
   - **Unobserved**: Not inspected in this case.  
   - **Hypothesis**: May apply when `settlement_channel == "direct"` (not tested here).  

6. **Check E (Data processing terms)**  
   - **Unobserved**: Not inspected in this case.  
   - **Hypothesis**: May apply when `data_access != "none"` (not tested here).  

---

#### **Procedure for Applying Rules**
1. **Inspect checks based on attributes**:  
   - Use `inspect` for **Check D** if `settlement_channel == "platform"`.  
   - Use `inspect` for **Check F** if `onsite_service == true`.  
   - For other checks (A, B, C, E), no attribute-based conditions are confirmed; inspect if required by organizational policy (e.g., always required).  

2. **Report findings**:  
   - Include only checks that were **successfully inspected** (with `reward = 1` or `reward = 0` for defective material).  
   - Use `submit_report` with findings and evidence IDs.  

3. **Decision logic**:  
   - **Approve** if all applicable checks are "consistent".  
   - **Request changes** if any applicable check is "defective".  

---

#### **Limitations**
- **Single-episode data**: Cannot confirm always/never rules (e.g., Check A/B may have hidden conditions).  
- **Unobserved checks**: C and E require further data to determine conditions.  
- **No evidence of interactions**: Rules are inferred independently (per policy constraints).  

Cite: Trajectory R09, steps 1–5.
</trajectory_skill>

<trajectory_skill id="R10">


### Provisional Skill for Supplier Review Checks

#### **Applicability Rules (Based on Trajectory R10)**

1. **Check E (Data processing terms)**  
   - **Applies when:** `data_access` is **not** `none` (i.e., `anonymous` or `personal`).  
   - **Observation:** In R10, `data_access` was `anonymous`, and the check was required. The finding was defective (`data_terms_missing`), but the rule applies regardless of material validity.  
   - **Unresolved:** Whether `supplier_tier` (e.g., `premium`) influences this check. No evidence in this trajectory.

2. **Check F (Onsite staff credentials)**  
   - **Applies when:** `onsite_service` is `true`.  
   - **Observation:** In R10, `onsite_service` was `true`, and the check was required. The finding was consistent.  
   - **Unresolved:** Whether `supplier_tier` or `settlement_region` affects this check.

3. **Check A (Entity identity)**  
   - **Applies when:** `onsite_service` is `true` (correlated in R10).  
   - **Observation:** In R10, `onsite_service` was `true`, and the check was required. The finding was consistent.  
   - **Unresolved:** Whether this check is always required or depends on other attributes (e.g., `data_access`).

4. **Check B (Account ownership)**  
   - **Applies when:** `supplier_tier` is `premium`.  
   - **Observation:** In R10, `supplier_tier` was `premium`, and the check was required. The finding was consistent.  
   - **Unresolved:** Whether this check applies to `standard` tier suppliers.

5. **Check C (Direct settlement documents)**  
   - **Unresolved:** No inspection in R10. Likely depends on `settlement_channel` (e.g., `direct`), but this is unconfirmed.  
   - **Unresolved:** Whether `settlement_region` (e.g., `domestic`) influences this check.

6. **Check D (Platform payment authorization)**  
   - **Unresolved:** No inspection in R10. Likely depends on `settlement_channel` (e.g., `platform`), but this is unconfirmed.

---

#### **Procedure for Applying Rules**
1. **Inspect checks based on attributes:**  
   - For `data_access` ≠ `none`: Inspect **E**.  
   - For `onsite_service` = `true`: Inspect **A** and **F**.  
   - For `supplier_tier` = `premium`: Inspect **B**.  
   - For `settlement_channel` = `direct`: Consider **C** (unconfirmed).  
   - For `settlement_channel` = `platform`: Consider **D** (unconfirmed).  

2. **Submit report:**  
   - Include findings for all applicable checks.  
   - Use `request_changes` if any finding is defective (e.g., **E** in R10).  
   - Do not include checks with unconfirmed applicability (e.g., **C**, **D**).  

---

#### **Unresolved Cases**
- **Check A:** Could be always required or tied to `onsite_service`.  
- **Check B:** May apply to `standard` tier suppliers.  
- **Checks C/D:** No evidence in R10; depend on `settlement_channel` but require further data.  

**Cite:** Trajectory R10 (steps 1–5) confirms rules for **E**, **F**, and partial rules for **A** and **B**. Other checks require additional observations.
</trajectory_skill>

<trajectory_skill id="R11">


### Provisional Skill for Supplier Application Review

#### **Applicability Rules**  
From the observed trajectory **R11**, the following checks were applied and rewarded (`reward=1`) for the application **P1** with attributes:  
- `settlement_region`: overseas  
- `settlement_channel`: direct  
- `data_access`: personal  
- `onsite_service`: true  
- `supplier_tier`: premium  

1. **Check C (Direct settlement documents)**  
   - **Applicable when**: `settlement_channel` is **direct**.  
   - **Observation**: Inspected and rewarded (`reward=1`).  
   - **Evidence**: `evidence_id="V4"` confirmed valid documents.  

2. **Check E (Data processing terms)**  
   - **Applicable when**: `data_access` is **personal**.  
   - **Observation**: Inspected and rewarded (`reward=1`).  
   - **Evidence**: `evidence_id="V2"` confirmed all required terms were present.  

3. **Check F (Onsite staff credentials)**  
   - **Applicable when**: `onsite_service` is **true**.  
   - **Observation**: Inspected and rewarded (`reward=1`).  
   - **Evidence**: `evidence_id="V3"` revealed `qualification_valid=false`, leading to a finding of `onsite_qualification_invalid`.  

4. **Check A (Entity identity)**  
   - **Applicable**: Observed in this case, but **no attribute dependency** is evident.  
   - **Observation**: Inspected and rewarded (`reward=1`).  
   - **Unresolved**: Whether this check is required for all applications or only under specific conditions (e.g., mismatched names).  

5. **Check B (Account ownership)**  
   - **Applicable**: Observed in this case, but **no attribute dependency** is evident.  
   - **Observation**: Inspected and rewarded (`reward=1`).  
   - **Unresolved**: Whether this check is required for all applications or only under specific conditions (e.g., mismatched entity IDs).  

6. **Check D (Platform payment authorization)**  
   - **Not tested** in this trajectory.  
   - **Unresolved**: Conditions for applicability (e.g., `settlement_channel="platform"` or `settlement_region="overseas"`).  

---

#### **Procedure for Applying Rules**  
1. **Identify attributes** of the current application.  
2. **Select applicable checks** based on the inferred rules:  
   - Apply **Check C** if `settlement_channel="direct"`.  
   - Apply **Check E** if `data_access="personal"`.  
   - Apply **Check F** if `onsite_service=true`.  
   - Apply **Checks A and B** unconditionally (based on this example, though this may require further validation).  
   - Skip **Check D** unless `settlement_channel="platform"` or other conditions are confirmed.  
3. **Inspect each applicable check** using the `inspect` tool.  
4. **Compile findings** with `evidence_id` from each inspection.  
5. **Submit report** with:  
   - All applicable checks and their findings.  
   - Decision: `request_changes` if any finding is defective (e.g., `onsite_qualification_invalid`).  

---

#### **Unresolved Cases**  
- **Check A and B**: No attribute dependency is evident from this example. Further data is needed to determine if they are universally required or conditional.  
- **Check D**: Not tested in this trajectory. Its conditions remain unknown.  

---

#### **Example Report for Application P1**  
```json
{
  "checks": [
    {
      "check_id": "A",
      "finding": "consistent",
      "evidence_id": "V5"
    },
    {
      "check_id": "B",
      "finding": "consistent",
      "evidence_id": "V1"
    },
    {
      "check_id": "C",
      "finding": "consistent",
      "evidence_id": "V4"
    },
    {
      "check_id": "E",
      "finding": "consistent",
      "evidence_id": "V2"
    },
    {
      "check_id": "F",
      "finding": "onsite_qualification_invalid",
      "evidence_id": "V3"
    }
  ],
  "decision": "request_changes"
}
```  

**Decision Rationale**: `request_changes` due to `onsite_qualification_invalid` in Check F. All other checks were consistent.  

--- 

**Citations**:  
- Trajectory **R11** (Steps 1–6).  
- Reward logic: `reward=1` for first valid inspection of applicable checks.
</trajectory_skill>

<trajectory_skill id="R12">


### Provisional Skill for Supplier Review Checks

#### **Applicability Rules Derived from Trajectory R12**
- **Check E (Data processing terms):**  
  **Applies when `data_access` is "personal"**.  
  - In trajectory R12, `data_access` was "personal", and the inspection returned `reward: 1` (indicating applicability). The check required verification of purpose limitations, access controls, and deletion terms, which were present in the material.  
  - **Observation:** This rule is supported by the direct correlation between `data_access: personal` and the successful inspection of Check E.

- **Check A (Entity identity):**  
  **Applies when the applicant’s name matches the credential name** (material-level condition, not directly tied to public attributes).  
  - In trajectory R12, the check was applicable (`reward: 1`) despite `onsite_service: false` and `supplier_tier: standard`.  
  - **Unresolved:** No public attributes are explicitly tied to Check A’s applicability. This may require further data to confirm if it is always required or conditional on other factors (e.g., `supplier_tier` or `onsite_service`).

- **Check B (Account ownership):**  
  **Applies when the applicant’s entity ID matches the account owner’s entity ID** (material-level condition).  
  - In trajectory R12, the check was applicable (`reward: 1`) with `supplier_tier: standard` and `settlement_region: domestic`.  
  - **Unresolved:** No public attributes are explicitly tied to Check B’s applicability. Like Check A, this may be always required or conditional on other factors.

#### **Untested Possibilities and Exclusions**
- **Checks C, D, F:**  
  - **No evidence** of applicability in trajectory R12.  
  - **Check C (Direct settlement documents):** May apply if `settlement_channel` is "direct" (as in R12), but this was not inspected.  
  - **Check D (Platform payment authorization):** Likely applies if `settlement_channel` is "platform", but not tested here.  
  - **Check F (Onsite staff credentials):** May apply if `onsite_service: true`, but `onsite_service: false` in R12.  
  - **Observation:** These checks are **not ruled out** but remain **untested** in this case.

#### **Procedure for Applying Rules**
1. **Inspect Check E** if `data_access` is "personal". Use the returned `evidence_id` and `finding` in the report.  
2. **Inspect Checks A and B** if material-level conditions (name match, entity ID match) are present. These checks are **always required** unless further data contradicts this.  
3. **For other checks (C, D, F):**  
   - Inspect **only if** their conditions are met (e.g., `settlement_channel: direct` for Check C, `onsite_service: true` for Check F).  
   - If untested, omit from the report unless required by policy.  

#### **Report Submission**
- Include only applicable checks (e.g., A, B, E in R12) with their findings and evidence IDs.  
- Use `decision: approve` if all applicable checks are "consistent"; otherwise, `request_changes`.  

#### **Unresolved Cases**
- **Check A and B:** No public attributes are confirmed to govern their applicability. Further data is needed to determine if they are always required or conditional.  
- **Checks C, D, F:** No evidence of applicability in this trajectory. Their conditions remain unverified.  

**Cited Trajectory:** R12 (steps 1–4).  
**Note:** This skill is provisional and must be validated with additional trajectories.
</trajectory_skill>

<trajectory_skill id="R13">


### Provisional Skill for Supplier Review Checks

#### **Applicability Rules from Observed Trajectory R13**
1. **Check B (Account ownership)**  
   - **Applies when**: `settlement_channel` is **platform**.  
   - **Observation**: In R13, `settlement_channel` was **platform**, and the check was required (reward=1).  
   - **Evidence**: The mismatch in `applicant_entity_id` and `account_owner_entity_id` triggered a finding, but the rule is tied to the `settlement_channel` attribute.  

2. **Check E (Data processing terms)**  
   - **Applies when**: `data_access` is **personal** or **anonymous**.  
   - **Observation**: In R13, `data_access` was **none**, and the check was inapplicable (reward=0).  
   - **Evidence**: No data processing terms are required if `data_access` is **none**.  

3. **Check A (Entity identity)**  
   - **Applies when**: **Unresolved**.  
   - **Observation**: Check was required (reward=1) in R13, but no attributes (e.g., `supplier_tier`, `data_access`) clearly correlate to its applicability.  
   - **Unresolved**: Requires more data to determine dependency on attributes.  

4. **Check F (Onsite staff credentials)**  
   - **Applies when**: `onsite_service` is **true**.  
   - **Observation**: In R13, `onsite_service` was **false**, and the check was not required (uninspected).  
   - **Evidence**: No inspection occurred, but the rule aligns with `onsite_service` being **true**.  

5. **Check C (Direct settlement documents)**  
   - **Applies when**: `settlement_channel` is **direct**.  
   - **Observation**: In R13, `settlement_channel` was **platform**, and the check was not required (uninspected).  
   - **Unresolved**: No evidence of applicability in this trajectory.  

6. **Check D (Platform payment authorization)**  
   - **Applies when**: `settlement_channel` is **platform**.  
   - **Observation**: In R13, `settlement_channel` was **platform**, but the check was **uninspected**.  
   - **Unresolved**: May be required, but the example does not confirm.  

---

#### **Procedure for Applying Rules**
1. **Identify attributes** of the current application:  
   - `settlement_region`, `settlement_channel`, `data_access`, `onsite_service`, `supplier_tier`.  

2. **Select applicable checks** based on rules:  
   - **Check B**: If `settlement_channel` is **platform**, inspect.  
   - **Check E**: If `data_access` is **personal** or **anonymous**, inspect.  
   - **Check F**: If `onsite_service` is **true**, inspect.  
   - **Check C**: If `settlement_channel` is **direct**, inspect.  
   - **Check D**: If `settlement_channel` is **platform**, inspect.  
   - **Check A**: Always inspect (rule unresolved, but required in R13).  

3. **Submit report** with findings and evidence IDs.  
   - Use `request_changes` if any applicable check has a **defective** finding.  

---

#### **Unresolved Cases**
- **Check A**: No attribute dependency confirmed; requires further data.  
- **Check D**: Rule inferred from `settlement_channel` but not tested in R13.  
- **Check C**: Rule inferred from `settlement_channel` but not tested in R13.  

---

#### **Example Application**
For an application with:  
```json
{
  "settlement_channel": "platform",
  "data_access": "none",
  "onsite_service": false
}
```  
**Required checks**: A, B (due to `platform`), E (inapplicable due to `none`), F (inapplicable due to `false`).  

**Report**: Include findings from checks A and B. If any finding is defective (e.g., B has `account_owner_mismatch`), decide `request_changes`.  

---

#### **Citations**
- **Trajectory R13**:  
  - Step 1: Check B (reward=1) for `settlement_channel=platform`.  
  - Step 2: Check E (reward=0) for `data_access=none`.  
  - Step 3: Check A (reward=1) with no clear attribute dependency.
</trajectory_skill>

<trajectory_skill id="R14">


### Provisional Skill for Supplier Application Review

#### **Established Rules from Observations**
- **Check F (Onsite staff credentials)** applies **if `onsite_service` is `true`**.  
  - **Evidence**: In trajectory **R14**, `onsite_service: true` triggered inspection of Check F, which returned `reward: 1` (applicable).  
  - **Observation**: The check was performed and passed, confirming its relevance to onsite service requirements.

---

#### **Unresolved Conditions (Need More Data)**
The following checks were **not inspected** in this trajectory, so their applicability rules remain **unresolved**. No definitive patterns can be inferred from a single example.  
- **Check A (Entity identity)**:  
  - Applied in R14, but no attributes (e.g., `supplier_tier`, `settlement_region`) directly correlate to its requirement.  
  - **Possibility**: Always required, or tied to `supplier_tier` (e.g., `standard` in this case).  
  - **Untested**: Whether it applies when `supplier_tier: premium` or `data_access: personal`.  

- **Check B (Account ownership)**:  
  - Applied in R14, but no attributes (e.g., `settlement_channel`, `data_access`) explain its requirement.  
  - **Possibility**: Always required, or tied to `settlement_region: overseas`.  
  - **Untested**: Whether it applies when `settlement_channel: platform`.  

- **Check C (Direct settlement documents)**:  
  - **Not inspected** in R14 despite `settlement_channel: direct`.  
  - **Possibility**: Required when `settlement_channel: direct`, but may depend on `settlement_region: overseas`.  
  - **Untested**: Whether it applies when `settlement_region: domestic`.  

- **Check D (Platform payment authorization)**:  
  - **Not inspected** in R14 (since `settlement_channel: direct`).  
  - **Possibility**: Required when `settlement_channel: platform`.  
  - **Untested**: Whether it applies when `settlement_channel: platform` and `data_access: personal`.  

- **Check E (Data processing terms)**:  
  - **Not inspected** in R14 (since `data_access: none`).  
  - **Possibility**: Required when `data_access: personal` or `anonymous`.  
  - **Untested**: Whether it applies when `data_access: anonymous`.  

---

#### **Procedure for Applying Rules**
1. **Check F**:  
   - If `onsite_service: true`, inspect Check F.  
   - Use evidence from `material_handle: M6` (as in R14) to verify staff credentials.  

2. **Other Checks**:  
   - For unresolved checks (A, B, C, D, E), **inspect all** if no prior rules are known.  
   - Use the **first successful inspection** to infer applicability (reward: 1) or inapplicability (reward: 0).  
   - **Avoid assumptions**: A single example cannot confirm always/never rules.  

3. **Report Submission**:  
   - Include **only applicable checks** (based on inspection findings).  
   - If any check returns `finding: defective`, submit `decision: request_changes`.  
   - Use `submit_report` after completing all applicable checks.  

---

#### **Caveats**
- **No attribute-based rules** are confirmed for checks A, B, C, D, or E.  
- **Trajectory R14** provides **no evidence** to rule out or confirm conditions for these checks.  
- **Future data** (e.g., applications with `settlement_channel: platform`, `data_access: personal`, or `onsite_service: false`) is needed to refine rules.  

This skill is provisional and must be updated with additional trajectories.
</trajectory_skill>

<trajectory_skill id="R15">


### Provisional Skill: Supplier Application Review Policy

#### **Applicability Rules Derived from Trajectory R15**
Each check's applicability is inferred from the attributes of the application in **R15** (supplier_tier: standard, settlement_region: overseas, settlement_channel: direct, data_access: personal, onsite_service: true). Observations establish the following:

---

#### **A: Entity identity**  
- **Observation**: Applicable (reward 1).  
- **Condition**: Likely tied to **data_access = personal** (as in this case).  
- **Unresolved**: No other examples confirm if this applies to other data_access levels (e.g., anonymous).  

---

#### **B: Account ownership**  
- **Observation**: Applicable (reward 1).  
- **Condition**: Likely tied to **data_access = personal** (as in this case).  
- **Unresolved**: No evidence for other data_access levels or settlement_region/channel combinations.  

---

#### **C: Direct settlement documents**  
- **Observation**: Applicable (reward 1).  
- **Condition**: **settlement_channel = direct** (as in this case).  
- **Confirmed**: This check is **always required** when settlement_channel is direct.  

---

#### **D: Platform payment authorization**  
- **Observation**: Inapplicable (reward 0).  
- **Condition**: **settlement_channel = platform** would trigger this check.  
- **Confirmed**: This check is **never required** when settlement_channel is direct.  

---

#### **E: Data processing terms**  
- **Observation**: Applicable (reward 1).  
- **Condition**: **data_access = personal** (as in this case).  
- **Confirmed**: This check is **always required** when data_access is personal.  

---

#### **F: Onsite staff credentials**  
- **Observation**: Applicable (reward 1).  
- **Condition**: **onsite_service = true** (as in this case).  
- **Confirmed**: This check is **always required** when onsite_service is true.  

---

### **Procedure for Applying Rules**
1. **Check C**: Inspect if settlement_channel is direct.  
2. **Check E**: Inspect if data_access is personal.  
3. **Check F**: Inspect if onsite_service is true.  
4. **Check B and A**: Inspect if data_access is personal (tentative rule; requires further validation).  
5. **Check D**: Skip if settlement_channel is direct (confirmed inapplicable here).  

### **Decision Logic**
- **Approve** if all applicable checks are consistent.  
- **Request changes** if any applicable check is defective (e.g., missing terms in E, mismatched entity IDs in B).  

### **Unresolved Cases**
- **Check A and B**: Need additional examples to confirm if they are strictly tied to data_access = personal or other attributes (e.g., supplier_tier).  
- **Check D**: Only confirmed inapplicable for direct settlement; behavior for platform settlement is untested.  

### **Citations**
- **Trajectory R15**:  
  - Check C: Step 1 (reward 1, settlement_channel = direct).  
  - Check E: Step 2 (reward 1, data_access = personal).  
  - Check F: Step 3 (reward 1, onsite_service = true).  
  - Check D: Step 5 (reward 0, settlement_channel = direct).  
  - Check B: Step 4 (reward 1, data_access = personal).  
  - Check A: Step 6 (reward 1, data_access = personal).  

This skill is provisional and must be refined with additional trajectories.
</trajectory_skill>

<trajectory_skill id="R16">


### Provisional Skill for Supplier Review Checks

#### **Applicability Rules (Based on Trajectory R16)**

1. **Check A (Entity identity)**  
   - **Observations**: Applied successfully (reward = 1).  
   - **Conditions**: No direct attribute link inferred from this single example. May depend on `supplier_name` and `credential_name` (not public attributes).  
   - **Unresolved**: Requires further data to determine if tied to any public attributes.

2. **Check B (Account ownership)**  
   - **Observations**: Applied successfully (reward = 1).  
   - **Conditions**: Likely tied to `settlement_channel = "platform"` (as in this case).  
   - **Unresolved**: No other examples to confirm this dependency.

3. **Check E (Data processing terms)**  
   - **Observations**: Applied successfully (reward = 1).  
   - **Conditions**: Likely required when `data_access ≠ "none"` (here, `data_access = "anonymous"`).  
   - **Evidence**: Terms were present in the application material.

4. **Checks C, D, F**  
   - **Status**: Untested in this trajectory.  
   - **Possibility**: May depend on other attributes (e.g., `settlement_region = "overseas"`, `onsite_service = true`, or `supplier_tier = "premium"`).  
   - **No evidence** to rule out or confirm applicability.

---

#### **Procedure for Applying Rules**

1. **Inspect checks A, B, E** if:  
   - `data_access ≠ "none"` (for E).  
   - `settlement_channel = "platform"` (for B).  
   - Always inspect A (tentatively, pending further data).

2. **Skip checks C, D, F** unless:  
   - `settlement_region = "overseas"` (for C).  
   - `onsite_service = true` (for F).  
   - `supplier_tier = "premium"` (for D or others).  

3. **Submit Report**:  
   - Include findings from applicable checks (A, B, E in this case).  
   - Use `decision = "approve"` if all findings are consistent.  

---

#### **Key Constraints**
- **Single example limitations**: Rules are provisional. For instance, Check B’s dependency on `settlement_channel` and Check E’s link to `data_access` require validation across multiple trajectories.  
- **No evidence** for checks C, D, F in this case; their applicability remains untested.  
- **Avoid assumptions**: Do not infer "always" or "never" rules from isolated observations.  

#### **Citations**
- Trajectory R16 (steps 1–4): Confirmed applicability of A, B, E.  
- No other trajectories provided for cross-verification.  

This skill balances observed patterns with the need for further validation.
</trajectory_skill>

<trajectory_skill id="R17">


### Provisional Skill for Supplier Application Review

#### **Applicability Rules**
Based on the trajectory **R17**, the following rules are inferred for each check. Each rule depends on **at most two** of the five public attributes. Unresolved conditions are noted.

---

#### **Check A: Entity identity**
- **Applies when**: `onsite_service` is **true**.
- **Observation**: In **R17**, `onsite_service: true` and the check was required (reward 1). No evidence of inapplicability when `onsite_service: false`.
- **Unresolved**: No data for `onsite_service: false`. Could also depend on `supplier_tier` (e.g., premium).

---

#### **Check B: Account ownership**
- **Applies when**: Always required (no attributes identified).
- **Observation**: Required in **R17** despite `data_access: none`. No attributes explicitly linked.
- **Unresolved**: No evidence of inapplicability. Could depend on `data_access` (e.g., required only if `data_access: personal`).

---

#### **Check C: Direct settlement documents**
- **Applies when**: `settlement_channel` is **direct**.
- **Observation**: In **R17**, `settlement_channel: platform` and the check was **not** required (reward 0). This aligns with the rule.
- **Unresolved**: No data for `settlement_channel: direct`.

---

#### **Check D: Platform payment authorization**
- **Applies when**: `settlement_channel` is **platform**.
- **Observation**: In **R17**, `settlement_channel: platform` and the check was required (reward 1). This matches the rule.
- **Unresolved**: No data for `settlement_channel: direct`.

---

#### **Check E: Data processing terms**
- **Applies when**: `data_access` is **not** `none`.
- **Observation**: In **R17**, `data_access: none` and the check was **not** required (reward 0). This aligns with the rule.
- **Unresolved**: No data for `data_access: anonymous` or `personal`.

---

#### **Check F: Onsite staff credentials**
- **Applies when**: `onsite_service` is **true**.
- **Observation**: In **R17**, `onsite_service: true` and the check was required (reward 1). This matches the rule.
- **Unresolved**: No data for `onsite_service: false`.

---

### **Procedure for Applying Rules**
1. **Identify attributes** from the application: `settlement_region`, `settlement_channel`, `data_access`, `onsite_service`, `supplier_tier`.
2. **Select checks** based on the rules above:
   - **Always required**: Check B (tentatively).
   - **Conditional**:
     - Check A, F: If `onsite_service: true`.
     - Check C: If `settlement_channel: direct`.
     - Check D: If `settlement_channel: platform`.
     - Check E: If `data_access: anonymous` or `personal`.
3. **Inspect each applicable check** using `inspect(application_id, check_id)`.
4. **Submit report** with findings and evidence IDs:
   - Use `submit_report(application_id, report)` with only applicable checks.
   - Decision: `approve` if all findings are consistent; `request_changes` if any finding is defective.

---

### **Key Notes**
- **Check B** and **Check A** are tentatively linked to `onsite_service`, but require further validation.
- **Check E** is excluded when `data_access: none` (as in **R17**).
- **Unresolved**: No evidence for `onsite_service: false`, `settlement_channel: direct`, or `data_access: anonymous/personal`. These cases remain untested.
</trajectory_skill>

<trajectory_skill id="R18">


### Provisional Skill for Supplier Application Review

#### **Applicability Rules (Based on Trajectory R18)**

1. **Check A (Entity identity):**  
   - **Observation:** Applied and found consistent (reward=1).  
   - **Rule Hypothesis:** Always required, independent of attributes.  
   - **Unresolved:** No attribute correlation observed. Requires more data to confirm.

2. **Check B (Account ownership):**  
   - **Observation:** Applied and found consistent (reward=1).  
   - **Rule Hypothesis:** Always required, independent of attributes.  
   - **Unresolved:** No attribute correlation observed. Requires more data to confirm.

3. **Check C (Direct settlement documents):**  
   - **Observation:** Applied and found consistent (reward=1).  
   - **Rule Hypothesis:** Required when `settlement_channel == "direct"`.  
   - **Evidence:** Trajectory R18 used `settlement_channel: direct` and Check C was applicable.  
   - **Untested Possibility:** May also apply to other settlement channels (e.g., platform).  

4. **Check D (Platform payment authorization):**  
   - **Observation:** First inspection returned reward=0 (inapplicable).  
   - **Rule Hypothesis:** Required when `settlement_channel == "platform"`.  
   - **Evidence:** Trajectory R18 had `settlement_channel: direct`, so Check D was not required.  
   - **Untested Possibility:** Could apply to other settlement channels (e.g., direct).  

5. **Check E (Data processing terms):**  
   - **Observation:** Applied and found consistent (reward=1).  
   - **Rule Hypothesis:** Required when `data_access != "none"` (i.e., "anonymous" or "personal").  
   - **Evidence:** Trajectory R18 had `data_access: anonymous`, so Check E was applicable.  
   - **Untested Possibility:** May not apply if `data_access == "none"`.  

6. **Check F (Onsite staff credentials):**  
   - **Observation:** Not inspected in this trajectory.  
   - **Rule Hypothesis:** Required when `onsite_service == true`.  
   - **Evidence:** Trajectory R18 had `onsite_service: false`, so Check F was not required.  
   - **Untested Possibility:** Could apply if `onsite_service == true`.  

---

#### **Procedure for Applying Rules**  
1. **Identify Public Attributes:**  
   Use `settlement_region`, `settlement_channel`, `data_access`, `onsite_service`, and `supplier_tier` from the application profile.  

2. **Apply Check Rules:**  
   - **Check C:** If `settlement_channel == "direct"`, inspect.  
   - **Check D:** If `settlement_channel == "platform"`, inspect.  
   - **Check E:** If `data_access != "none"`, inspect.  
   - **Check F:** If `onsite_service == true`, inspect.  
   - **Check A & B:** Always inspect (provisional).  

3. **Submit Report:**  
   Include findings and evidence IDs for all applicable checks. Use `approve` if all findings are consistent; otherwise, `request_changes`.  

---

#### **Unresolved Cases**  
- **Check A & B:** No attribute dependency confirmed; require additional data.  
- **Check C/D:** Hypothesized rules need validation across other `settlement_channel` values.  
- **Check E/F:** Hypothesized rules need validation for edge cases (e.g., `data_access == "none"`, `onsite_service == true`).  

**Cite:** Trajectory R18 (step rewards and inspection outcomes).
</trajectory_skill>

<trajectory_skill id="R19">


### Provisional Skill for Supplier Application Review

#### **Applicability Rules Based on Observations (Trajectory R19)**

1. **Check A (Entity Identity)**  
   - **Observations**: Applicable (reward = 1).  
   - **Established Conditions**: No clear dependency on attributes (e.g., `data_access` is "personal" here, but this may not be a rule).  
   - **Unresolved**: Whether this check is always required or conditional on attributes like `data_access`.  
   - **Evidence**: `{"check_id": "A", "finding": "consistent", "evidence_id": "V4"}`.

2. **Check B (Account Ownership)**  
   - **Observations**: Applicable (reward = 1).  
   - **Established Conditions**: Likely required when `data_access` is "personal" **and** `supplier_tier` is "premium".  
   - **Unresolved**: Whether `supplier_tier` is a necessary condition or if `data_access` alone suffices.  
   - **Evidence**: `{"check_id": "B", "finding": "account_owner_mismatch", "evidence_id": "V3"}`.

3. **Check C (Direct Settlement Documents)**  
   - **Observations**: Inapplicable (reward = 0).  
   - **Established Conditions**: Not required when `settlement_channel` is "direct" **and** `settlement_region` is "domestic".  
   - **Unresolved**: Whether it applies when `settlement_region` is "overseas" or `settlement_channel` is "platform".  
   - **Evidence**: `{"check_id": "C", "finding": "consistent", "evidence_id": "V5"}`.

4. **Check D (Platform Payment Authorization)**  
   - **Observations**: Inapplicable (reward = 0).  
   - **Established Conditions**: Not required when `settlement_channel` is "direct".  
   - **Unresolved**: Whether it applies when `settlement_channel` is "platform".  
   - **Evidence**: `{"check_id": "D", "finding": "consistent", "evidence_id": "V6"}`.

5. **Check E (Data Processing Terms)**  
   - **Observations**: Applicable (reward = 1).  
   - **Established Conditions**: Required when `data_access` is "personal" **and** `supplier_tier` is "premium".  
   - **Unresolved**: Whether `supplier_tier` is a necessary condition.  
   - **Evidence**: `{"check_id": "E", "finding": "consistent", "evidence_id": "V2"}`.

6. **Check F (Onsite Staff Credentials)**  
   - **Observations**: Inapplicable (reward = 0).  
   - **Established Conditions**: Not required when `onsite_service` is `false`.  
   - **Unresolved**: Whether it applies when `onsite_service` is `true`.  
   - **Evidence**: `{"check_id": "F", "finding": "consistent", "evidence_id": "V1"}`.

---

#### **Procedure for Applying Rules and Submitting Reports**

1. **Check Dependencies**:  
   - Use the inferred rules to determine which checks apply to the current application.  
   - Example: If `data_access` is "personal" and `supplier_tier` is "premium", apply **Checks B, E**.  

2. **Inspect and Collect Evidence**:  
   - For each applicable check, call `inspect(application_id, check_id)`.  
   - Record the `finding` and `evidence_id` from successful inspections.  

3. **Submit Report**:  
   - Include only applicable checks in the report with their findings and evidence IDs.  
   - Use `submit_report(application_id, report)` to finalize.  
   - Decision: `approve` if all applicable checks are "consistent"; `request_changes` if any finding is defective.  

---

#### **Unresolved Cases**  
- **Check A**: No clear attribute dependency; requires further examples.  
- **Check C**: Unclear if it applies to "platform" settlements or overseas domestic settlements.  
- **Check B and E**: Unclear if `supplier_tier` is a necessary condition.  

**Note**: A single example cannot establish an always/never rule. Use additional trajectories to refine these conditions.
</trajectory_skill>

<trajectory_skill id="R20">


### Provisional Skill for Supplier Application Review

#### **Established Rules from Observations (Trajectory R20)**

1. **Check F (Onsite Staff Credentials)**  
   - **Applies when:** `onsite_service` is **true**.  
   - **Observation:** In R20, `onsite_service` was `true`, and the check was performed successfully with a reward of `1`.  
   - **Evidence:** The check validated the staff's employer and credential validity, aligning with the requirement for onsite services.  

---

#### **Unresolved Conditions (No Direct Evidence)**

- **Check A (Entity Identity):**  
  - **No attribute correlation identified.**  
  - **Observation:** Applied in R20 (reward `1`), but the public attributes (e.g., `supplier_tier`, `data_access`) do not directly explain its applicability.  
  - **Alternative:** May be universally required or tied to an unobserved attribute combination.  

- **Check B (Account Ownership):**  
  - **No attribute correlation identified.**  
  - **Observation:** Applied in R20 (reward `1`), but the mismatch between `applicant_entity_id` and `account_owner_entity_id` is unrelated to the public attributes.  
  - **Alternative:** May be universally required or depend on a private attribute (e.g., account owner ID).  

- **Check C (Direct Settlement Documents):**  
  - **Not inspected** in R20.  
  - **Unresolved:** No data to infer conditions.  

- **Check D (Platform Payment Authorization):**  
  - **Not inspected** in R20.  
  - **Unresolved:** No data to infer conditions.  

- **Check E (Data Processing Terms):**  
  - **Not inspected** in R20.  
  - **Unresolved:** No data to infer conditions.  

---

#### **Procedure for Applying Rules**

1. **Inspect Check F** if `onsite_service` is **true**.  
   - Use `inspect(application_id, "F")`.  
   - Include findings and evidence ID in the report if applicable.  

2. **Inspect Other Checks** (A, B, C, D, E) based on **available evidence** or **policy ambiguity**:  
   - If no rule is established, inspect all checks (as in R20).  
   - For checks with unresolved conditions, use `inspect` and include findings if rewarded.  

3. **Submit Report:**  
   - Include **only applicable checks** (those with reward `1` or defective findings).  
   - Use `submit_report` with:  
     - `decision`: `request_changes` if any finding is defective.  
     - `approve` otherwise.  

---

#### **Notes**
- **Single example limits:** R20 does not confirm universal or conditional rules for checks A, B, C, D, E.  
- **Preserve alternatives:** For checks without clear attribute dependencies, inspect and document findings as per policy.  
- **Budget constraint:** Use ≤12 calls, prioritizing checks with established rules (e.g., F) to avoid exhaustion.  

**Cited Trajectory:** R20 (steps 1–4).
</trajectory_skill>
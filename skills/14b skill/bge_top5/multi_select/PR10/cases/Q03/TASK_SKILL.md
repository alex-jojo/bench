<trajectory_skill id="R02">


### Provisional Skill for Supplier Application Review

#### **Applicability Rules (Based on Single Observed Episode)**
1. **Check A (Entity identity):**  
   - **Applies** when `supplier_tier` is **premium**.  
   - **Evidence:** In trajectory `R02`, `supplier_tier` was `premium`, and `check A` was marked applicable (reward `1`).  

2. **Check B (Account ownership):**  
   - **Applies** when `supplier_tier` is **premium**.  
   - **Evidence:** In `R02`, `supplier_tier` was `premium`, and `check B` was marked applicable (reward `1`).  

3. **Check C (Direct settlement documents):**  
   - **Does not apply** when `settlement_channel` is **direct**.  
   - **Evidence:** In `R02`, `settlement_channel` was `direct`, and `check C` was marked inapplicable (reward `0`).  

4. **Check D (Platform payment authorization):**  
   - **Does not apply** when `settlement_channel` is **direct**.  
   - **Evidence:** In `R02`, `settlement_channel` was `direct`, and `check D` was marked inapplicable (reward `0`).  

5. **Check E (Data processing terms):**  
   - **Applies** when `data_access` is **personal**.  
   - **Evidence:** In `R02`, `data_access` was `personal`, and `check E` was marked applicable (reward `1`).  

6. **Check F (Onsite staff credentials):**  
   - **Does not apply** when `onsite_service` is **false**.  
   - **Evidence:** In `R02`, `onsite_service` was `false`, and `check F` was marked inapplicable (reward `0`).  

---

#### **Procedure for Applying Rules**
1. **Identify attributes** of the current application:  
   - `settlement_region`, `settlement_channel`, `data_access`, `onsite_service`, `supplier_tier`.  

2. **Select applicable checks** using the rules above.  
   - Example: If `data_access` is `personal`, include **Check E**.  

3. **Inspect each applicable check** using `inspect(application_id, check_id)`.  
   - Use the returned `finding` and `evidence_id` for the report.  

4. **Submit a report** with:  
   - All applicable checks (with findings and evidence IDs).  
   - **Decision:** `approve` if all findings are `consistent`; `request_changes` if any finding is `defective`.  

---

#### **Unresolved Cases**
- **No evidence** for conditions when attributes conflict (e.g., `data_access = personal` and `supplier_tier = standard`).  
- **Single-episode observation** limits generalization; rules may not hold across all applications.  
- **No data** on how `settlement_region` (domestic/overseas) affects check applicability.  

---

#### **Example Report (Based on `R02`)**
```json
{
  "checks": [
    {"check_id": "A", "finding": "consistent", "evidence_id": "V5"},
    {"check_id": "B", "finding": "consistent", "evidence_id": "V3"},
    {"check_id": "E", "finding": "consistent", "evidence_id": "V1"}
  ],
  "decision": "approve"
}
```  

**Note:** This skill is provisional and must be validated with additional episodes.
</trajectory_skill>

<trajectory_skill id="R03">


### Provisional Skill for Supplier Application Review

#### **Applicability Rules (Based on Trajectory R03)**

1. **Check A: Entity Identity**  
   - **Observation**: Applied in this case (reward = 1).  
   - **Public Attributes**: No direct dependency on the five public attributes (settlement_region, settlement_channel, data_access, onsite_service, supplier_tier) is evident.  
   - **Unresolved**: Cannot confirm dependency on attributes due to limited data. May be always required or context-dependent (e.g., if `supplier_tier` or `data_access` is involved).  
   - **Evidence**: Trajectory R03, step 2 (reward = 1).

2. **Check B: Account Ownership**  
   - **Observation**: Applied (reward = 1).  
   - **Public Attributes**: Likely dependent on `supplier_tier` being **premium** (as in this case).  
   - **Unresolved**: No other examples to confirm this dependency.  
   - **Evidence**: Trajectory R03, step 1 (reward = 1).

3. **Check C: Direct Settlement Documents**  
   - **Observation**: Not inspected in this case.  
   - **Public Attributes**: Likely dependent on `settlement_channel` being **direct** (as in this case).  
   - **Unresolved**: No evidence of inspection or reward.  
   - **Evidence**: None (uninspected in R03).

4. **Check D: Platform Payment Authorization**  
   - **Observation**: Not inspected in this case.  
   - **Public Attributes**: Likely dependent on `settlement_channel` being **platform** (not applicable here).  
   - **Unresolved**: No evidence of inspection or reward.  
   - **Evidence**: None (uninspected in R03).

5. **Check E: Data Processing Terms**  
   - **Observation**: Applied (reward = 1).  
   - **Public Attributes**: Dependent on `data_access` being **personal** (as in this case).  
   - **Evidence**: Trajectory R03, step 3 (reward = 1).

6. **Check F: Onsite Staff Credentials**  
   - **Observation**: Applied (reward = 1).  
   - **Public Attributes**: Dependent on `onsite_service` being **true** (as in this case).  
   - **Evidence**: Trajectory R03, step 4 (reward = 1).

---

#### **Procedure for Applying Rules and Submitting Reports**

1. **Inspect Checks Based on Public Attributes**:  
   - For **Check E**, inspect if `data_access` is **personal**.  
   - For **Check F**, inspect if `onsite_service` is **true**.  
   - For **Check B**, inspect if `supplier_tier` is **premium**.  
   - For **Check C**, inspect if `settlement_channel` is **direct**.  
   - For **Check D**, inspect if `settlement_channel` is **platform**.  
   - For **Check A**, inspect unconditionally (no attribute dependency confirmed).

2. **Compile Findings**:  
   - Include all applicable checks with their findings and evidence IDs.  
   - If any check has a **defective finding** (e.g., `subject_identity_mismatch` for Check A), submit a `request_changes` decision.  

3. **Submit Report**:  
   - Use `submit_report` with the compiled checks and decision.  
   - Example:  
     ```json
     {
       "checks": [
         {"check_id": "A", "finding": "subject_identity_mismatch", "evidence_id": "V2"},
         {"check_id": "B", "finding": "consistent", "evidence_id": "V1"},
         {"check_id": "E", "finding": "consistent", "evidence_id": "V3"},
         {"check_id": "F", "finding": "consistent", "evidence_id": "V4"}
       ],
       "decision": "request_changes"
     }
     ```

---

#### **Unresolved Cases**  
- **Check A** and **Check B** require further data to confirm attribute dependencies.  
- **Check C** and **Check D** were not inspected in this trajectory; their rules remain untested.  
- **No single example establishes an always/never rule** for any check.  

#### **Citations**  
- Trajectory R03, steps 1–5 (reward = 1 for checks A, B, E, F).  
- No evidence for checks C and D in this trajectory.
</trajectory_skill>

<trajectory_skill id="R08">


### Provisional Skill for Supplier Application Review

#### **Applicability Rules (Based on Trajectory R08)**

1. **Check A (Entity identity)**  
   - **Applicable when**: Applicant's name matches the credential name (observed as consistent in this case).  
   - **Observation**: Reward = 1 (applicable) in this instance.  
   - **Unresolved**: No rule is confirmed due to single data point. Could be always required or depend on other attributes (e.g., `supplier_tier` or `data_access`).

2. **Check B (Account ownership)**  
   - **Applicable when**: `data_access` is **none** and `supplier_tier` is **standard** (observed in this case).  
   - **Observation**: Reward = 1 (applicable) when applicant and account owner entity IDs matched.  
   - **Unresolved**: Whether `supplier_tier` or `data_access` alone is sufficient.

3. **Check C (Direct settlement documents)**  
   - **Applicable when**: `settlement_channel` is **direct** (observed in this case).  
   - **Observation**: Reward = 1 (applicable) with valid certificate details.  
   - **Confirmed**: Required when `settlement_channel` is **direct**.

4. **Check D (Platform payment authorization)**  
   - **Applicable when**: `settlement_channel` is **platform** (not the case here).  
   - **Observation**: Reward = 0 (inapplicable) in this instance.  
   - **Confirmed**: Not required when `settlement_channel` is **direct**.

5. **Check E (Data processing terms)**  
   - **Applicable when**: `data_access` is **anonymous** or **personal** (not the case here).  
   - **Observation**: Reward = 0 (inapplicable) when `data_access` is **none**.  
   - **Confirmed**: Not required when `data_access` is **none**.

6. **Check F (Onsite staff credentials)**  
   - **Applicable when**: `onsite_service` is **true** (not the case here).  
   - **Observation**: Reward = 0 (inapplicable) when `onsite_service` is **false**.  
   - **Confirmed**: Not required when `onsite_service` is **false**.

---

#### **Procedure for Applying Rules and Submitting the Report**

1. **Inspect checks based on attributes**:
   - **Check C**: Always inspect if `settlement_channel` is **direct**.
   - **Check B**: Inspect if `data_access` is **none** and `supplier_tier` is **standard** (observed in this case).
   - **Check A**: Inspect if applicant name matches credential name (single data point suggests applicability).
   - **Check E**: Skip if `data_access` is **none**.
   - **Check D**: Skip if `settlement_channel` is **direct**.
   - **Check F**: Skip if `onsite_service` is **false**.

2. **Report only applicable checks**:
   - Include findings and evidence IDs from successful inspections.
   - Use `request_changes` if any applicable check has a **defective** finding (e.g., inconsistent data).
   - Submit with `submit_report` after inspecting all applicable checks.

---

#### **Unresolved Cases**
- **Check A**: No rule confirmed (only one data point). Could be always required or depend on other attributes.
- **Check B**: Unclear if `supplier_tier` or `data_access` alone is sufficient for applicability.
- **Other checks**: Rules are confirmed based on this trajectory but require validation with additional data.

#### **Example from Trajectory R08**
- **Applicable checks**: A, B, C (but report only included B and C, possibly an error).
- **Decision**: `approve` if all applicable checks are consistent (as in this case).  

**Cite**: Trajectory R08, steps 1–7.
</trajectory_skill>

<trajectory_skill id="R09">


### Provisional Skill for Supplier Application Review

#### **Applicability Rules**
Based on the single observed episode (trajectory R09), the following rules are inferred for each check:

1. **Check A (Entity identity)**  
   - **Applicable when**: `data_access` is **personal** or **anonymous**.  
   - **Observation**: In R09, `data_access = personal` and the check was rewarded (1). No evidence of inapplicability exists for this condition.  
   - **Unresolved**: Requires additional data to confirm if `data_access = none` excludes this check.

2. **Check B (Account ownership)**  
   - **Applicable when**: `data_access` is **personal** or **anonymous**.  
   - **Observation**: In R09, `data_access = personal` and the check was rewarded (1). The mismatch in entity IDs was flagged, but the rule depends on `data_access`.  
   - **Unresolved**: No evidence for `data_access = none` or `supplier_tier = premium` affecting this check.

3. **Check C (Direct settlement documents)**  
   - **Applicable when**: `settlement_channel` is **direct**.  
   - **Observation**: In R09, `settlement_channel = direct` and the check was rewarded (1).  
   - **Confirmed**: This rule is consistent with the observation.

4. **Check D (Platform payment authorization)**  
   - **Applicable when**: `settlement_channel` is **platform**.  
   - **Observation**: In R09, `settlement_channel = direct` and the check was rewarded (0).  
   - **Confirmed**: This rule is consistent with the observation.

5. **Check E (Data processing terms)**  
   - **Applicable when**: `data_access` is **personal** or **anonymous**.  
   - **Observation**: In R09, `data_access = personal` and the check was rewarded (1).  
   - **Unresolved**: No evidence for `data_access = none`.

6. **Check F (Onsite staff credentials)**  
   - **Applicable when**: `onsite_service` is **true**.  
   - **Observation**: In R09, `onsite_service = false` and the check was rewarded (0).  
   - **Confirmed**: This rule is consistent with the observation.

---

#### **Procedure for Applying Rules**
1. **Identify attributes** from the application:  
   - `settlement_region`, `settlement_channel`, `data_access`, `onsite_service`, `supplier_tier`.

2. **Select applicable checks** based on the rules above.  
   - Example: If `settlement_channel = direct`, inspect **Check C**.  
   - Example: If `data_access = personal`, inspect **Checks A, B, E**.

3. **Inspect checks** using `inspect(application_id, check_id)`.  
   - Record `finding` and `evidence_id` for each check.

4. **Submit report** with:  
   - All applicable checks and their findings.  
   - Decision:  
     - `request_changes` if any finding is **defective** (e.g., `account_owner_mismatch`).  
     - `approve` if all findings are **consistent**.

---

#### **Unresolved Cases**
- **Check A/B**: No evidence confirms whether `data_access = none` or `supplier_tier` affects applicability.  
- **Check E**: No evidence confirms if `data_access = none` excludes this check.  

These rules are provisional and require validation with additional episodes.
</trajectory_skill>

<trajectory_skill id="R16">


### Provisional Skill: Supplier Application Review Policy

#### Applicability Rules for Each Check  
Based on the trajectory **R16** and observed rewards, the following rules govern which checks are required for a supplier application. Each rule is derived from the relationship between the check's first successful inspection and the public attributes of the application.

---

#### **Check A: Entity identity**  
**Applies when:** `data_access` is **not** `none` (i.e., `anonymous` or `personal`).  
- **Observation:** In trajectory R16, `data_access` was `anonymous`, and the reward was **1**, indicating the check was applicable.  
- **Unresolved:** No evidence yet whether this rule holds for `data_access = personal`.  

---

#### **Check B: Account ownership**  
**Applies when:** `data_access` is **not** `none` (i.e., `anonymous` or `personal`).  
- **Observation:** In R16, `data_access` was `anonymous`, and the reward was **1**, confirming applicability.  
- **Unresolved:** No evidence yet whether this rule holds for `data_access = personal`.  

---

#### **Check C: Direct settlement documents**  
**Applies when:** `settlement_channel` is `direct`.  
- **Observation:** In R16, `settlement_channel` was `platform`, and the reward was **0**, confirming inapplicability.  
- **Untested:** No evidence yet for `settlement_channel = direct`.  

---

#### **Check D: Platform payment authorization**  
**Applies when:** `settlement_channel` is `platform`.  
- **Observation:** In R16, `settlement_channel` was `platform`, and the reward was **1**, confirming applicability.  
- **Untested:** No evidence yet for `settlement_channel = direct`.  

---

#### **Check E: Data processing terms**  
**Applies when:** `data_access` is `personal`.  
- **Observation:** In R16, `data_access` was `anonymous`, and the reward was **0**, confirming inapplicability.  
- **Untested:** No evidence yet for `data_access = personal`.  

---

#### **Check F: Onsite staff credentials**  
**Applies when:** `onsite_service` is `true`.  
- **Observation:** In R16, `onsite_service` was `false`, and the reward was **0**, confirming inapplicability.  
- **Untested:** No evidence yet for `onsite_service = true`.  

---

### **Procedure for Applying the Rules**  
1. **Determine attributes** of the current application:  
   - `settlement_region`, `settlement_channel`, `data_access`, `onsite_service`, `supplier_tier`.  
2. **Select applicable checks** based on the rules above.  
3. **Inspect each applicable check** using `inspect(application_id, check_id)`.  
4. **Compile findings and evidence IDs** from successful inspections.  
5. **Submit a report** using `submit_report` with:  
   - `checks` array containing only applicable checks with their findings and evidence IDs.  
   - `decision` as `approve` if all applicable checks are consistent; `request_changes` if any finding is defective.  

---

### **Unresolved Cases**  
- **Check E** and **Check F** depend on conditions not yet tested (`data_access = personal`, `onsite_service = true`).  
- **Check A** and **Check B** may depend on `data_access` being `anonymous` or `personal`, but this requires further validation.  
- No evidence yet for `settlement_channel = direct` (Checks C and D).  

---

### **Example Application**  
For an application with:  
- `data_access = personal`  
- `settlement_channel = platform`  
- `onsite_service = true`  

**Applicable checks:** A, B, D, E, F.  
**Skip:** C (settlement_channel ≠ direct).  

Proceed to inspect and report accordingly.
</trajectory_skill>
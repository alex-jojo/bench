<trajectory_skill id="R03">


### Provisional Skill for Supplier Review Checks

**Observed Conditions and Applicability Rules:**

1. **Check C (Direct settlement documents):**  
   - **Applicable when:** `settlement_channel == "direct"`  
   - **Observation:** In trajectory R03, `settlement_channel` was `"direct"`, and the check was applicable (reward 1).  
   - **Unconfirmed:** Whether `settlement_channel == "platform"` excludes this check.  

2. **Check E (Data processing terms):**  
   - **Applicable when:** `data_access != "none"` (i.e., `"anonymous"` or `"personal"`)  
   - **Observation:** In trajectory R03, `data_access == "anonymous"`, and the check was applicable (reward 1).  
   - **Unconfirmed:** Whether `data_access == "none"` excludes this check.  

3. **Check F (Onsite staff credentials):**  
   - **Applicable when:** `onsite_service == true`  
   - **Observation:** In trajectory R03, `onsite_service == true`, and the check was applicable (reward 1).  
   - **Unconfirmed:** Whether `onsite_service == false` excludes this check.  

4. **Checks A (Entity identity) and B (Account ownership):**  
   - **Applicable in this case but conditions unknown.**  
   - **Observation:** Both checks were inspected in trajectory R03, but no attributes were explicitly tied to their applicability.  
   - **Unconfirmed:** Whether these checks are always required, or if they depend on attributes like `supplier_tier` (e.g., `"premium"` in this case).  

5. **Check D (Platform payment authorization):**  
   - **Not tested in this trajectory.**  
   - **Unconfirmed:** No evidence to determine conditions for applicability.  

---

### Procedure for Applying Rules and Submitting Reports

1. **Identify attributes** from the application:  
   - `settlement_region`, `settlement_channel`, `data_access`, `onsite_service`, `supplier_tier`.

2. **Determine applicable checks** based on observed rules:  
   - **Always include** checks A and B (tentatively).  
   - **Include check C** if `settlement_channel == "direct"`.  
   - **Include check E** if `data_access != "none"`.  
   - **Include check F** if `onsite_service == true`.  
   - **Skip check D** unless evidence emerges for its conditions.  

3. **Execute inspections** for applicable checks using `inspect(application_id, check_id)`.  
4. **Compile findings** and `evidence_id` from successful inspections.  
5. **Submit report** with `submit_report(application_id, report)`, including:  
   - All applicable checks with their findings and evidence IDs.  
   - Decision: `approve` if all findings are consistent; `request_changes` if any finding is defective (e.g., `onsite_qualification_invalid`).  

---

### Notes on Unresolved Cases

- **Checks A and B** may be required by default or depend on unobserved attributes (e.g., `supplier_tier`). Further data is needed to confirm.  
- **Check D** remains untested and requires additional examples to infer its conditions.  
- **No single example** establishes an "always" or "never" rule. For instance, check C may be required for `settlement_channel == "direct"`, but this must be validated across other applications.  

**Trajectory Reference:**  
- Trajectory R03 (steps 1–5) confirms applicability of checks C, E, and F under the observed conditions.
</trajectory_skill>

<trajectory_skill id="R08">


### Provisional Skill for Supplier Review Checks

**Based on Trajectory R08 (Application P1):**  
Observations establish the following applicability rules for checks A–F. Each rule is inferred from the first successful inspection and its reward (1 = applicable, 0 = inapplicable). Unresolved conditions are noted where evidence is insufficient.

---

#### **Check A: Entity identity**  
- **Applicability:** Always required.  
- **Evidence:** Reward = 1 (applies).  
- **Observation:** No attributes influence this check (e.g., `supplier_tier`, `data_access`).  
- **Unresolved:** No counterexamples in this trajectory.  

---

#### **Check B: Account ownership**  
- **Applicability:** Always required.  
- **Evidence:** Reward = 1 (applies).  
- **Observation:** No attributes (e.g., `settlement_region`, `onsite_service`) affect this check.  
- **Unresolved:** No counterexamples in this trajectory.  

---

#### **Check C: Direct settlement documents**  
- **Applicability:** Required only if `settlement_region = domestic` **and** `settlement_channel = direct`.  
- **Evidence:** Reward = 0 (inapplicable) in this case, where `settlement_region = overseas` and `settlement_channel = direct`.  
- **Unresolved:** No other examples to confirm if `settlement_region = domestic` triggers this check.  

---

#### **Check D: Platform payment authorization**  
- **Applicability:** Required only if `settlement_channel = platform`.  
- **Evidence:** Reward = 0 (inapplicable) in this case, where `settlement_channel = direct`.  
- **Unresolved:** No examples where `settlement_channel = platform` to confirm this rule.  

---

#### **Check E: Data processing terms**  
- **Applicability:** Required if `data_access = personal` **or** `data_access = anonymous`.  
- **Evidence:** Reward = 1 (applies) in this case (`data_access = personal`).  
- **Unresolved:** No examples where `data_access = none` to confirm inapplicability.  

---

#### **Check F: Onsite staff credentials**  
- **Applicability:** Required if `onsite_service = true`.  
- **Evidence:** Reward = 1 (applies) in this case (`onsite_service = true`).  
- **Unresolved:** No examples where `onsite_service = false` to confirm inapplicability.  

---

### **Procedure for Applying Rules**  
1. **Inspect checks** based on the inferred rules:  
   - Always inspect **A, B, E, F** (no attribute conditions).  
   - Inspect **C** only if `settlement_region = domestic` and `settlement_channel = direct`.  
   - Inspect **D** only if `settlement_channel = platform`.  

2. **Submit report** with findings for all applicable checks.  
   - If any check has a **defective finding** (e.g., inconsistent data), set `decision = request_changes`.  
   - Otherwise, set `decision = approve`.  

3. **Preserve alternative explanations** for unresolved conditions (e.g., `data_access = none`, `settlement_region = domestic` for Check C).  

---

### **Unresolved Cases**  
- **Check C:** No evidence confirms applicability when `settlement_region = domestic`.  
- **Check D:** No evidence confirms applicability when `settlement_channel = platform`.  
- **Check E/F:** No evidence confirms inapplicability when `data_access = none` or `onsite_service = false`.  

**Note:** These rules are provisional and must be validated with additional trajectories.
</trajectory_skill>

<trajectory_skill id="R15">


### Provisional Skill for Supplier Application Review

#### **Applicability Rules (Based on Trajectory R15)**

1. **Check A (Entity identity)**  
   - **Observation**: Applied in this case (reward=1).  
   - **Conditions**: Likely triggered by `settlement_region: overseas` and `settlement_channel: direct`.  
   - **Evidence**: The mismatch in applicant name/credential was flagged, but this does not confirm the rule. Requires more data to validate.  
   - **Unresolved**: Whether this rule applies only to overseas settlements or also to domestic ones.

2. **Check B (Account ownership)**  
   - **Observation**: Applied in this case (reward=1).  
   - **Conditions**: Likely triggered by `supplier_tier: premium`.  
   - **Evidence**: Consistent entity IDs were found, but no other examples exist to confirm this dependency.  
   - **Unresolved**: Whether this applies to all tiers or only premium.

3. **Check C (Direct settlement documents)**  
   - **Observation**: Not inspected in this trajectory.  
   - **Hypothesis**: Likely required when `settlement_channel: direct` (as in this case).  
   - **Unresolved**: No evidence to confirm this rule.

4. **Check D (Platform payment authorization)**  
   - **Observation**: Not inspected in this trajectory.  
   - **Hypothesis**: Likely required when `settlement_channel: platform`.  
   - **Unresolved**: No evidence to confirm this rule.

5. **Check E (Data processing terms)**  
   - **Observation**: Applied in this case (reward=1).  
   - **Conditions**: Likely triggered by `data_access: personal`.  
   - **Evidence**: Terms were present, but the rule may also apply to `data_access: anonymous`.  
   - **Unresolved**: Whether this applies to all data_access levels.

6. **Check F (Onsite staff credentials)**  
   - **Observation**: Applied in this case (reward=1).  
   - **Conditions**: Triggered by `onsite_service: true`.  
   - **Evidence**: Consistent credentials were found.  
   - **Confirmed**: This rule is likely valid.

---

#### **Procedure for Applying Rules**

1. **Inspect Checks Based on Attributes**:  
   - Use the public attributes (`settlement_region`, `settlement_channel`, `data_access`, `onsite_service`, `supplier_tier`) to determine which checks to inspect.  
   - For example:  
     - If `onsite_service: true`, inspect **Check F**.  
     - If `data_access: personal`, inspect **Check E**.  
     - If `supplier_tier: premium`, inspect **Check B**.  

2. **Submit Report**:  
   - Include only checks that were successfully inspected (with `reward=1` or `reward=0` for defective material).  
   - Use the findings and evidence IDs from each inspection.  
   - If any check has a **defective finding** (e.g., `subject_identity_mismatch`), submit `request_changes`.  

---

#### **Unresolved Cases**  
- **Check A**: Requires more examples to confirm dependency on `settlement_region` and `settlement_channel`.  
- **Check B**: Unclear if it applies only to `supplier_tier: premium`.  
- **Check C and D**: No evidence from this trajectory; rules remain hypothetical.  
- **Check E**: Need to verify if it applies to `data_access: anonymous` as well.  

**Note**: This skill is provisional. Always validate with additional trajectories and avoid assuming rules not explicitly supported by evidence.
</trajectory_skill>

<trajectory_skill id="R16">


### Provisional Skill for Supplier Application Review

#### **Applicability Rules Derived from Trajectory R16**
1. **Check E (Data processing terms)**  
   - **Applies when**: `data_access == "personal"`  
   - **Observation**: In this case, `data_access` was `"personal"`, and the check was marked applicable (`reward: 1`). The evidence confirmed all required terms were present.  
   - **Untested Possibility**: Could apply to other `data_access` tiers (e.g., `anonymous`) if the policy allows, but no evidence exists for this.  
   - **Ruled Out**: Not applicable when `data_access` is `"none"` (no evidence for this condition).

2. **Check F (Onsite staff credentials)**  
   - **Applies when**: `onsite_service == true`  
   - **Observation**: In this case, `onsite_service == false`, and the check was inapplicable (`reward: 0`).  
   - **Untested Possibility**: Could apply if `onsite_service == true`, but this remains untested.  
   - **Ruled Out**: Not applicable when `onsite_service == false` (confirmed by this trajectory).

3. **Check D (Platform payment authorization)**  
   - **Applies when**: `settlement_channel == "platform"`  
   - **Observation**: In this case, `settlement_channel == "direct"`, and the check was inapplicable (`reward: 0`).  
   - **Untested Possibility**: Could apply if `settlement_channel == "platform"` (no evidence for this condition).  
   - **Ruled Out**: Not applicable when `settlement_channel == "direct"` (confirmed by this trajectory).

4. **Check C (Direct settlement documents)**  
   - **Applies when**: `settlement_channel == "direct"`  
   - **Observation**: In this case, `settlement_channel == "direct"`, but the check was inapplicable (`reward: 0`).  
   - **Untested Possibility**: Could apply under other conditions (e.g., `settlement_region == "overseas"`), but no evidence exists.  
   - **Ruled Out**: Not applicable in this case, but this may not generalize without further testing.

5. **Check A (Entity identity)**  
   - **Observation**: `reward: 1` (applicable), but no direct attribute correlation was observed.  
   - **Untested Possibility**: Could depend on `supplier_tier == "premium"` (as in this case) or `data_access == "personal"` (also true here).  
   - **Ruled Out**: No conditions ruled out; insufficient data to determine dependency.

6. **Check B (Account ownership)**  
   - **Observation**: `reward: 1` (applicable), but no direct attribute correlation was observed.  
   - **Untested Possibility**: Could depend on `supplier_tier == "premium"` (as in this case) or `data_access == "personal"` (also true here).  
   - **Ruled Out**: No conditions ruled out; insufficient data to determine dependency.

---

#### **Procedure for Applying Rules**
1. **Identify Application Attributes**:  
   Use `settlement_region`, `settlement_channel`, `data_access`, `onsite_service`, and `supplier_tier` to determine check applicability.

2. **Select Applicable Checks**:  
   - **Always required**: None (no rule confirmed).  
   - **Conditional**:  
     - Apply **Check E** if `data_access == "personal"`.  
     - Apply **Check F** if `onsite_service == true`.  
     - Apply **Check D** if `settlement_channel == "platform"`.  
     - Apply **Check C** if `settlement_channel == "direct"` (but note this may require further validation).  
     - **Check A** and **Check B** are untested; apply if no conflicting evidence exists.

3. **Submit Report**:  
   Include only checks marked applicable by the above rules. Use findings and evidence IDs from inspections. If any applicable check has a defective finding, submit `request_changes`; otherwise, submit `approve`.

---

#### **Unresolved Cases**
- **Check A and B**: No attribute dependency confirmed; may require additional data.  
- **Check C**: Confirmed inapplicable in this case, but dependency unclear.  
- **Check D**: Confirmed inapplicable in this case, but dependency unclear.  

**Cite**: Trajectory R16, steps 1–6 (evidence IDs V1–V6).
</trajectory_skill>

<trajectory_skill id="R19">


### Provisional Skill for Supplier Review Checks

#### **Applicability Rules**
Each check's applicability depends on the public attributes of the application. Observations from trajectory **R19** (application `P1`) establish the following rules:

1. **Check A (Entity identity)**  
   - **Applicable when**: `data_access` is **personal** **and** `supplier_tier` is **premium**.  
   - **Observation**: In R19, `data_access` was personal and `supplier_tier` was premium. The first inspection of A earned **reward 1**, indicating applicability.  
   - **Unresolved**: No other examples confirm this combination is sufficient or necessary.

2. **Check B (Account ownership)**  
   - **Applicable when**: `data_access` is **personal** **and** `supplier_tier` is **premium**.  
   - **Observation**: In R19, the same attributes as Check A applied. The first inspection of B earned **reward 1**, confirming applicability.  
   - **Unresolved**: No other examples confirm this combination.

3. **Check C (Direct settlement documents)**  
   - **Applicable when**: `settlement_channel` is **direct**.  
   - **Observation**: In R19, `settlement_channel` was direct. The first inspection of C earned **reward 1**, confirming applicability.  
   - **Unresolved**: No evidence for other conditions (e.g., platform).

4. **Check D (Platform payment authorization)**  
   - **Applicable when**: `settlement_channel` is **platform**.  
   - **Observation**: In R19, `settlement_channel` was direct. The first inspection of D earned **reward 0**, indicating inapplicability.  
   - **Unresolved**: No evidence for other conditions.

5. **Check E (Data processing terms)**  
   - **Applicable when**: `data_access` is **personal**.  
   - **Observation**: In R19, `data_access` was personal. The first inspection of E earned **reward 1**, confirming applicability.  
   - **Unresolved**: No evidence for other conditions (e.g., anonymous data).

6. **Check F (Onsite staff credentials)**  
   - **Applicable when**: `onsite_service` is **true**.  
   - **Observation**: In R19, `onsite_service` was false. The first inspection of F earned **reward 0**, indicating inapplicability.  
   - **Unresolved**: No evidence for other conditions.

---

#### **Procedure for Applying the Rules**
1. **Identify the application's public attributes** (`settlement_region`, `settlement_channel`, `data_access`, `onsite_service`, `supplier_tier`).  
2. **Map checks to attributes** based on the above rules.  
3. **Inspect only applicable checks** using `inspect(application_id, check_id)`.  
4. **Submit a report** with:  
   - All applicable checks (with their `finding` and `evidence_id`).  
   - A decision of **approve** if all findings are consistent; **request_changes** if any finding is defective.  

---

#### **Example Application (R19)**  
- **Attributes**:  
  - `settlement_channel`: direct → **Check C** applies.  
  - `data_access`: personal → **Checks E** applies.  
  - `supplier_tier`: premium and `data_access`: personal → **Checks A and B** apply.  
  - `onsite_service`: false → **Check F** does not apply.  
  - `settlement_channel`: direct → **Check D** does not apply.  

- **Report**:  
  ```json
  {
    "checks": [
      {"check_id": "A", "finding": "consistent", "evidence_id": "V6"},
      {"check_id": "B", "finding": "account_owner_mismatch", "evidence_id": "V4"},
      {"check_id": "C", "finding": "consistent", "evidence_id": "V5"},
      {"check_id": "E", "finding": "consistent", "evidence_id": "V3"}
    ],
    "decision": "request_changes"
  }
  ```  

- **Outcome**: `task_success` was **false** (due to `account_owner_mismatch` in B), but the report was correctly submitted with all applicable checks.

---

#### **Unresolved Cases**
- **Check A and B**: The combination of `data_access` (personal) and `supplier_tier` (premium) is sufficient for applicability, but no evidence confirms it is necessary.  
- **Check D**: No examples confirm applicability when `settlement_channel` is platform.  
- **Check F**: No examples confirm applicability when `onsite_service` is true.  

> **Note**: This skill is provisional and must be validated against additional trajectories to confirm or refine these rules.
</trajectory_skill>
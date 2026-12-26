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

<trajectory_skill id="R17">


### Provisional Skill for Supplier Application Review

#### **Applicability Rules Derived from Trajectory R17**
1. **Check F (Onsite Staff Credentials)**  
   - **Applies when**: `onsite_service` is **true**.  
   - **Observation**: In trajectory R17, `onsite_service: true` triggered the inspection of Check F, which was marked as applicable (`reward: 1`). The finding was "consistent" with valid employer and credential data.  
   - **Unresolved**: No evidence of inapplicability when `onsite_service: false`.  

2. **Check E (Data Processing Terms)**  
   - **Applies when**: `data_access` is **personal** (not tested here).  
   - **Observation**: In R17, `data_access: anonymous` still required Check E (reward: 1). The finding was "consistent" with all terms present.  
   - **Unresolved**: Unclear if `data_access: none` would exclude this check.  

3. **Check B (Account Ownership)**  
   - **Applies when**: Unknown (no attributes explicitly tied to this check in the public data).  
   - **Observation**: Inspected in R17 with `reward: 1`, but the public attributes (`supplier_name`, `settlement_region`, etc.) do not directly map to this check’s logic.  
   - **Unresolved**: No attributes clearly trigger this check.  

4. **Check A (Entity Identity)**  
   - **Applies when**: Unknown (no attributes explicitly tied to this check in the public data).  
   - **Observation**: Inspected in R17 with `reward: 1`, but the public attributes do not directly map to this check’s logic.  
   - **Unresolved**: No attributes clearly trigger this check.  

5. **Checks C and D (Direct Settlement Documents, Platform Payment Authorization)**  
   - **Applies when**: Unknown.  
   - **Observation**: Not inspected in R17.  
   - **Unresolved**: No evidence to determine conditions for applicability.  

---

#### **Procedure for Applying Rules**
1. **Inspect Check F** if `onsite_service: true`.  
2. **Inspect Check E** regardless of `data_access` (requires further testing to confirm dependency).  
3. **Inspect Checks A and B** (no attribute-based conditions observed; always required?).  
4. **Skip Checks C and D** unless evidence shows dependency on `settlement_channel` or `settlement_region`.  

---

#### **Report Submission**
Include all applicable checks from above, using findings and evidence IDs from inspections. If any check returns a defective finding (e.g., "inconsistent"), submit `request_changes`. Otherwise, approve.  

**Example Report for R17**:  
```json
{
  "checks": [
    {"check_id": "A", "finding": "consistent", "evidence_id": "V1"},
    {"check_id": "B", "finding": "consistent", "evidence_id": "V4"},
    {"check_id": "E", "finding": "consistent", "evidence_id": "V3"},
    {"check_id": "F", "finding": "consistent", "evidence_id": "V2"}
  ],
  "decision": "approve"
}
```  

**Unresolved Cases**:  
- Rules for Checks A, B, C, D require additional trajectories to confirm dependencies on public attributes.  
- `data_access: none` may exclude Check E (untested).  
- `settlement_channel: direct` may trigger Check C (untested).  

**Citations**:  
- Trajectory R17, steps 1–5 (all checks A, B, E, F rewarded with `1`).  
- No evidence for inapplicability of Checks A/B/C/D.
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
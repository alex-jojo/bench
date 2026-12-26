<trajectory_skill id="R01">


### Provisional Skill for Supplier Application Review

#### Observed Applicability Rules (from R01, steps 1–3):
1. **Check D (Platform payment authorization)** applies **if** `settlement_channel == "platform"`.  
   - **Evidence**: In R01, `settlement_channel` was "platform", and inspection of D returned reward `1` (applicable).  
   - **Unresolved**: No evidence for when `settlement_channel == "direct"` (check C might be relevant here, but untested).

2. **Check E (Data processing terms)** applies **if** `data_access != "none"`.  
   - **Evidence**: In R01, `data_access == "anonymous"`, and inspection of E returned reward `1` (applicable).  
   - **Unresolved**: No evidence for `data_access == "personal"` (could also trigger E, but untested).

3. **Check B (Account ownership)** was applied (reward `1`), but **no attributes** directly link to its condition.  
   - **Unresolved**: No clear dependency on `supplier_tier`, `settlement_region`, or other attributes. May require further testing.

---

#### Untested Checks (No Observations in R01):
- **Check A (Entity identity)**: No inspection or reward data.  
- **Check C (Direct settlement documents)**: No inspection or reward data.  
- **Check F (Onsite staff credentials)**: `onsite_service == true` in R01, but no inspection. May be required for `onsite_service == true`, but untested.

---

#### Policy Constraints:
- Each check depends on **at most two attributes** (e.g., `settlement_channel` for D, `data_access` for E).  
- **No attribute** (e.g., `supplier_tier`) was confirmed to trigger any check in this episode.  
- **Material validity** (e.g., defective documents) does not override applicability rules (e.g., a defective check can still be applicable).

---

#### Procedure for Future Applications:
1. **Inspect D** if `settlement_channel == "platform"`.  
2. **Inspect E** if `data_access != "none"`.  
3. **Inspect B** (always or conditionally) if further data confirms its dependency (e.g., on `supplier_tier`).  
4. **Skip A, C, F** unless attributes like `onsite_service == true` or `settlement_channel == "direct"` are present.  
5. **Submit report** with findings for applicable checks. If any finding is **defective**, use `request_changes`; otherwise, `approve`.

---

#### Limitations:
- **Single-episode data** limits rule generalization (e.g., D and E may apply to other attribute combinations).  
- **No evidence** for checks A, C, F.  
- **No conflict** between observations and policy constraints (e.g., no check depends on more than two attributes).  

**Cite**: R01 (steps 1–3).
</trajectory_skill>

<trajectory_skill id="R02">


### Provisional Skill for Supplier Application Review

#### **Applicability Rules**
Based on the observed trajectory (R02), the following rules govern check applicability:

1. **Check A (Entity identity)**  
   - **Applies when**: The supplier's name is provided (always the case in applications).  
   - **Observation**: Applied in R02 with reward `1` (finding: `consistent`).  
   - **Unresolved**: No evidence of conditional applicability (e.g., based on `supplier_tier` or `settlement_region`).  

2. **Check B (Account ownership)**  
   - **Applies when**: The account owner's entity ID is present (always the case).  
   - **Observation**: Applied in R02 with reward `1` (finding: `consistent`).  
   - **Unresolved**: No evidence of conditions (e.g., `settlement_region` or `supplier_tier`).  

3. **Check C (Direct settlement documents)**  
   - **Applies when**: `settlement_channel` is **direct**.  
   - **Observation**: Applied in R02 (reward `1`, `settlement_channel: direct`).  
   - **Evidence**: `settlement_channel` directly determines applicability.  

4. **Check D (Platform payment authorization)**  
   - **Applies when**: `settlement_channel` is **platform**.  
   - **Observation**: Applied in R02 but rewarded `0` (finding: `consistent`).  
   - **Evidence**: `settlement_channel: direct` rules out applicability.  

5. **Check E (Data processing terms)**  
   - **Applies when**: `data_access` is **anonymous** or **personal** (not **none**).  
   - **Observation**: Applied in R02 (reward `1`, `data_access: anonymous`).  
   - **Evidence**: `data_access` determines applicability.  

6. **Check F (Onsite staff credentials)**  
   - **Applies when**: `onsite_service` is **true**.  
   - **Observation**: Applied in R02 (reward `1`, `onsite_service: true`).  
   - **Evidence**: `onsite_service` directly determines applicability.  

---

#### **Procedure for Applying Rules**
1. **Identify attributes** from the application:  
   - `settlement_channel`, `data_access`, `onsite_service`.  

2. **Apply checks** based on the rules above:  
   - Always apply **A** and **B** (no attribute conditions observed).  
   - Apply **C** if `settlement_channel: direct`.  
   - Apply **D** if `settlement_channel: platform`.  
   - Apply **E** if `data_access: anonymous` or `personal`.  
   - Apply **F** if `onsite_service: true`.  

3. **Submit report** with findings and evidence IDs from inspections.  
   - Use `request_changes` if any finding is defective (e.g., **F** in R02: `onsite_qualification_invalid`).  

---

#### **Unresolved Cases**
- **Check A/B**: No attribute conditions observed to determine applicability.  
- **Check D**: Only one example (non-applicable) available; need more data to confirm rule.  

---

#### **Example Application**
For an application with:  
- `settlement_channel: direct`,  
- `data_access: anonymous`,  
- `onsite_service: true`,  
- `supplier_tier: premium`,  

**Required checks**: A, B, C, E, F.  
**Skip**: D (due to `settlement_channel: direct`).  

**Decision**: `request_changes` if any finding is defective (e.g., **F**).  

--- 

**Cited Trajectory**: R02 (steps 1–7).
</trajectory_skill>

<trajectory_skill id="R03">


### Provisional Skill for Supplier Application Review

#### **Applicability Rules from Trajectory R03**
**Trajectory ID:** R03  
**Application Attributes:**  
- `settlement_region`: domestic  
- `settlement_channel`: platform  
- `data_access`: anonymous  
- `onsite_service`: false  
- `supplier_tier`: premium  

---

#### **Check A: Entity identity**  
- **Observation:** Applied and rewarded `1` (finding: consistent).  
- **Attributes:** No public attributes directly relate to entity name verification.  
- **Unresolved Condition:** Cannot determine applicability rules from this single example. May require further data.  

---

#### **Check B: Account ownership**  
- **Observation:** Applied and rewarded `1` (finding: consistent).  
- **Attributes:**  
  - `settlement_region`: domestic  
  - `settlement_channel`: platform  
- **Inferred Rule:** Likely required when **`settlement_region` is domestic AND `settlement_channel` is platform**.  
- **Untested Possibility:** May also apply to other combinations (e.g., overseas + direct).  

---

#### **Check C: Direct settlement documents**  
- **Observation:** Applied and rewarded `0` (finding: consistent).  
- **Attributes:**  
  - `settlement_channel`: platform  
- **Inferred Rule:** **Not required** when `settlement_channel` is **platform**.  
- **Evidence Rules Out:** Applicability when `settlement_channel` is platform.  
- **Untested Possibility:** May apply if `settlement_channel` is **direct**.  

---

#### **Check D: Platform payment authorization**  
- **Observation:** Applied and rewarded `1` (finding: consistent).  
- **Attributes:**  
  - `settlement_channel`: platform  
- **Inferred Rule:** Required when **`settlement_channel` is platform**.  
- **Unresolved Condition:** No evidence for other `settlement_channel` values (e.g., direct).  

---

#### **Check E: Data processing terms**  
- **Observation:** Applied and rewarded `1` (finding: consistent).  
- **Attributes:**  
  - `data_access`: anonymous  
- **Inferred Rule:** Required when **`data_access` is not "none"** (i.e., anonymous or personal).  
- **Unresolved Condition:** No evidence for `data_access` = "none".  

---

#### **Check F: Onsite staff credentials**  
- **Observation:** Not inspected.  
- **Attributes:**  
  - `onsite_service`: false  
- **Inferred Rule:** **Not required** when `onsite_service` is **false**.  
- **Untested Possibility:** May apply if `onsite_service` is **true**.  

---

### **Procedure for Future Applications**
1. **Check A:** Always inspect, but no rule derived from this data.  
2. **Check B:** Apply if `settlement_region` = domestic **AND** `settlement_channel` = platform.  
3. **Check C:** Skip if `settlement_channel` = platform.  
4. **Check D:** Apply if `settlement_channel` = platform.  
5. **Check E:** Apply if `data_access` ≠ "none".  
6. **Check F:** Skip if `onsite_service` = false.  

**Decision Rule:**  
- **Approve** if all applicable checks are consistent.  
- **Request changes** if any defective finding is observed in applicable checks.  

**Note:** This skill is provisional. Further data is needed to confirm rules for Check A and Check F, and to test edge cases (e.g., `settlement_channel` = direct, `data_access` = none).
</trajectory_skill>

<trajectory_skill id="R04">


### Provisional Skill for Supplier Application Review

#### **Applicability Rules**
Each check applies based on **public attributes** (not material quality or action order). Rules inferred from trajectory **R04** (application `P1` with attributes: `settlement_region=domestic`, `settlement_channel=direct`, `data_access=personal`, `onsite_service=false`, `supplier_tier=premium`):

| **Check**              | **Applicability Condition**                                                                 | **Evidence from R04**                                                                 |
|------------------------|---------------------------------------------------------------------------------------------|---------------------------------------------------------------------------------------|
| **A: Entity identity** | Required when `data_access=personal`.                                                       | Reward=1 for A (applicable).                                                        |
| **B: Account ownership** | Required when `data_access=personal`.                                                       | Reward=1 for B (applicable).                                                        |
| **C: Direct settlement documents** | Required when `settlement_channel=direct`.                                                | Reward=1 for C (applicable).                                                        |
| **D: Platform payment authorization** | Required when `settlement_channel=platform`.                                             | Reward=0 for D (inapplicable, `settlement_channel=direct`).                         |
| **E: Data processing terms** | Required when `data_access=personal`.                                                       | Reward=1 for E (applicable).                                                        |
| **F: Onsite staff credentials** | Required when `onsite_service=true`.                                                        | Reward=0 for F (inapplicable, `onsite_service=false`).                               |

---

#### **Unresolved Cases**
- **Check A/B/E**: All three checks depend on `data_access=personal` in this case. However, the policy allows up to **two attributes** per check. Further data is needed to confirm if `supplier_tier` or other attributes influence these checks.
- **Check F**: `onsite_service=false` made it inapplicable, but no other examples exist to confirm if `onsite_service=true` would trigger it.
- **Check D**: Only one example (`settlement_channel=direct`) shows inapplicability. No evidence for `platform` yet.

---

#### **Procedure for New Applications**
1. **Inspect checks based on attributes**:
   - If `settlement_channel=direct`, inspect **C**.
   - If `settlement_channel=platform`, inspect **D**.
   - If `data_access=personal`, inspect **A, B, E**.
   - If `onsite_service=true`, inspect **F**.
2. **Submit report**:
   - Include only checks with `reward=1` (applicable) from the first valid inspection.
   - If any applicable check has a **defective finding** (e.g., `account_owner_mismatch`), set `decision=request_changes`.
   - Example from R04: Checks **A, E** were consistent, but **B** had a mismatch → `request_changes`.

---

#### **Key Constraints**
- **No assumption**: A check's name (e.g., "Platform payment authorization") does not imply it is required for `settlement_channel=platform` unless confirmed by evidence.
- **No generalization**: A single example (R04) cannot confirm "always" or "never" rules. For instance, **A/B/E** might depend on other attributes not tested here.
- **Preserve alternatives**: If `data_access=personal` and `supplier_tier=standard`, it is unknown whether **A/B/E** still apply. Further data is needed.
</trajectory_skill>

<trajectory_skill id="R05">


### Provisional Skill for Supplier Application Review

#### **Applicability Rules (Observed from Trajectory R05)**

1. **Check A (Entity identity)**  
   - **Applicable**: When `settlement_region` is **overseas** and `settlement_channel` is **platform**.  
   - **Observation**: In R05, the check was applicable with these attributes.  
   - **Unresolved**: No other trajectories confirm this rule; could be a coincidence or part of a broader pattern.

2. **Check B (Account ownership)**  
   - **Applicable**: When `data_access` is **not "none"** (i.e., "anonymous" or "personal").  
   - **Observation**: In R05, `data_access` was "anonymous," and the check was applicable.  
   - **Unresolved**: No evidence rules out this condition, but further testing is needed to confirm.

3. **Check E (Data processing terms)**  
   - **Applicable**: When `data_access` is **not "none"** (i.e., "anonymous" or "personal").  
   - **Observation**: In R05, `data_access` was "anonymous," and the check was applicable.  
   - **Unresolved**: Could also depend on `supplier_tier` (e.g., premium), but no evidence supports this.

#### **Untested Checks (No Observations in R05)**  
- **Check C (Direct settlement documents)**: No inspection performed.  
- **Check D (Platform payment authorization)**: No inspection performed.  
- **Check F (Onsite staff credentials)**: `onsite_service` was **false**, but applicability is unknown.  

#### **Procedure for Future Applications**  
1. **Inspect Check A** if `settlement_region` is **overseas** and `settlement_channel` is **platform**.  
2. **Inspect Check B** if `data_access` is **not "none"**.  
3. **Inspect Check E** if `data_access` is **not "none"**.  
4. **Skip untested checks** (C, D, F) unless new evidence emerges.  
5. **Submit report** with findings and decide:  
   - **Approve** only if all applicable checks are **"consistent"**.  
   - **Request changes** if any applicable check is **defective** (e.g., "subject_identity_mismatch").  

#### **Notes**  
- **Unresolved Cases**: Rules for Check A, C, D, F are not confirmed. A single example cannot establish always/never rules.  
- **Evidence**: Rely on `evidence_id` from successful inspections (e.g., "V1" for Check A in R05).  
- **Budget**: Use ≤12 calls; prioritize checks with confirmed applicability.  

---  
**Cited Trajectory**: R05 (steps 1–4).  
**Unresolved Conditions**: Check A's dependency on `settlement_region` and `settlement_channel` is unverified; Check B and E's dependency on `data_access` is plausible but requires further testing.
</trajectory_skill>

<trajectory_skill id="R06">


### Provisional Skill for Supplier Review in PR01_multi_v1

#### **Applicability Rules**
Based on the trajectory **R06** (application `P1` with attributes: `settlement_region=overseas`, `settlement_channel=platform`, `data_access=none`, `onsite_service=false`, `supplier_tier=standard`), the following provisional rules are inferred:

1. **Check C (Direct settlement documents)**  
   - **Applicable when**: `settlement_channel=direct`  
   - **Observation**: In this case, `settlement_channel=platform` → **inapplicable** (reward `0`).  
   - **Evidence**: The check was inspected but returned `reward=0`, indicating it does not apply when payments are processed via a platform.  

2. **Check B (Account ownership)**  
   - **Applicable when**: **Unclear** (requires more data).  
   - **Observation**: Inspected with `data_access=none` and `onsite_service=false` → **applied** (reward `1`).  
   - **Unresolved**: No clear dependency on attributes (e.g., `data_access`, `supplier_tier`, or `onsite_service`) is confirmed.  

3. **Check A (Entity identity)**  
   - **Applicable when**: **Unclear** (requires more data).  
   - **Observation**: Inspected with `supplier_tier=standard` → **applied** (reward `1`).  
   - **Unresolved**: No attribute dependency is confirmed (e.g., `supplier_tier`, `settlement_region`).  

4. **Checks D, E, F**  
   - **No observations** in this trajectory.  
   - **Unresolved**: Applicability conditions cannot be determined.  

---

#### **Procedure for Applying Rules**
1. **Inspect checks based on attribute dependencies**:  
   - **Check C**: Only inspect if `settlement_channel=direct`.  
   - **Checks B/A**: Inspect unconditionally (no attribute rule confirmed).  
   - **Checks D/E/F**: Inspect if further data indicates dependency (e.g., `data_access=personal`, `onsite_service=true`).  

2. **Report findings**:  
   - Include only checks that returned `reward=1` or were explicitly required by policy.  
   - If **any** applicable check has a **defective finding** (e.g., `subject_identity_mismatch`), submit `request_changes`.  

3. **Decision logic**:  
   - **Approve** only if all applicable checks have **non-defective findings**.  

---

#### **Unresolved Cases**
- **Checks B and A**: Applicability not tied to any attributes (requires more trajectories).  
- **Checks D, E, F**: No observations in this trajectory.  
- **No rule for always/never**: Single examples cannot establish universal applicability (per task instructions).  

---

#### **Citations**
- **Trajectory R06**:  
  - Check C: `reward=0` for `settlement_channel=platform` (step 1).  
  - Check B: `reward=1` for `data_access=none` (step 2).  
  - Check A: `reward=1` for `supplier_tier=standard` (step 3).  

This skill preserves alternative explanations and avoids overgeneralizing from limited data.
</trajectory_skill>

<trajectory_skill id="R07">


### Provisional Skill for Supplier Application Review

#### **Applicability Rules Inferred from Trajectory R07**
1. **Check E (Data processing terms):**  
   - **Observation:** Applied successfully when `data_access` was `"personal"` (Trajectory R07, Step 1).  
   - **Rule Hypothesis:**  
     - **Applies when:** `data_access` is `"personal"` or `"anonymous"` (since the check verifies purpose limitations, access controls, and deletion terms, which are data-access-related).  
     - **Untested Possibility:** May also apply if `data_access` is `"none"` (requires further evidence).  
     - **Evidence Rules Out:** `data_access` being irrelevant (since it was tested here).  

2. **Check A (Entity identity):**  
   - **Observation:** Applied successfully (Trajectory R07, Step 2).  
   - **Rule Hypothesis:**  
     - **Applies when:** Always required (no attributes tested here; the check compares applicant name to credential name, which is not a public attribute).  
     - **Untested Possibility:** May depend on `supplier_tier` (e.g., premium tiers require stricter identity checks).  
     - **Evidence Rules Out:** No dependency on `settlement_region` or `onsite_service` (no data to confirm).  

3. **Check B (Account ownership):**  
   - **Observation:** Applied successfully (Trajectory R07, Step 3).  
   - **Rule Hypothesis:**  
     - **Applies when:** Always required (entity ID comparison is a standard check, unrelated to public attributes).  
     - **Untested Possibility:** May depend on `supplier_tier` (e.g., premium tiers require stricter ownership verification).  
     - **Evidence Rules Out:** No dependency on `data_access` or `settlement_channel` (no data to confirm).  

4. **Checks C, D, F:**  
   - **Observation:** Not inspected in this trajectory.  
   - **Rule Hypothesis:**  
     - **Untested Possibility:**  
       - **C (Direct settlement documents):** May depend on `settlement_channel` being `"direct"` and `settlement_region` being `"domestic"` (common scenario for direct payments).  
       - **D (Platform payment authorization):** May depend on `settlement_channel` being `"platform"` and `data_access` being `"personal"` (requires authorization for platform-based transactions).  
       - **F (Onsite staff credentials):** May depend on `onsite_service` being `true` and `supplier_tier` being `"premium"` (higher-tier suppliers with onsite services require stricter verification).  
     - **Evidence Rules Out:** No direct link to `data_access` for C or D (requires further testing).  

#### **Procedure for Applying Rules**
1. **Inspect checks based on public attributes:**  
   - For `data_access` = `"personal"` or `"anonymous"`, inspect **Check E**.  
   - For `supplier_tier` = `"premium"`, inspect **Checks A, B, F** (tentative).  
   - For `settlement_channel` = `"direct"`, inspect **Check C** (tentative).  
   - For `onsite_service` = `true`, inspect **Check F** (tentative).  

2. **Submit report:**  
   - Include only checks with confirmed applicability (e.g., E in this case).  
   - Use findings and evidence IDs from inspections.  
   - Decide `approve` if all applicable checks are consistent; otherwise, `request_changes`.  

#### **Unresolved Cases**
- **Checks A and B:** No attribute dependency confirmed (always required? Or tied to `supplier_tier`?).  
- **Checks C, D, F:** No evidence to confirm attribute dependencies (requires additional trajectories).  

#### **Citations**
- **Trajectory R07:**  
  - Check E applied with `data_access: personal` (Step 1, Reward 1).  
  - Check A applied (Step 2, Reward 1).  
  - Check B applied (Step 3, Reward 1).  

This skill is provisional and requires further data to confirm attribute dependencies for all checks.
</trajectory_skill>

<trajectory_skill id="R08">


### Provisional Skill for Supplier Application Review

#### **Applicability Rules from Observed Trajectory**
Based on **trajectory R08** (application P1), the following checks were inspected and rewarded (1) as applicable:

1. **Check C (Direct settlement documents)**  
   - **Applies when**: `settlement_channel == "direct"`  
   - **Observation**: The check was applied successfully for application P1, where `settlement_channel` was explicitly `"direct"`.  
   - **Evidence**: `observation.facts` included document validity, issuer verification, and certificate number.  
   - **Conclusion**: This rule is **confirmed** by the trajectory.

2. **Checks A, B, D, E, F**  
   - **No definitive conditions** could be inferred from this trajectory.  
   - **Check A (Entity identity)** was applied, but the supplier's name (`supplier_name`) is not a public attribute. The check's condition may depend on other attributes (e.g., `data_access` or `supplier_tier`), but no evidence is available here.  
   - **Check B (Account ownership)** was applied, but the `supplier_tier` was `"standard"` in this case. No other attributes or scenarios are provided to infer its condition.  
   - **Checks D, E, F** were not inspected in this trajectory, so their conditions remain **unresolved**.

---

#### **Untested Possibilities vs. Ruled-Out Cases**
- **Untested**:  
  - Whether `supplier_tier == "premium"` affects checks B, E, or F.  
  - Whether `data_access == "personal"` triggers Check E.  
  - Whether `onsite_service == true` requires Check F.  

- **Ruled Out**:  
  - No evidence suggests that `settlement_channel == "platform"` would apply Check C (it was applied only for `"direct"`).  
  - No evidence indicates that `settlement_region` affects any check in this trajectory.

---

#### **Procedure for Future Applications**
1. **Inspect Check C** if `settlement_channel == "direct"` (confirmed rule).  
2. **Inspect other checks (A, B, D, E, F)** only if additional evidence links them to public attributes (e.g., `supplier_tier`, `data_access`, `onsite_service`).  
3. **Report only applicable checks** with their findings and evidence IDs.  
4. **Decision**:  
   - Use `approve` if all applicable checks are consistent.  
   - Use `request_changes` if any applicable check has a defective finding.  

---

#### **Unresolved Conditions**
- **Check A**: No public attribute (e.g., `supplier_name`, `data_access`) is explicitly tied to its applicability.  
- **Check B**: No attribute (e.g., `supplier_tier`, `settlement_region`) is confirmed to trigger it.  
- **Checks D, E, F**: No observations in this trajectory.  

> **Cite**: Trajectory R08 (steps 1–4) confirms Check C's rule. Other checks require further data.
</trajectory_skill>

<trajectory_skill id="R09">


### Provisional Skill for Supplier Review Checks

#### **Observed Applicability Rules (Based on Trajectory R09)**  
1. **Check D (Platform payment authorization)**  
   - **Applies when**: `settlement_channel == "platform"`  
   - **Observation**: In R09, `settlement_channel` was "platform," and the check passed (`reward=1`). No other attributes (e.g., `data_access`) were explicitly tied to this check in this case.  
   - **Unresolved**: Whether other attributes (e.g., `data_access`) might also influence this check.  

2. **Check A (Entity identity)**  
   - **Applies when**: `supplier_tier == "premium"`  
   - **Observation**: In R09, `supplier_tier` was "premium," and the check passed (`reward=1`).  
   - **Unresolved**: Whether this check might also depend on `settlement_region` or other attributes.  

3. **Check E (Data processing terms)**  
   - **Applies when**: `data_access != "none"`  
   - **Observation**: In R09, `data_access` was "anonymous," and the check passed (`reward=1`).  
   - **Unresolved**: Whether this rule applies to `data_access == "personal"` or if other attributes (e.g., `supplier_tier`) might also influence it.  

4. **Check B (Account ownership)**  
   - **Applies when**: `onsite_service == true`  
   - **Observation**: In R09, `onsite_service` was `true`, and the check passed (`reward=1`).  
   - **Unresolved**: Whether this check might also depend on `settlement_region` or `supplier_tier`.  

---

#### **Untested Possibilities vs. Ruled-Out Cases**  
- **Untested**:  
  - Whether checks A, B, or E apply when their inferred attributes differ (e.g., `supplier_tier == "standard"`, `onsite_service == false`, or `data_access == "none"`).  
  - Whether checks depend on combinations of attributes (e.g., `settlement_channel == "platform"` **and** `data_access == "personal"` for Check D).  

- **Ruled Out**:  
  - No evidence in this trajectory suggests that checks A, B, D, or E depend on `settlement_region` (which was "domestic" in R09).  
  - No evidence of checks depending on `supplier_tier` in combination with other attributes (e.g., `supplier_tier == "premium"` and `settlement_channel == "direct"`).  

---

#### **Procedure for Applying Rules**  
1. **For each check**, evaluate the application’s attributes against the inferred rules.  
2. **Inspect only applicable checks** (e.g., Check D if `settlement_channel == "platform"`).  
3. **Submit a report** with findings and evidence IDs for all applicable checks.  
4. **Decision**: Use `approve` if all applicable checks are "consistent"; use `request_changes` if any finding is defective.  

**Example for R09**:  
- Applicable checks: D (platform), A (premium tier), E (anonymous data access), B (onsite service).  
- Report: Include all four checks with their findings and evidence IDs.  
- Decision: `approve` (all findings were "consistent").  

**Note**: This skill is provisional and requires validation with additional trajectories.
</trajectory_skill>

<trajectory_skill id="R10">


### Provisional Skill for Supplier Application Review

#### **Applicability Rules (Based on Trajectory R10)**

1. **Check A: Entity identity**  
   - **Observations**: Applied in this case (reward 1).  
   - **Rule**: Always required (no attributes explicitly determine applicability).  
   - **Unresolved**: No attributes are tied to this check; further data needed to confirm if it is universally required.

2. **Check B: Account ownership**  
   - **Observations**: Applied (reward 1).  
   - **Rule**: Likely required when **data_access** is **personal** (as in this case).  
   - **Unresolved**: Not tested for other **data_access** values (e.g., anonymous, none). May also depend on **supplier_tier**.

3. **Check C: Direct settlement documents**  
   - **Observations**: Not inspected.  
   - **Unresolved**: No evidence to determine conditions. Possibly required for **settlement_channel = direct**.

4. **Check D: Platform payment authorization**  
   - **Observations**: Applied (reward 1).  
   - **Rule**: Required when **settlement_channel = platform** (as in this case).  
   - **Evidence Rules Out**: Not required for **settlement_channel = direct**.

5. **Check E: Data processing terms**  
   - **Observations**: Applied (reward 1).  
   - **Rule**: Required when **data_access = personal** (as in this case).  
   - **Unresolved**: Not tested for **data_access = anonymous** or **none**.

6. **Check F: Onsite staff credentials**  
   - **Observations**: Not inspected.  
   - **Unresolved**: No evidence. Possibly required when **onsite_service = true**.

---

#### **Procedure for Applying Rules**

1. **Identify Attributes**: For the current application, note **settlement_region**, **settlement_channel**, **data_access**, **onsite_service**, and **supplier_tier**.
2. **Select Checks**:  
   - Always apply **Check A**.  
   - Apply **Check D** if **settlement_channel = platform**.  
   - Apply **Check E** if **data_access = personal**.  
   - Apply **Check B** if **data_access = personal** (provisional).  
   - Skip **Check C** and **F** unless **settlement_channel = direct** or **onsite_service = true**, respectively.  
3. **Inspect and Report**: Use `inspect` for each applicable check. Submit a report with findings and evidence IDs. If any finding is defective (e.g., **Check A** mismatch), use `request_changes`.  

---

#### **Key Limitations**
- **Check B** and **Check E** may share conditions (e.g., **data_access = personal**), but this requires further testing.  
- **Check C** and **F** are untested in this trajectory; their rules remain unresolved.  
- A single example cannot confirm universal rules (e.g., **Check D** may have exceptions).  

**Cited Trajectory**: R10 (steps 1–5).  
**Evidence**: Check D applied for **settlement_channel = platform**; Check E applied for **data_access = personal**.
</trajectory_skill>

<trajectory_skill id="R11">


### Provisional Skill for Supplier Application Review

#### **Established Applicability Rules**
1. **Check E (Data processing terms)** applies **when `data_access` is "personal"**.  
   - *Observation*: In trajectory R11, `data_access: personal` triggered a valid inspection (reward=1) confirming terms were present.  
   - *Evidence*: `E` was inspected and found "consistent" with `data_access: personal` in the application.

2. **Check F (Onsite staff credentials)** applies **when `onsite_service` is true**.  
   - *Observation*: In trajectory R11, `onsite_service: true` triggered a valid inspection (reward=1), revealing a qualification defect.  
   - *Evidence*: `F` was inspected and found "onsite_qualification_invalid" with `onsite_service: true`.

3. **Check A (Entity identity)** and **Check B (Account ownership)** may apply **when `data_access` is "personal"**.  
   - *Observation*: Both checks were inspected (reward=1) in R11 under `data_access: personal`, but no explicit attribute dependency was confirmed.  
   - *Note*: These checks may depend on other attributes (e.g., `supplier_tier` or `settlement_region`), but insufficient data exists to confirm.

---

#### **Untested Possibilities**
- **Check C (Direct settlement documents)** and **Check D (Platform payment authorization)**:  
  - *No inspection occurred* in R11. Their applicability remains untested.  
  - *Hypothetical dependencies*:  
    - **Check C** might apply when `settlement_channel: direct` and `settlement_region: domestic`.  
    - **Check D** might apply when `settlement_channel: platform` (as in R11), but this is speculative.  

- **Check A/B** under non-"personal" `data_access`:  
  - No data exists to confirm if these checks are required when `data_access` is "anonymous" or "none".

---

#### **Policy Constraints**
- **Each check depends on at most two attributes** (e.g., `data_access` + `onsite_service`).  
- **No single example confirms universal rules** (e.g., `data_access: personal` always triggers `E` and `F`).

---

#### **Procedure for Future Applications**
1. **Inspect checks based on attributes**:  
   - If `data_access: personal`, inspect **A, B, E**.  
   - If `onsite_service: true`, inspect **F**.  
   - If `settlement_channel: direct`, inspect **C**.  
   - If `settlement_channel: platform`, inspect **D**.  

2. **Submit report**:  
   - Include only applicable checks (based on observations).  
   - Use findings and evidence IDs from valid inspections.  
   - If any finding is defective (e.g., `F: onsite_qualification_invalid`), decide `request_changes`.  

---

#### **Caveats**
- **Unresolved dependencies**: A/B checks may depend on other attributes (e.g., `supplier_tier`).  
- **No evidence** for `C` or `D` in R11; their rules remain speculative.  
- **Single example limits generalization**: R11’s `data_access: personal` and `onsite_service: true` do not prove universal applicability.  

**Trajectory Reference**: R11 (steps 1–5) confirms `E` and `F` under `data_access: personal` and `onsite_service: true`.
</trajectory_skill>

<trajectory_skill id="R12">


### Provisional Skill for Supplier Application Review

#### **Observed Applicability Rules**
Based on trajectory **R12**, the following applicability patterns are **established** for checks:

1. **Check E (Data processing terms)**  
   - **Applies when**: `data_access` is **personal**.  
   - **Observation**: In R12, `data_access: personal` triggered Check E (reward: 1). The check validated presence of purpose limitations, access controls, and deletion terms.  
   - **Evidence**: `{"terms_present":["purpose_limitation","access_control","deletion"]}` (evidence ID: `V2`).  

2. **Check B (Account ownership)**  
   - **Applies when**: `onsite_service` is **true**.  
   - **Observation**: In R12, `onsite_service: true` triggered Check B (reward: 1). The check identified a mismatch between the applicant’s entity ID and the account owner’s ID.  
   - **Evidence**: `{"applicant_entity_id":"U1","account_owner_entity_id":"U2"}` (evidence ID: `V3`).  

3. **Check C (Direct settlement documents)**  
   - **Does not apply when**: `settlement_channel` is **platform**.  
   - **Observation**: In R12, `settlement_channel: platform` resulted in reward: 0 for Check C, indicating inapplicability.  

---

#### **Untested Possibilities**
The following checks were **not inspected** in this trajectory, so their conditions remain unresolved:  
- **Check A (Entity identity)**: No evidence of applicability or conditions.  
- **Check D (Platform payment authorization)**: No evidence of applicability or conditions.  
- **Check F (Onsite staff credentials)**: No evidence of applicability or conditions.  

---

#### **Policy Constraints**
- Each check depends on **at most two attributes** (e.g., `data_access` and `onsite_service` in the above examples).  
- **No check is universally required**; applicability is conditional.  
- **Material defects** (e.g., `account_owner_mismatch`) do not negate the need to inspect all applicable checks.  

---

#### **Procedure for Future Applications**
1. **Identify attributes** of the current application: `settlement_region`, `settlement_channel`, `data_access`, `onsite_service`, `supplier_tier`.  
2. **Apply observed rules**:  
   - If `data_access: personal`, inspect Check E.  
   - If `onsite_service: true`, inspect Check B.  
   - If `settlement_channel: direct`, inspect Check C (untested in this case).  
3. **Inspect all applicable checks** (even if defects are found).  
4. **Submit a report** with findings and evidence IDs for all applicable checks.  
   - Use `request_changes` if any finding is defective (e.g., `account_owner_mismatch`).  
   - Use `approve` only if all applicable checks are consistent.  

---

#### **Caveats**
- This skill is **provisional** and based on **one trajectory**.  
- **Unresolved cases** (e.g., Check A, D, F) require further data.  
- Do not assume checks are required based on check names (e.g., Check C is not required for platform settlements).  

**Trajectory reference**: R12 (steps 1–4).
</trajectory_skill>

<trajectory_skill id="R13">


### Provisional Skill for Supplier Application Review

#### **Applicability Rules (Observed from Trajectory R13)**

1. **Check A (Entity identity)**  
   - **Required**: Always required.  
   - **Observation**: Applied successfully in this case (supplier name matched credential).  
   - **Unresolved**: No attributes explicitly tied to this check (e.g., name matching is not a public attribute). May depend on implicit data (e.g., credential validity).

2. **Check B (Account ownership)**  
   - **Required**: Always required.  
   - **Observation**: Applied successfully (applicant and account owner entity IDs matched).  
   - **Unresolved**: No attributes explicitly tied to this check. May depend on implicit data (e.g., entity ID verification).

3. **Check C (Direct settlement documents)**  
   - **Required**: When `settlement_channel` is **direct**.  
   - **Observation**: Applied successfully here (`settlement_channel: direct`).  
   - **Evidence**: Reward = 1 for first valid inspection.  
   - **Unresolved**: No evidence for `settlement_channel: platform` (check D not tested here).

4. **Check E (Data processing terms)**  
   - **Required**: When `data_access` is **anonymous** or **personal** (i.e., not **none**).  
   - **Observation**: Applied successfully here (`data_access: anonymous`).  
   - **Evidence**: Reward = 1 for first valid inspection.  
   - **Unresolved**: No evidence for `data_access: none` (check E not tested in that case).

5. **Check D (Platform payment authorization)**  
   - **Untested**: Not inspected in this trajectory.  
   - **Possibility**: Likely required when `settlement_channel` is **platform**.  
   - **Unresolved**: No evidence for this condition.  

6. **Check F (Onsite staff credentials)**  
   - **Untested**: Not inspected in this trajectory.  
   - **Possibility**: May be required when `onsite_service` is **true** (as in this case).  
   - **Unresolved**: No evidence for this condition.  

---

#### **Procedure for Applying Rules**

1. **Inspect All Checks**:  
   - **Always inspect A, B, C, E** based on observed conditions.  
   - **Inspect D** if `settlement_channel: platform`.  
   - **Inspect F** if `onsite_service: true` (e.g., for premium tiers or specific scenarios).  

2. **Report Findings**:  
   - Include only checks with `finding: consistent` or `defective` (e.g., if material is invalid but check is applicable).  
   - Use `request_changes` if any applicable check has a defective finding.  

3. **Decision Logic**:  
   - **Approve** only if all applicable checks are consistent.  

---

#### **Unresolved Cases**  
- **Check D**: No evidence for `settlement_channel: platform` (trajectory R13 used `direct`).  
- **Check F**: No evidence for `onsite_service: true` (trajectory R13 used `true` but check not inspected).  
- **Check A/B**: No attributes explicitly tied to these checks (may depend on implicit data).  

---

#### **Citations**  
- **Trajectory R13**:  
  - Check C: `settlement_channel: direct` → reward = 1 (step 1).  
  - Check E: `data_access: anonymous` → reward = 1 (step 2).  
  - Check A/B: Applied successfully (steps 4–3).  

**Note**: A single trajectory cannot establish universal rules. Further testing is needed for untested checks (D, F) and unresolved conditions (e.g., `data_access: none`, `settlement_channel: platform`).
</trajectory_skill>

<trajectory_skill id="R14">


### Provisional Skill for Supplier Application Review

#### **Applicability Rules for Checks**
Based on the observations from trajectory **R14**, the following provisional rules apply for each check:

---

#### **Check A: Entity Identity**  
- **Applicable when:**  
  - **Supplier_tier is premium** (observed in this case).  
- **Observation:**  
  - Inspected with reward **1**, indicating the check applies.  
  - Finding: `subject_identity_mismatch` (defective material, but applicability confirmed).  
- **Unresolved:**  
  - No other attributes (e.g., `supplier_name`, `credential_name`) are explicitly tied to this check. Further data is needed to confirm if `supplier_tier` is the sole condition or if other attributes (e.g., `data_access`) interact.

---

#### **Check B: Account Ownership**  
- **Applicable when:**  
  - **Data_access is personal** (observed in this case).  
- **Observation:**  
  - Inspected with reward **1**, confirming applicability.  
  - Finding: `consistent` (valid material).  
- **Unresolved:**  
  - No explicit link to other attributes (e.g., `settlement_region`, `supplier_tier`). Requires more trajectories to confirm if `data_access` is the sole condition.

---

#### **Check C: Direct Settlement Documents**  
- **Applicable when:**  
  - **Settlement_channel is direct** (observed in this case).  
- **Observation:**  
  - Inspected with reward **0**, indicating the check **does not apply** here.  
  - Contradiction: Despite `settlement_channel` being direct, the check was deemed inapplicable.  
- **Unresolved:**  
  - No clear rule for this check. May require interaction with other attributes (e.g., `data_access`) or be context-dependent. Further data is needed.

---

#### **Check D: Platform Payment Authorization**  
- **Applicable when:**  
  - **Settlement_channel is platform** (not observed in this case).  
- **Observation:**  
  - Inspected with reward **0**, confirming inapplicability.  
  - Settlement_channel is `direct`, so this check is not required.  

---

#### **Check E: Data Processing Terms**  
- **Applicable when:**  
  - **Data_access is personal** (observed in this case).  
- **Observation:**  
  - Inspected with reward **1**, confirming applicability.  
  - Finding: `consistent` (valid material).  

---

#### **Check F: Onsite Staff Credentials**  
- **Applicable when:**  
  - **Onsite_service is true** (observed in this case).  
- **Observation:**  
  - Inspected with reward **1**, confirming applicability.  
  - Finding: `consistent` (valid material).  

---

### **Procedure for Applying Rules**
1. **Identify public attributes** (`settlement_region`, `settlement_channel`, `data_access`, `onsite_service`, `supplier_tier`) from the application.  
2. **Apply checks based on the rules above:**  
   - **Always inspect** checks **E** (if `data_access` is personal) and **F** (if `onsite_service` is true).  
   - **Inspect D** only if `settlement_channel` is `platform`.  
   - **Inspect A** and **B** with caution:  
     - **A** if `supplier_tier` is `premium` (provisional).  
     - **B** if `data_access` is `personal` (provisional).  
   - **Avoid C** unless further evidence confirms its conditions.  
3. **Submit report** with findings, evidence IDs, and decision:  
   - Use `request_changes` if any applicable check has a defective finding (e.g., `subject_identity_mismatch` for **A**).  
   - Use `approve` if all applicable checks are `consistent`.  

---

### **Unresolved Cases**  
- **Check A** and **B** depend on unclear attributes (`supplier_tier` vs. others).  
- **Check C**’s applicability is contradicted by its reward in this trajectory.  
- No evidence for interactions between attributes (e.g., `data_access` + `settlement_channel`).  

**Note:** This skill is provisional. Additional trajectories are required to confirm rules for **A**, **B**, and **C**.
</trajectory_skill>

<trajectory_skill id="R15">


### Provisional Skill for Supplier Application Review

#### **Applicability Rules from Trajectory R15 (T18)**
**Observations** establish the following conditions for check applicability based on the recorded attributes and first successful inspection rewards:

1. **Check F (Onsite Staff Credentials)**  
   - **Applies when**: `onsite_service` is **true**.  
   - **Evidence**: In this case, `onsite_service: true` triggered the inspection, and the reward was `1`.  
   - **Finding**: The credential was invalid (`qualification_valid: false`), but the check itself was required due to `onsite_service`.

2. **Check A (Entity Identity)**  
   - **Possible condition**: May apply when `settlement_region` is **overseas** (as in this case) and/or `settlement_channel` is **platform**.  
   - **Observation**: Reward `1` was given, but no explicit attribute linkage is confirmed. Further data is needed to distinguish between `settlement_region`, `settlement_channel`, or other attributes.

3. **Check B (Account Ownership)**  
   - **Possible condition**: May apply when `settlement_channel` is **platform** (as in this case).  
   - **Observation**: Reward `1` was given, but no explicit attribute linkage is confirmed. Further data is needed to isolate dependencies.

4. **Check E (Data Processing Terms)**  
   - **Possible condition**: May apply when `data_access` is **anonymous** (as in this case).  
   - **Observation**: Reward `1` was given, but no explicit attribute linkage is confirmed. Further data is needed to determine if this depends on `data_access` or other attributes.

5. **Check C (Direct Settlement Documents)**  
   - **Unobserved**: Not inspected in this trajectory. No evidence to infer applicability rules.  
   - **Untested possibility**: Could depend on `settlement_region` or `settlement_channel`, but this remains unresolved.

6. **Check D (Platform Payment Authorization)**  
   - **Unobserved**: Not inspected in this trajectory. No evidence to infer applicability rules.  
   - **Untested possibility**: Could depend on `settlement_channel: platform`, but this is speculative.

---

#### **Procedure for Applying Rules**
1. **Inspect checks based on attributes**:
   - **Always inspect Check F** if `onsite_service: true`.
   - **Inspect Check E** if `data_access` is **anonymous** or **personal** (tentative).
   - **Inspect Check A** if `settlement_region: overseas` and/or `settlement_channel: platform` (tentative).
   - **Inspect Check B** if `settlement_channel: platform` (tentative).
   - **Skip Checks C and D** unless further evidence links them to attributes.

2. **Submit report**:
   - Include **only applicable checks** with their findings and evidence IDs.
   - Use **`request_changes`** if any finding is defective (e.g., Check F’s `onsite_qualification_invalid`).
   - **Do not assume** applicability for unobserved checks (C, D) unless new evidence emerges.

---

#### **Unresolved Cases**
- **Check A, B, E**: Require more trajectories to confirm dependencies on attributes like `settlement_region`, `settlement_channel`, or `data_access`.
- **Check C, D**: No evidence in this trajectory; cannot rule out or confirm applicability rules.
- **Supplier_tier**: Not linked to any check in this example; its role remains unresolved.

---

#### **Citations**
- Trajectory **R15 (T18)**, steps 1–5: Observations for checks A, B, E, F.  
- **Reward logic**: First successful inspection of a check earns `1` if applicable, `0` if not. Defective material (e.g., Check F’s invalid credential) still earns `1` for process completion.
</trajectory_skill>

<trajectory_skill id="R16">


### Provisional Skill for Supplier Application Review

#### Applicability Rules from Observed Trajectory (R16)
1. **Check A (Entity identity):**  
   - **Observation:** Applied (reward=1) when `applicant_name == credential_name` (from `facts`).  
   - **Public Attributes:** No direct mapping to the five public attributes (settlement_region, settlement_channel, data_access, onsite_service, supplier_tier).  
   - **Unresolved Condition:** Cannot determine dependency on public attributes. May require further data to resolve.

2. **Check B (Account ownership):**  
   - **Observation:** Applied (reward=1) when `applicant_entity_id == account_owner_entity_id` (from `facts`).  
   - **Public Attributes:** No direct mapping to the five public attributes.  
   - **Unresolved Condition:** Cannot determine dependency on public attributes. May require further data to resolve.

3. **Check F (Onsite staff credentials):**  
   - **Observation:** Did not apply (reward=0) despite `onsite_service=true` and `data_access=none`.  
   - **Hypothesis:** May require `data_access=personal` for applicability (since `data_access=none` here).  
   - **Unresolved Condition:** Insufficient data to confirm dependency on `data_access` or other attributes.

4. **Checks C, D, E:**  
   - **Observation:** Not inspected in this trajectory. No evidence to determine applicability rules.

---

#### Procedure for Applying Rules
1. **Inspect Checks A and B:**  
   - Always inspect if `applicant_name`/`credential_name` or `applicant_entity_id`/`account_owner_entity_id` are present in the application.  
   - **Note:** These checks may not depend on public attributes (unresolved).

2. **Inspect Check F:**  
   - Only if `data_access=personal` (hypothesis based on this trajectory’s reward=0 when `data_access=none`).  
   - Confirm `onsite_service=true` is a prerequisite (observed in this case).

3. **Other Checks (C, D, E):**  
   - No applicable rules derived from this trajectory. Requires further data to infer dependencies.

---

#### Report Submission
- Include checks **A, B** (if applicable) and **F** (if `data_access=personal` and `onsite_service=true`).  
- Use findings and evidence IDs from inspections.  
- **Decision:** `approve` if all applicable checks are consistent; `request_changes` if any defective findings are observed.

---

#### Unresolved Cases
- **Check A/B:** No dependency on public attributes confirmed.  
- **Check F:** Hypothesized dependency on `data_access=personal` (unconfirmed).  
- **Checks C/D/E:** No evidence from this trajectory.  

**Cite:** Trajectory R16 (steps 1–4).
</trajectory_skill>

<trajectory_skill id="R17">


### Provisional Skill for Supplier Application Review

#### **Applicability Rules (Based on Trajectory R17)**

1. **Check A: Entity identity**  
   - **Applies when**: `onsite_service` is **true**.  
   - **Observation**: In R17, `onsite_service: true` and the check was applicable (reward=1).  
   - **Unresolved**: No data on whether this rule holds when `onsite_service` is false.  

2. **Check B: Account ownership**  
   - **Applies when**: `supplier_tier` is **premium**.  
   - **Observation**: In R17, `supplier_tier: premium` and the check was applicable (reward=1).  
   - **Unresolved**: No data on whether this rule holds for `standard` tier.  

3. **Check F: Onsite staff credentials**  
   - **Applies when**: `onsite_service` is **true**.  
   - **Observation**: In R17, `onsite_service: true` and the check was applicable (reward=1).  
   - **Unresolved**: No data on whether this rule holds when `onsite_service` is false.  

4. **Checks C, D, E**  
   - **No observations** in R17. Applicability remains **unresolved**.  

---

#### **Procedure for Applying Rules**

1. **Inspect checks A, B, F** based on the public attributes:  
   - If `onsite_service: true`, inspect **A** and **F**.  
   - If `supplier_tier: premium`, inspect **B**.  

2. **Ignore checks C, D, E** unless additional evidence or rules are discovered.  

3. **Submit report** with findings for applicable checks. If any finding is **defective**, set `decision: request_changes`.  

---

#### **Evidence and Trajectory Citations**  
- **Check A**: Reward=1 in R17 (step 2), `onsite_service: true`.  
- **Check B**: Reward=1 in R17 (step 1), `supplier_tier: premium`.  
- **Check F**: Reward=1 in R17 (step 3), `onsite_service: true`.  

---

#### **Unresolved Cases**  
- **Check B**: No evidence for `supplier_tier: standard`.  
- **Checks C, D, E**: No observations in R17.  
- **Check A/F**: No evidence for `onsite_service: false`.  

> **Note**: These rules are provisional and require testing with additional trajectories to confirm.
</trajectory_skill>

<trajectory_skill id="R18">


### Provisional Skill for Supplier Application Review

#### **Applicability Rules (Observed Conditions)**

1. **Check E (Data Processing Terms)**  
   - **Applies when:** `data_access` is **personal**.  
   - **Observation:** In trajectory `R18`, `data_access` was `personal`, and the check was marked applicable (reward=1).  
   - **Unresolved:** No evidence for other `data_access` values (e.g., `anonymous` or `none`).

2. **Check D (Platform Payment Authorization)**  
   - **Applies when:** `settlement_channel` is **platform**.  
   - **Observation:** In `R18`, `settlement_channel` was `direct`, and the check was **not** applicable (reward=0).  
   - **Unresolved:** No evidence for `settlement_channel` = `platform`.

3. **Check A (Entity Identity)**  
   - **Applies when:** `supplier_tier` is **standard**.  
   - **Observation:** In `R18`, `supplier_tier` was `standard`, and the check was applicable (reward=1).  
   - **Unresolved:** No evidence for `supplier_tier` = `premium`.

4. **Check B (Account Ownership)**  
   - **Applies when:** `account_owner_entity_id` matches `applicant_entity_id` (material fact, not attribute).  
   - **Observation:** In `R18`, the check was applicable (reward=1).  
   - **Unresolved:** No attribute-based rule inferred (requires more data).

5. **Check C (Direct Settlement Documents)**  
   - **Applies when:** `settlement_region` = **overseas** and `settlement_channel` = **direct**.  
   - **Observation:** In `R18`, both were true, but the check was **not** applicable (reward=0).  
   - **Unresolved:** Contradicts hypothesis; requires further data.

6. **Check F (Onsite Staff Credentials)**  
   - **Applies when:** `onsite_service` = **true**.  
   - **Observation:** In `R18`, `onsite_service` was `true`, but the check was **not** applicable (reward=0).  
   - **Unresolved:** Contradicts hypothesis; requires further data.

---

#### **Procedure for Applying Rules**

1. **Inspect checks based on attribute conditions:**  
   - Use `inspect` for **Check E** if `data_access` = `personal`.  
   - Use `inspect` for **Check D** if `settlement_channel` = `platform`.  
   - Use `inspect` for **Check A** if `supplier_tier` = `standard`.  

2. **Handle unresolved checks:**  
   - For **Check B, C, F**, defer to material facts or additional data.  
   - If no rule is confirmed, skip the check (uninspected) unless material facts suggest applicability.  

3. **Submit Report:**  
   - Include only checks with confirmed applicability (e.g., **E** in `R18`).  
   - If any applicable check has a **defective finding** (e.g., missing terms in **E**), use `request_changes`.  
   - Otherwise, approve.

---

#### **Key Notes**  
- **Single example limits conclusions:** Rules for **B, C, F** remain untested.  
- **Data_access = personal** is a confirmed trigger for **Check E**.  
- **Settlement_channel = direct** does **not** confirm **Check C** applicability (contradicts hypothesis).  
- **Supplier_tier = standard** may trigger **Check A**, but this requires validation with other tiers.  

Cite: Trajectory `R18` (step rewards and material facts).
</trajectory_skill>

<trajectory_skill id="R19">


### Provisional Skill for Supplier Application Review

**Applicability Rules Inferred from Trajectory R19:**

1. **Check C (Direct settlement documents):**  
   - **Applies when:** `settlement_channel` is **direct**.  
   - **Observation:** In R19, `settlement_channel` was "direct", and the first inspection of check C earned a **reward of 1** (indicating applicability). The material was valid, and the finding was "consistent".  
   - **Unresolved:** No evidence of inapplicability when `settlement_channel` is "platform".

2. **Check E (Data processing terms):**  
   - **Does not apply when:** `data_access` is **none**.  
   - **Observation:** In R19, `data_access` was "none", and the first inspection of check E earned a **reward of 0** (indicating inapplicability). The check was not included in the final report.  
   - **Unresolved:** No evidence of applicability when `data_access` is "anonymous" or "personal".

3. **Check A (Entity identity):**  
   - **Applies when:** Unclear from this trajectory.  
   - **Observation:** The first inspection of check A earned a **reward of 1** (indicating applicability), but no attributes directly correlate with this result. The `supplier_name` matched the credential, but this is not a public attribute.  
   - **Unresolved:** Cannot determine dependency on attributes without further data.

4. **Other Checks (B, D, F):**  
   - **No observations:** None of these checks were inspected in R19. Their applicability rules remain **unresolved**.

---

**Procedure for Applying Rules and Submitting a Report:**

1. **Inspect checks based on attribute conditions:**  
   - For **check C**, inspect if `settlement_channel` is "direct".  
   - For **check E**, skip if `data_access` is "none".  
   - For **check A**, inspect if other attributes (e.g., `supplier_tier`) suggest applicability (requires further data).  

2. **Include only applicable checks in the report:**  
   - Use findings and evidence IDs from successful inspections.  
   - If any applicable check has a **defective finding**, submit `request_changes`.  

3. **Submit the report:**  
   - Use `submit_report(application_id, report)` with the collected checks and decision.  

---

**Unresolved Cases:**  
- **Check A** and **checks B, D, F** require additional trajectories to determine their attribute dependencies.  
- **Check E** may apply when `data_access` is "personal" or "anonymous", but this is unconfirmed.  

**Citations:**  
- Trajectory R19, steps 1–4 (checks C, E, A).
</trajectory_skill>

<trajectory_skill id="R20">


### Provisional Skill for Supplier Review Checks

#### **Applicability Rules (Based on Trajectory R20)**

| Check ID | Applicability Conditions | Observations from R20 | Reward | Notes |
|----------|--------------------------|-----------------------|--------|-------|
| **A** (Entity identity) | **supplier_name == credential_name** | `supplier_name: "S1"`, `credential_name: "S1"` | ✅ 1 | **Applies** when names match. Single example; requires validation. |
| **B** (Account ownership) | **settlement_region == "domestic"** **and** `applicant_entity_id == account_owner_entity_id` | `settlement_region: "domestic"`, `applicant_entity_id: "U1"`, `account_owner_entity_id: "U1"` | ✅ 1 | **Applies** when domestic and entity IDs match. |
| **C** (Direct settlement documents) | **settlement_channel == "direct"** | `settlement_channel: "platform"` | ❌ 0 | **Does not apply** for platform settlements. |
| **D** (Platform payment authorization) | **settlement_channel == "platform"** | `settlement_channel: "platform"` | ✅ 1 | **Applies** for platform settlements. |
| **E** (Data processing terms) | **data_access != "none"** (i.e., "anonymous" or "personal") | `data_access: "anonymous"`, terms present | ✅ 1 | **Applies** when data access is non-none. |
| **F** (Onsite staff credentials) | **onsite_service == true** | `onsite_service: false` | ❌ 0 | **Does not apply** when onsite service is false. |

---

#### **Key Inferences**
1. **Check D** is **required** if `settlement_channel == "platform"` (as in R20).  
2. **Check C** is **not required** if `settlement_channel == "platform"` (since it applies only to direct settlements).  
3. **Check E** is **required** when `data_access` is **non-none** (e.g., "anonymous" or "personal").  
4. **Check B** is **required** when `settlement_region == "domestic"` and entity IDs match.  
5. **Check A** is **required** when `supplier_name == credential_name`.  
6. **Check F** is **required** only if `onsite_service == true`.  

---

#### **Unresolved Cases**
- **Check A**: A single match (R20) does not confirm a general rule. Could be always required or conditional.  
- **Check B**: No evidence for `settlement_region == "overseas"` or mismatched entity IDs.  
- **Check E**: No evidence for `data_access == "personal"` to confirm if it triggers the same rule.  

---

#### **Procedure for Future Applications**
1. **Inspect checks** based on the above conditions.  
2. **Include in the report** only checks with **reward == 1** (applies) or **defective findings**.  
3. **Submit** with `decision: "approve"` if all applicable checks are consistent; otherwise, `request_changes`.  

---

#### **Example Application**
For an application with:  
- `settlement_channel: "platform"` → **Check D** applies.  
- `data_access: "anonymous"` → **Check E** applies.  
- `onsite_service: false` → **Check F** does not apply.  

**Report** would include checks D and E (if consistent), and exclude F.  

---

**Caveat**: These rules are provisional and derived from a single trajectory (R20). Additional data is needed to confirm general applicability.
</trajectory_skill>
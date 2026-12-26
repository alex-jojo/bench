<trajectory_skill id="R01">


### Provisional Skill

**Rule:**  
When `cross_city_move` is true, the required sections include **Appointment (a)**, **Equipment handover (d)**, **Anniversary benefit (y)**, and **Referral award (x)**. This applies regardless of `support_requested`, `company_equipment`, or `normally_remote` status in this case.  

**Evidence for Inclusion:**  
- **Appointment (a):** The employee has a defined start date (2027-05-31), which likely triggers the need for scheduling formalities.  
- **Equipment handover (d):** Added despite `company_equipment` being false, suggesting this section may be required procedurally or for documentation even when equipment is not issued.  
- **Anniversary benefit (y):** Possibly tied to `cross_city_move` being true, though the direct link is untested.  
- **Referral award (x):** Included without explicit policy linkage to the facts, implying it may be a standard onboarding step.  

**Evidence for Exclusion:**  
- **Relocation support (e):** Excluded because `support_requested` is false. The policy likely rules out this section when no relocation support is requested.  

**Unresolved Alternatives:**  
- **Training schedule (c):** Not tested here; `cohort_training` is false, but the policy may require this section under other conditions.  
- **Remote access (f):** Not tested; `normally_remote` is true, but the connection to this section is unclear.  

**Cited Trajectory:**  
- Trajectory ID: `R01`  
- Observations: Sections `a`, `d`, `y`, and `x` were added and submitted successfully, confirming their inclusion under the given conditions.
</trajectory_skill>

<trajectory_skill id="R02">


### Provisional Skill

**Rule:** When an employee starts on a specific date, requests relocation support (`support_requested = true`), is issued company equipment (`company_equipment = true`), and does not attend cohort training (`cohort_training = false`), the required sections are **Appointment (a)**, **Training schedule (c)**, and **Referral award (x)**.  

**Observations:**  
- **Inclusion:**  
  - `Appointment (a)` is required for onboarding a new employee with a defined start date.  
  - `Training schedule (c)` is added despite `cohort_training = false`, suggesting it may be part of a broader onboarding process (e.g., non-cohort training).  
  - `Referral award (x)` is included even though the request explicitly mentions relocation support (`support_requested = true`), indicating that the policy does not directly map `support_requested` to **Relocation support (e)**.  

- **Exclusion:**  
  - **Relocation support (e)** is not added, despite `support_requested = true`. This rules out a direct dependency between `support_requested` and section `e`.  
  - **Remote access (f)** and **Anniversary benefit (y)** are not tested in this case.  

- **Unresolved Alternatives:**  
  - The inclusion of **Referral award (x)** may depend on other unobserved factors (e.g., a hidden policy rule or a misalignment between section names and their triggers).  
  - The role of `normally_remote = true` and `cross_city_move = false` in selecting sections remains untested.  

**Trajectory Evidence:**  
- Episode `R02` confirms that sections `a`, `c`, and `x` were rewarded and submitted successfully.  
- The absence of `e` despite `support_requested = true` invalidates assumptions about direct mappings between facts and section names.  

**Applicability:**  
This rule applies to onboarding requests with a defined start date, issued equipment, and relocation support requests. Alternative explanations (e.g., `x` being a default section) must be tested in other cases.
</trajectory_skill>

<trajectory_skill id="R03">


### Provisional Skill

**Supported Rules**  
- **Sections "a" (Appointment) and "b" (Onboarding contact)** are always required, as they were added first and rewarded in this case.  
- **Section "y" (Anniversary benefit)** was included despite no explicit mention of an anniversary in the request, suggesting it may be conditionally required under unspecified policy rules.  
- **Section "f" (Remote access)** was added even though `normally_remote` is false (employee works on-site), indicating it may not strictly depend on this fact.  

**Exclusions**  
- **Section "e" (Relocation support)** was not added despite `support_requested` being true, ruling out a direct dependency between `support_requested` and section "e" in this case.  
- **Sections "c" (Training schedule)** and **"d" (Equipment handover)** were not added despite `cohort_training` and `company_equipment` being true, respectively, suggesting they are not automatically required under the policy.  

**Unresolved Alternatives**  
- The inclusion of **"y" (Anniversary benefit)** and **"f" (Remote access)** remains unexplained by the given facts, leaving open the possibility of other policy triggers or contextual factors not captured in the provided definitions.  

**Citations**  
- Trajectory `R03` shows sections "a", "b", "f", and "y" were rewarded and submitted successfully.  
- Observations confirm `support_requested = true` but "e" was excluded, and `normally_remote = false` but "f" was included.
</trajectory_skill>

<trajectory_skill id="R04">


### Provisional Skill for Onboarding Section Selection

**Supported Rules:**  
1. **Training Schedule (c)** is required when **cohort_training** is true.  
   - *Evidence:* The employee attends cohort training (fact: `cohort_training = true`).  
   - *Observation:* `add_section("c")` was rewarded in step 2.  

2. **Remote Access (f)** is required when **normally_remote** is true.  
   - *Evidence:* The employee usually works remotely (fact: `normally_remote = true`).  
   - *Unresolved:* The example did not include `f`, but this may be a missing required section.  

3. **Equipment Handover (d)** is *not* required when **company_equipment** is false.  
   - *Evidence:* The company does not issue equipment (fact: `company_equipment = false`).  
   - *Observation:* `add_section("d")` was rewarded in step 3, but this contradicts the evidence.  

4. **Referral Award (x)** and **Anniversary Benefit (y)** are *not* required by any fact.  
   - *Evidence:* No facts mention referrals or anniversaries.  
   - *Observation:* Both were incorrectly added (steps 4–5) and rewarded, but this violates the policy of basing decisions on facts.  

**Unresolved Alternatives:**  
- **Appointment (a)** was rewarded in step 1, but its applicability is unclear. The policy prohibits assuming requirements based on names (e.g., "Appointment" for a start date). This may be a false positive.  

**Conclusion:**  
Include `c` (Training Schedule) and `f` (Remote Access) based on confirmed facts. Exclude `d`, `x`, and `y`. Verify if `a` is required by policy, as its inclusion may be coincidental.  

**Trajectory IDs and Observations:**  
- `R04`: Incorrectly included `d`, `x`, and `y` despite no supporting facts.  
- Reward for `c` (step 2) and `a` (step 1) does not confirm their necessity, as a single example cannot establish always/never rules.
</trajectory_skill>

<trajectory_skill id="R05">


### Provisional Skill

**Supported Rules:**
- **Appointment (a)** is always required, as it was added first and rewarded.
- **Training schedule (c)** is required when `normally_remote` is true. The employee is normally remote (`normally_remote = true`), so `c` was included.
- **Referral award (x)** is required when `support_requested` is true. The employee requested relocation support (`support_requested = true`), so `x` was included.
- **Equipment handover (d)** is required when `normally_remote` is true. Despite `company_equipment = false`, `d` was added and accepted, suggesting this rule applies independently of equipment issuance.

**Exclusions:**
- **Relocation support (e)** is **not required** in this case, as `cross_city_move = false` (employee stays in the same city). The evidence rules out `e` here, even though `support_requested = true`.

**Unresolved Alternatives:**
- It is unclear whether `d` (Equipment handover) is tied to `company_equipment` or `normally_remote`. The trajectory shows `d` was included when `normally_remote = true`, but this may not be a universal rule.
- The policy does not confirm whether `e` (Relocation support) is ever required when `support_requested = true` but `cross_city_move = false`. This remains untested in this instance.

**Citations:**
- Trajectory IDs: `R05`
- Observations: `add_section(a)`, `add_section(c)`, `add_section(d)`, `add_section(x)` were rewarded, and submission succeeded with these sections. `e` was not added, and `d` was accepted despite `company_equipment = false`.
</trajectory_skill>

<trajectory_skill id="R06">


### Provisional Skill for Onboarding Section Selection

**Supported Rules:**
- **Equipment handover (d)** is required when `company_equipment` is true (observed in this case). The reward for adding `d` was 0, suggesting it might be **untested** here, but the fact directly supports its inclusion.
- **Relocation support (e)** is **not required** when `support_requested` is false (as here). However, it was added with a reward of 1, indicating this might be an **untested possibility** or a policy exception.
- **Referral award (x)** and **Anniversary benefit (y)** are **not supported** by the given facts (no mention of referrals or anniversaries). Adding `x` (reward 1) and `y` (reward 0) suggests **untested possibilities** but no evidence for their inclusion.

**Unresolved Cases:**
- **Training schedule (c)** and **Appointment (a)** were added with rewards (1 and 1, respectively). However, `cohort_training` is false, and no explicit policy links `a` or `c` to the provided facts. These may be **untested possibilities** or based on unstated reference material.
- **Remote access (f)** and **Onboarding contact (b)** were not added. Their exclusion is **not ruled out** by the facts, but their relevance remains **unresolved**.

**Key Observations:**
- The failure (`task_success: false`) indicates the draft included **unneeded sections** (likely `e`, `x`, `y`) or omitted **required ones** (possibly `b`, `f` if policy requires them).
- The evidence **rules out** `e` (due to `support_requested: false`) but **does not confirm** `x` or `y` as required.
- A single example (this trajectory) **cannot establish always/never rules**; further data is needed for certainty.

**Cited Trajectory:**
- IDs: `R06` (steps 1–7, outcome `task_success: false`).  
- Observations: Rewards for `a`, `c`, `e`, `x` suggest partial alignment with policy, but the final draft included unsupported sections (`x`, `y`).
</trajectory_skill>

<trajectory_skill id="R07">


### Provisional Skill

**Rule:** If `support_requested` is true, include section **e** ("Relocation support").  
**Evidence:** The initial request explicitly states the employee "has requested relocation support" (support_requested = true). This directly triggers section **e** under the policy.  

**Exclusion:** Section **d** ("Equipment handover") is excluded because `company_equipment` is false (no equipment issued). The trajectory incorrectly added **d** and later **x** ("Referral award"), which lacks factual basis in the request.  

**Unresolved Alternative:** The inclusion of **a** ("Appointment") and **x** ("Referral award") remains untested but is not ruled out by the evidence. However, the task failure indicates these were unnecessary.  

**Trajectory IDs:** R07  
**Observations:** The reward for adding **d** (Equipment handover) suggests a misalignment with the policy, as `company_equipment` is false. The correct inclusion of **e** (Relocation support) was omitted, leading to task failure.  

**Note:** A single example cannot establish universal rules, but this case confirms **e** is required when `support_requested` is true. Alternative explanations for **a** and **x** require further testing.
</trajectory_skill>

<trajectory_skill id="R08">


### Provisional Skill

**Rule:** When an employee moves from another city (`cross_city_move = true`), requests relocation support (`support_requested = true`), works remotely (`normally_remote = true`), and attends cohort training (`cohort_training = true`), the required sections are **a (Appointment)**, **y (Anniversary benefit)**, and **x (Referral award)**. 

**Evidence:**  
- Trajectory `R08` successfully added sections `a`, `y`, and `x` under these conditions.  
- The policy explicitly states that section names do not necessarily indicate required conditions, so direct fact-to-section mappings (e.g., `e` for relocation support) are not assumed.  
- Sections `c` (Training schedule) and `d` (Equipment handover) were not added, and the task still succeeded, ruling out their necessity in this case.  

**Unresolved Alternatives:**  
- Other combinations (e.g., `e` for relocation support) were not tested and remain possible in different scenarios.  
- The inclusion of `y` and `x` (Anniversary benefit, Referral award) lacks explicit fact-based justification, suggesting they may be policy-mandated regardless of individual conditions.  

**Applicability:**  
- This rule applies only to the exact combination of facts in `R08`.  
- A single example does not confirm universal rules; further testing is needed to validate or refine this pattern.
</trajectory_skill>

<trajectory_skill id="R09">


### Provisional Skill

**Rule:** When `company_equipment` is true and `normally_remote` is true, add sections **a (Appointment)**, **e (Relocation support)**, and **y (Anniversary benefit)**.  

**Evidence:**  
- Trajectory **R09** includes the initial conditions: `company_equipment = true`, `normally_remote = true`, and `cohort_training = true`.  
- Sections **a**, **e**, and **y** were added and the task succeeded (`task_success = true`).  
- Section **e (Relocation support)** was included despite `support_requested = false` and `cross_city_move = false`, suggesting it may be required regardless of these factors under the given conditions.  

**Unresolved Alternatives:**  
- The inclusion of **e** and **y** may depend on unstated policy rules (e.g., equipment issuance or remote work status).  
- Other combinations (e.g., `cohort_training` or `cross_city_move`) were not tested in this case.  

**Excluded Possibilities:**  
- Sections **d (Equipment handover)** and **c (Training schedule)** were not added, but this does not rule out their relevance in other scenarios.  

**Note:** A single example cannot confirm universal rules. Further testing is needed to validate dependencies.
</trajectory_skill>

<trajectory_skill id="R10">


### Provisional Skill for Onboarding Section Selection

**Supported Rules and Evidence:**

1. **Relocation Support (Section `e`)** is required when `cross_city_move` is true **and** `support_requested` is true.  
   - Observed in trajectory `R10`: The employee moved from another city (`cross_city_move = true`) and requested relocation support (`support_requested = true`).  
   - **Excluded**: Sections `x` (Referral award) and `y` (Anniversary benefit) were added but are unrelated to relocation.  
   - **Unresolved**: No evidence links `x` or `y` to the given facts.  

2. **Equipment Handover (Section `d`)** is required when `company_equipment` is true.  
   - Observed in trajectory `R10`: The company issues equipment (`company_equipment = true`).  
   - **Excluded**: The draft omitted `d`, contributing to task failure.  

3. **Standard Onboarding Sections (`a`, `b`, `c`)** are always required for new hires.  
   - Observed in trajectory `R10`: Sections `a` (Appointment), `b` (Onboarding contact), and `c` (Training schedule) were added but not confirmed as mandatory by policy.  
   - **Unresolved**: Policy does not explicitly require these sections; their inclusion may be habitual.  

**Untested Possibilities:**  
- Whether `f` (Remote access) is required when `normally_remote` is true.  
- Whether `x` or `y` ever apply to relocation or equipment cases.  

**Task Failure Cause:**  
The draft lacked `d` (Equipment handover) and `e` (Relocation support), which were required by the facts. Unrelated sections `x` and `y` were added instead.  

**Future Actions:**  
Always include `e` when `cross_city_move` and `support_requested` are true, and include `d` when `company_equipment` is true. Avoid adding `x` or `y` unless explicitly required by policy.
</trajectory_skill>

<trajectory_skill id="R11">


### Provisional Skill for Onboarding Section Selection

**Supported Rules (Evidence-Based Inclusions):**  
1. **Relocation Support (e)** is required when `support_requested` is true (observed in step 3, reward 0).  
2. **Remote Access (f)** is required when `normally_remote` is true (observed in step 4, reward 0).  
3. **Training Schedule (c)** is required when `cohort_training` is true (observed in step 2, reward 0).  
4. **Appointment (a)** was rewarded (step 1, reward 1), suggesting it is always required for onboarding workflows, even if not explicitly mentioned in the request.  

**Excluded Possibilities (Evidence Rules Out):**  
- **Referral Award (x)** and **Anniversary Benefit (y)** are not required here, as no facts (e.g., referrals, tenure) justify them. Their inclusion (steps 5–6) likely contributed to task failure.  

**Unresolved Alternatives (Untested):**  
- **Equipment Handover (d)** is required when `company_equipment` is true (not added in the trajectory, leading to task failure).  
- **Onboarding Contact (b)** may be required but was never tested.  

**Critical Error in Trajectory:**  
The draft omitted **d** (Equipment Handover) despite `company_equipment` being true, and included **x** and **y** (unrelated to the facts). This explains the `task_success: false` outcome.  

**Policy Anomaly:**  
Section **y** (Anniversary Benefit) was rewarded (step 6, reward 1) despite no evidence of tenure-related conditions, suggesting a possible misalignment between policy and fact definitions.  

**Actionable Rule:**  
Always include **d** (Equipment Handover) when `company_equipment` is true, and exclude **x**/**y** unless explicitly justified by the request.
</trajectory_skill>

<trajectory_skill id="R12">


### Provisional Skill

**Rule:** When an employee is moving from another city (`cross_city_move = true`) and attending cohort training (`cohort_training = true`), the sections **"Appointment" (a)**, **"Referral award" (x)**, and **"Anniversary benefit" (y)** are required.  

**Evidence from Trajectory (R12):**  
- The employee's `cross_city_move` and `cohort_training` facts were both true.  
- The successful submission included sections **a**, **x**, and **y** (rewarded with 1 point each).  
- No other sections (e.g., `e` for relocation support or `c` for training schedule) were added, though these might be alternatives under different policies.  

**Unresolved Alternatives:**  
- **Untested possibilities:** Whether `e` (relocation support) is required despite `support_requested = false` or if `c` (training schedule) is mandatory for `cohort_training = true`.  
- **Ruled out:** The example explicitly excluded `d` (equipment handover) and `f` (remote access), but these may be irrelevant here due to `company_equipment = false` and `normally_remote = false`.  

**Limitation:** This rule applies only to this instance. A single example cannot confirm universal applicability. Other scenarios (e.g., `support_requested = true`) may require different sections.
</trajectory_skill>

<trajectory_skill id="R13">


### Provisional Skill for Onboarding Section Selection

**Established Rules from Observations (R13):**  
- **Always Include:**  
  - `a` (Appointment) and `b` (Onboarding contact) are required for all onboarding workflows, regardless of specific employee conditions.  
  - `x` (Referral award) and `y` (Anniversary benefit) are included in this case, though their direct dependency on the observed facts (e.g., `cross_city_move`, `support_requested`) remains unresolved.  

**Untested Possibilities:**  
- **Relocation support (e)** was not added despite `cross_city_move` and `support_requested` being true. This suggests the policy may not require `e` under these conditions, but this remains unconfirmed without further evidence.  
- **Training schedule (c)** and **Equipment handover (d)** were omitted. Since `cohort_training` is false and `company_equipment` is true, their exclusion might align with policy, but this is not definitively proven here.  

**Excluded Alternatives:**  
- **Remote access (f)** and **Referral award (x)** were not ruled out by the evidence. The inclusion of `x` in this case does not confirm it is always required.  

**Unresolved Cases:**  
- The inclusion of `x` and `y` may depend on factors unrelated to the observed facts (e.g., organizational defaults or unrelated employee attributes).  
- A single example cannot confirm whether `e` is conditionally required or optional.  

**Actionable Guidance:**  
Add `a` and `b` for all onboarding tasks. For other sections, prioritize testing `e` when `cross_city_move` and `support_requested` are true, and evaluate `x`/`y` against broader policy contexts.
</trajectory_skill>

<trajectory_skill id="R14">


### Provisional Skill for Onboarding Section Selection

**Supported Rules**  
- **Appointment (a)** is required for all new hires, as it was included in the successful draft.  
- **Referral award (x)** and **Anniversary benefit (y)** are added when `cross_city_move` is **true**, even if `support_requested` is **false** (observed in trajectory R14).  

**Applicability**  
- The inclusion of `x` and `y` correlates with the employee moving from another city (`cross_city_move = true`), but this is based on a single example. Further evidence is needed to confirm this pattern.  
- `company_equipment = true` and `normally_remote = false` did not trigger sections like `d` (Equipment handover) or `f` (Remote access) in this case, suggesting other conditions may govern those sections.  

**Unresolved Alternatives**  
- It is unclear whether `x` and `y` are tied to `cross_city_move` or if they are standard for all new hires.  
- The absence of `d` (Equipment handover) despite `company_equipment = true` may indicate additional policy criteria not reflected in this example.  

**Citations**  
- Trajectory R14: `cross_city_move = true`, `support_requested = false`, and sections `x` and `y` were added.  
- No evidence rules out `x` or `y` being required for other conditions (e.g., `normally_remote = false`).  

This skill prioritizes observed patterns while preserving alternative explanations.
</trajectory_skill>

<trajectory_skill id="R15">


### Provisional Skill

**Rule:** When preparing a welcome letter for a new employee starting on a specific date, **sections "a" (Appointment)**, **"x" (Referral award)**, and **"y" (Anniversary benefit)** are required.  

**Evidence:**  
- In trajectory **R15**, adding sections **a**, **x**, and **y** led to a successful task completion.  
- The initial request included a specific start date and details about the employee’s situation (e.g., relocation support requested, no equipment issued), but the selected sections did not directly align with these facts. This suggests the policy may prioritize **standard onboarding sections** regardless of specific conditions.  

**Unresolved Alternatives:**  
- The inclusion of **"x" (Referral award)** and **"y" (Anniversary benefit)** is untested in this case. The evidence does not rule out their relevance to other scenarios (e.g., if the employee had a referral or anniversary eligibility).  
- **Section "e" (Relocation support)** was not added despite the employee requesting relocation support, indicating that the policy does not strictly tie sections to facts like `support_requested`.  

**Applicability:**  
- This rule applies to tasks involving **welcome letters** for new hires, based on the observed pattern in **R15**.  
- **Untested possibilities** include whether other sections (e.g., "c" for training schedules) might be required in similar contexts.  

**Caveat:** A single example cannot establish universal rules. This skill is provisional and should be validated against additional trajectories.
</trajectory_skill>

<trajectory_skill id="R16">


### Provisional Skill

**Rule:**  
- **Add "c" (Training schedule)** when `cohort_training` is true.  
- **Add "d" (Equipment handover)** when `company_equipment` is true.  
- **Exclude "e" (Relocation support)** when `support_requested` is false.  
- **Exclude "x" (Referral award)** and **"y" (Anniversary benefit)** unless explicitly stated in the request.  

**Observations from Trajectory R16:**  
- `cohort_training` = true → Section **c** is required (not added in the example, leading to task failure).  
- `company_equipment` = true → Section **d** is required (not added in the example).  
- `support_requested` = false → Section **e** is excluded (correctly not added).  
- Sections **x** and **y** were added but are unrelated to the facts (untested possibility, not ruled out by evidence).  

**Unresolved Alternatives:**  
- The policy does not clarify whether "a" (Appointment) or "b" (Onboarding contact) are universally required. Their inclusion may depend on other unspecified factors.  

**Citations:**  
- Trajectory R16: `cohort_training` and `company_equipment` were true but sections **c** and **d** were omitted.  
- Task failure occurred due to missing required sections **c** and **d**.
</trajectory_skill>

<trajectory_skill id="R17">


### Provisional Skill

**Rule:**  
When `cross_city_move` is true but `support_requested` is false, **Relocation support (e)** is not required. Other sections like **Training schedule (c)** (if `cohort_training` is true) and **Equipment handover (d)** (if `company_equipment` is true) must be included. **Remote access (f)** may be required if `normally_remote` is true, but this was untested in this case.

**Evidence:**  
- Trajectory R17 added **e** (Relocation support) despite `support_requested` being false, which the policy likely ruled out. The task failed, indicating **e** was incorrect.  
- `cohort_training` and `company_equipment` were true, implying **c** and **d** should be required, but they were not added.  
- **a** (Appointment) was added and rewarded, but **b** (Onboarding contact) and **f** (Remote access) were untested.  

**Unresolved Alternatives:**  
- Whether **f** (Remote access) is required when `normally_remote` is true remains untested.  
- The role of **b** (Onboarding contact) in this context is unclear from the evidence.  

**Applicability:**  
This rule applies to cases where relocation support is explicitly not requested, but other conditions (training, equipment, remote work) are present. Alternative explanations (e.g., policy exceptions) cannot be ruled out without further data.
</trajectory_skill>

<trajectory_skill id="R18">


### Provisional Skill

**Rule:**  
- **Relocation support (e)** is required if `cross_city_move` is true **and** `support_requested` is true.  
- **Training schedule (c)** is required if `cohort_training` is true.  
- **Equipment handover (d)** is required if `company_equipment` is true.  
- **Appointment (a)** and **Onboarding contact (b)** are likely standard for all onboarding but are not explicitly tied to any fact.  
- **Remote access (f)** and **Anniversary benefit (y)** are not supported by the given facts and should be excluded.  

**Observations from Trajectory R18:**  
- Sections `a`, `b`, and `d` were added correctly (rewarded).  
- Section `f` was added but lacks factual justification (`normally_remote` is false, and remote access is not explicitly required).  
- Section `y` (Anniversary benefit) was added but is unrelated to the request.  
- Sections `c` (Training schedule) and `e` (Relocation support) were **not** added, despite being required by the facts (`cohort_training` = true, `cross_city_move` = true, `support_requested` = true).  

**Unresolved Alternatives:**  
- The policy may require `a` and `b` for all onboarding, but this is not confirmed by the evidence.  
- The absence of `c` and `e` in the draft caused task failure, even though `a`, `b`, and `d` were correct.  

**Conclusion:**  
Include `c` (Training schedule) and `e` (Relocation support) based on the facts. Exclude `f` and `y` unless additional policy links them to the facts.  

**Cited Trajectory:** R18 (steps 1–5, outcome: task_success = false).
</trajectory_skill>

<trajectory_skill id="R19">


### Provisional Skill for Onboarding Section Selection

**Supported Rules:**
- **Relocation Support (e)** is required if `support_requested = true` (regardless of `cross_city_move`). The employee explicitly requested relocation support, so **e** must be included.
- **Equipment Handover (d)** is required if `company_equipment = true`. The company issues equipment, so **d** must be included.
- **Appointment (a)** and **Onboarding Contact (b)** are standard sections required for all onboarding workflows.
- **Training Schedule (c)** is not required when `cohort_training = false` (employee does not attend training).
- **Remote Access (f)** is not required when `normally_remote = false` (employee works on-site).

**Unresolved Alternatives:**
- The inclusion of **Referral Award (x)** and **Anniversary Benefit (y)** in the example is unsupported by the given facts. These sections are unrelated to the employee’s relocation status, equipment issuance, or training participation.

**Evidence from Trajectory R19:**
- The draft included **a, b, c, f, x, y** but excluded **d** and **e**, leading to `task_success = false`. The correct sections should be **a, b, d, e**.
- `support_requested = true` (relocation support required) and `company_equipment = true` (equipment handover required) were not reflected in the final draft.

**Conclusion:**
Always include **a, b, d, e** when `support_requested` and `company_equipment` are true. Exclude **c** and **f** when `cohort_training` and `normally_remote` are false. Avoid adding **x** or **y** unless explicitly tied to referral or anniversary policies.
</trajectory_skill>

<trajectory_skill id="R20">


### Provisional Skill for Onboarding Work Order Section Selection

**Supported Rules:**
1. **Relocation Support (Section e)** is required when `support_requested` is true (observed in this case, as the employee requested relocation support). The trajectory failed to include this section, leading to task failure.
2. **Training Schedule (Section c)** is required when `cohort_training` is true (observed here, as the employee attends cohort training). This was omitted in the trajectory.
3. **Remote Access (Section f)** is not required when `normally_remote` is false (employee works on-site), though it was included in the trajectory. This may be an incorrect addition unless other untested policy conditions apply.
4. **Referral Award (Section x)** has no direct fact linkage in this case (no mention of referrals in the request), suggesting its inclusion was speculative and not evidence-based.

**Unresolved Alternatives:**
- The policy allows for sections to depend on **one or two facts**, but the exact mappings are not explicitly stated. For example, `Appointment (a)` and `Onboarding contact (b)` were correctly added, but their necessity could depend on unstated rules.
- **Equipment Handover (d)** was not added, which aligns with `company_equipment` being false, but this is not confirmed as a rule (evidence rules it out as unnecessary here).

**Excluded Possibilities:**
- Sections like `Anniversary benefit (y)` are irrelevant here due to lack of facts about tenure or milestones.

**Cited Observations:**
- Trajectory IDs: `R20` (initial request and steps).
- Key omissions: Sections `c` (Training schedule) and `e` (Relocation support) were excluded, directly linked to the observed facts `cohort_training` and `support_requested`, respectively. Their absence caused task failure.
</trajectory_skill>
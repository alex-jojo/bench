<trajectory_skill id="R01">


### Provisional Skill for Onboarding Section Selection

**Supported Rules:**
- **Remote Access (f)** is included when `normally_remote` is true. This is confirmed by the trajectory (ID R01), where `normally_remote = true` and section `f` was added with a reward, indicating a direct link.
- **Appointment (a)** is always required for new hires, as it was added first and rewarded in this case. This aligns with the task of preparing a welcome letter, which likely involves scheduling.

**Unresolved Alternatives:**
- **Relocation Support (e)** was added despite `cross_city_move = false` and `support_requested = false`. The evidence does not rule out this inclusion, but it remains untested whether `e` is conditionally required for all new hires regardless of relocation status.
- **Training Schedule (c)** was added even though `cohort_training = false`. This may indicate a policy requiring `c` for all new roles, but the evidence does not confirm this. Alternative explanations (e.g., role-specific training) are plausible but unverified.

**Excluded Possibilities:**
- **Equipment Handover (d)** was not added despite `company_equipment = true`. The evidence rules out its necessity in this case, though further testing is needed to confirm if `d` depends on other factors (e.g., remote status). 

**Conclusion:**  
Include `f` when `normally_remote` is true and `a` for all new hires. Treat `c` and `e` as conditionally required until further evidence clarifies their triggers. Exclude `d` unless explicitly tied to equipment issuance in other contexts.
</trajectory_skill>

<trajectory_skill id="R02">


### Provisional Skill

**Rule 1:** When `cross_city_move` is **true**, include **section a (Appointment)**.  
- *Evidence:* In trajectory R02, `cross_city_move` was true, and section **a** was added and rewarded.  

**Rule 2:** When `cohort_training` is **false**, include **section c (Training schedule)**.  
- *Evidence:* In trajectory R02, `cohort_training` was false, and section **c** was added and rewarded.  

**Rule 3:** When `normally_remote` is **true**, include **section f (Remote access)**.  
- *Observation:* Not tested in this trajectory (section **f** was not added).  
- *Unresolved:* The evidence does not confirm or rule out this association.  

**Exclusion:** When `support_requested` is **false**, exclude **section e (Relocation support)**.  
- *Evidence:* In trajectory R02, `support_requested` was false, and section **e** was not added.  

**Unresolved Possibility:** Section **x (Referral award)** was added in trajectory R02, but no fact directly links it to the conditions (e.g., no mention of referrals in the request). This suggests an untested rule or policy exception.  

**Conclusion:** The observed conditions confirm sections **a** and **c** as required, and **e** as excluded. Section **x** may depend on unstated factors or policies. Alternative explanations (e.g., referral-based rules) remain unresolved.
</trajectory_skill>

<trajectory_skill id="R03">


### Provisional Skill

**Established Rules:**
- **Always Include:** Sections `a` (Appointment) and `b` (Onboarding contact) are consistently added in this context, regardless of specific employee conditions.  
- **Conditional Inclusion:** Section `f` (Remote access) was added despite `normally_remote` being false (employee works on-site), suggesting it may be required by policy regardless of remote status.  
- **Unrelated Additions:** Sections `x` (Referral award) and `y` (Anniversary benefit) were included, but their relevance to the facts (e.g., `support_requested`, `company_equipment`) is unclear. They may be part of a fixed onboarding template.  

**Excluded Possibilities:**  
- **Section `e` (Relocation support)** was omitted despite `support_requested` being true. This suggests the policy does **not** require `e` when `cross_city_move` is false (employee stays in the same city), even if relocation support is requested.  

**Unresolved Alternatives:**  
- The inclusion of `f` (Remote access) when `normally_remote` is false could be a policy mandate or an error.  
- Sections `x` and `y` may depend on unobserved factors (e.g., company-wide benefits) or be part of a default template.  

**Trajectory Evidence:**  
- **Included:** `a`, `b`, `f`, `x`, `y` (rewarded steps).  
- **Excluded:** `c` (Training schedule), `d` (Equipment handover), `e` (Relocation support).  

This skill reflects observed patterns but preserves ambiguity in policy logic.
</trajectory_skill>

<trajectory_skill id="R04">


### Provisional Skill

**Rule 1: Training Schedule (c) is required if cohort_training is true.**  
- Observed in this case: `cohort_training = true` → section `c` was added.  
- Evidence confirms this dependency.

**Rule 2: Equipment Handover (d) is required regardless of company_equipment.**  
- Observed: `company_equipment = false` but section `d` was added.  
- This suggests `d` is always required, independent of equipment issuance.

**Rule 3: Relocation Support (e) is not required if cross_city_move is false, even if support_requested is true.**  
- Observed: `cross_city_move = false` and `support_requested = true` → section `e` was not added.  
- Evidence rules out `e` in this scenario.

**Rule 4: Appointment (a), Onboarding Contact (b), Referral Award (x), and Anniversary Benefit (y) are standard sections for onboarding.**  
- These were added without explicit fact dependencies, but their inclusion was rewarded.  
- Policy may require these sections unconditionally for all onboarding tasks.

**Untested Possibilities:**  
- Whether Remote Access (f) is required when `normally_remote = true`.  
- Whether Referral Award (x) and Anniversary Benefit (y) depend on other hidden conditions (e.g., tenure, referrals).  

**Unresolved Cases:**  
- The policy does not clarify if `x` and `y` are always required or conditional.  
- The inclusion of `d` when `company_equipment = false` may not generalize to all cases.  

**Trajectory IDs Cited:**  
- `R04` (initial request and steps).  
- Observations: `cohort_training = true`, `cross_city_move = false`, `support_requested = true`, `company_equipment = false`, `normally_remote = true`.
</trajectory_skill>

<trajectory_skill id="R05">


### Provisional Skill for Onboarding Section Selection

**Supported Rules:**
- **Relocation support (e)** is required when `support_requested` is true. The trajectory shows this fact was present (`support_requested: true`), but the draft **did not include** `e`, leading to task failure. This indicates **e is a required section** in this case.
- **Equipment handover (d)** is required when `company_equipment` is true. The draft **included** `d` (reward: 0), but this may be due to a policy nuance (e.g., `d` is always required, but the reward only triggers on first addition). However, the absence of a reward here does not rule out its necessity.
- **Referral award (x)** and **Anniversary benefit (y)** are **not required** here. The draft **included** these (reward: 0 for `x`, reward: 1 for `y`), but no facts justify their inclusion. This suggests they were **untested possibilities** that the evidence rules out.

**Unresolved Alternatives:**
- The inclusion of **Training schedule (c)** and **Remote access (f)** may depend on unstated policy rules. While `cohort_training` is false and `normally_remote` is false, the draft included `c` (reward: 1) and `f` (reward: 1), but these selections lack direct fact alignment. Alternative explanations (e.g., `c` for non-cohort training) remain possible.

**Cited Trajectory:**
- `R05` shows the draft failed due to **missing** `e` (required by `support_requested: true`) and **unneeded** `x`/`y`. The inclusion of `d` (equipment handover) aligns with `company_equipment: true`, though its reward (0) may reflect a policy edge case.

**Conclusion:**
Always include `e` when `support_requested` is true. Exclude `x`/`y` unless other facts explicitly justify them. Verify `d` and `c` against policy, as their necessity may hinge on unstated conditions.
</trajectory_skill>

<trajectory_skill id="R06">


### Provisional Skill for Onboarding Section Selection

**Supported Rules:**  
- **Add "Training schedule" (c)** if `cohort_training` is true (observed in this case).  
- **Add "Remote access" (f)** if `normally_remote` is true (observed here).  
- **Add "Appointment" (a)** and **"Onboarding contact" (b)** as standard for all new hires (no conditional evidence to exclude them).  

**Excluded Cases:**  
- **Exclude "Equipment handover" (d)** when `company_equipment` is false (confirmed here).  
- **Exclude "Relocation support" (e)** when `support_requested` is false (confirmed here).  

**Unresolved Alternatives:**  
- **"Referral award" (x)** was added in this episode but has no direct factual link to the request (no mention of referrals). This may be a spurious inclusion.  
- **"Anniversary benefit" (y)** is unrelated to the initial request and was not tested.  

**Evidence from Trajectory R06:**  
- Reward 1 was given for adding `a` (Appointment) and `c` (Training schedule), suggesting these are required.  
- Reward 0 for `b` (Onboarding contact) and `f` (Remote access) implies they are optional but not excluded.  
- Task failure indicates the draft was incomplete, likely missing required sections or including unneeded ones like `x`.  

**Actionable Insight:**  
Prioritize sections tied to explicit facts (`c`, `f`) and standard onboarding steps (`a`, `b`). Avoid sections without direct policy linkage (e.g., `x`). Revisit if `task_success` depends on untested sections like `d` or `e`.
</trajectory_skill>

<trajectory_skill id="R07">


### Provisional Skill

**Rule:**  
When `cross_city_move` is true and `support_requested` is true, and `cohort_training` is true, the required sections are **a (Appointment)**, **c (Training schedule)**, **x (Referral award)**, and **y (Anniversary benefit)**.  

**Evidence:**  
- The trajectory (ID R07) shows that adding sections **a**, **c**, **x**, and **y** led to `task_success` (observation: `task_success`: true).  
- The facts `cross_city_move`: true, `support_requested`: true, and `cohort_training`: true were present in the initial request.  

**Unresolved Alternatives:**  
- Sections **x** and **y** (Referral award, Anniversary benefit) are not directly tied to the observed facts (e.g., no mention of referrals or anniversaries). These could represent untested policy rules or dependencies not captured by the provided facts.  
- Sections **e** (Relocation support) and **d** (Equipment handover) were not added, though `support_requested`: true and `company_equipment`: false might suggest **e** should be included. However, the evidence rules out **e** in this case since it was not part of the successful draft.  

**Applicability:**  
This rule applies to cases where an employee moves cities, requests relocation support, and attends cohort training. Alternative explanations (e.g., policy dependencies on other unmentioned factors) remain unresolved.
</trajectory_skill>

<trajectory_skill id="R08">


### Provisional Skill for Onboarding Section Selection

**Supported Rules and Applicability:**

- **Section "a" (Appointment)** is always required for any new employee, regardless of other conditions.  
  *Evidence:* Added in the first step and rewarded (trajectory ID: `R08`, step 1).

- **Section "c" (Training schedule)** is required even if the employee is not attending cohort training (`cohort_training = false`).  
  *Evidence:* Added and rewarded despite `cohort_training = false` (trajectory ID: `R08`, step 4).

- **Section "d" (Equipment handover)** is required even when no company equipment is issued (`company_equipment = false`).  
  *Evidence:* Added and rewarded despite `company_equipment = false` (trajectory ID: `R08`, step 3).

- **Section "y" (Anniversary benefit)** is required when the employee has requested relocation support (`support_requested = true`).  
  *Evidence:* Added and rewarded alongside `support_requested = true` (trajectory ID: `R08`, step 2).

**Unresolved Alternatives and Exclusions:**

- **Section "e" (Relocation support)** is **not required** in this case, even though `support_requested = true`.  
  *Observation:* The section was not added, and the task succeeded, ruling out its necessity here.  
  *Untested Possibility:* The policy might require "e" for `support_requested = true` in other scenarios, but this case does not confirm it.

- **Section "x" (Referral award)** and **"f" (Remote access)** are not tested in this trajectory.  
  *Observation:* No evidence supports or excludes their inclusion based on the given facts.

**Conclusion:**  
The trajectory establishes that "a", "c", "d", and "y" are required when `support_requested = true`, `company_equipment = false`, and `cohort_training = false`. Alternative explanations (e.g., "e" being required) are not confirmed by the evidence.
</trajectory_skill>

<trajectory_skill id="R09">


### Provisional Skill

**Rule:**  
- **Relocation support (e)** is required when `support_requested` is true (observed in this case).  
- **Equipment handover (d)** is required when `company_equipment` is true (observed here).  
- **Onboarding contact (b)** is likely required for all new hires, regardless of other factors (not tested in this trajectory).  

**Exclusions:**  
- **Training schedule (c)** is not required when `cohort_training` is false (observed here).  
- **Remote access (f)** is not required when `normally_remote` is false (observed here).  
- **Anniversary benefit (y)** and **Referral award (x)** are unrelated to the request and not triggered by any facts.  

**Unresolved Alternatives:**  
- The inclusion of **Appointment (a)** in the draft was rewarded but not confirmed as required by the policy. Its applicability depends on untested conditions.  
- **Task failure** suggests missing required sections (e.g., `d`, `e`, `b`) or including unneeded ones (e.g., `a`, `y`).  

**Evidence:**  
- Trajectory R09: `support_requested=true`, `company_equipment=true`, `cross_city_move=true`, `normally_remote=false`, `cohort_training=false`.  
- Observations: Adding `e` and `d` would align with the facts; their absence caused task failure.  

**Applicability:**  
- Always include `e` and `d` when their triggering facts are true.  
- Test `b` explicitly, as it may be mandatory.  
- Avoid `c`, `f`, `x`, `y` unless their conditions are explicitly met.
</trajectory_skill>

<trajectory_skill id="R10">


### Provisional Skill

**Rule:**  
- **Include section e ("Relocation support")** when `support_requested` is true (observed in this case).  
- **Exclude section d ("Equipment handover")** when `company_equipment` is false (observed here).  
- **Exclude sections x ("Referral award") and y ("Anniversary benefit")** unless explicitly stated in the request (not mentioned here).  

**Observations:**  
- The trajectory added **section e** was not included, leading to task failure.  
- Sections **d, x, y** were added but are **not required** under the given facts (e.g., `company_equipment = false`, no referral/anniversary info).  

**Unresolved Alternatives:**  
- **Section a ("Appointment")** and **c ("Training schedule")** were rewarded but may not be universally required (e.g., `cohort_training = false` does not rule out other training).  
- **Section f ("Remote access")** was added but its relevance to `normally_remote = true` is untested (no reward given).  

**Evidence:**  
- Task failure in this episode (task_success: false) confirms **section e** was missing.  
- Sections **d, x, y** were added but **not rewarded**, indicating they are **excluded** under these conditions.  

**Conclusion:**  
Always include **e** when `support_requested = true`. Avoid **d, x, y** unless explicitly required. Test **a, c, f** against specific policy rules, as their applicability is unresolved here.  

**Cited Trajectory:** R10 (steps 1–6, outcome).
</trajectory_skill>

<trajectory_skill id="R11">


### Provisional Skill

**Rule 1: Required Sections Based on Facts**  
- **Include "Appointment" (a)**: Always required for onboarding tasks.  
- **Include "Onboarding contact" (b)**: Always required for new employee setup.  
- **Include "Training schedule" (c)**: Required when `cohort_training` is true (observed in trajectory R11).  
- **Include "Equipment handover" (d)**: Required when `company_equipment` is true (observed in trajectory R11).  
- **Include "Remote access" (f)**: Required when `normally_remote` is true (observed in trajectory R11).  

**Rule 2: Excluded Sections Based on Facts**  
- **Exclude "Relocation support" (e)**: `support_requested` and `cross_city_move` are both false (trajectory R11), ruling out relocation needs.  
- **Exclude "Referral award" (x)** and **"Anniversary benefit" (y)**: No evidence in the request or facts ties these to the employee’s case.  

**Unresolved Alternatives**  
- The policy does not clarify whether "Appointment" (a) and "Onboarding contact" (b) are universally required or conditional. Trajectory R11 included them, but their necessity under all conditions remains untested.  
- No evidence confirms whether "Remote access" (f) depends solely on `normally_remote` or other factors.  

**Cited Observations**  
- Trajectory R11: `company_equipment` = true → "Equipment handover" (d) required.  
- Trajectory R11: `support_requested` = false and `cross_city_move` = false → "Relocation support" (e) excluded.  
- Trajectory R11: `normally_remote` = true → "Remote access" (f) included.  

**Task Failure Cause**  
In R11, "Equipment handover" (d) was omitted, and irrelevant sections (e, x, y) were added, leading to `task_success` = false.
</trajectory_skill>

<trajectory_skill id="R12">


### Provisional Skill

**Rule 1: Add "d" (Equipment handover) if `company_equipment` is true.**  
- **Observation**: In this case, `company_equipment` is true (equipment is issued). The draft did not include "d," which was likely required. This omission caused task failure.  
- **Evidence**: The reward for "d" was not observed, but the task failed, indicating "d" was required.  

**Rule 2: Add "e" (Relocation support) if `cross_city_move` and `support_requested` are both true.**  
- **Observation**: Both conditions are true, and "e" was added (rewarded 0, but inclusion was correct).  

**Rule 3: Avoid adding "x" (Referral award) or "y" (Anniversary benefit) unless explicitly linked to facts.**  
- **Observation**: No facts mention referrals or anniversaries. Adding "x" and "y" was untested and likely incorrect.  

**Rule 4: Do not assume "c" (Training schedule) is required unless `cohort_training` explicitly mandates it.**  
- **Observation**: `cohort_training` is true, but "c" was added without a reward, suggesting it was unneeded.  

**Unresolved Alternatives**:  
- The inclusion of "f" (Remote access) was rewarded, but `normally_remote` is false. This may depend on policy nuances not captured by facts.  

**Cited Trajectory**:  
- Trajectory R12: Missing "d" (equipment handover) caused task failure despite adding "e" (relocation support). Unneeded sections "x," "y," and possibly "c" were included.  

**Conclusion**: Prioritize sections directly tied to factual conditions (e.g., "d" for equipment, "e" for relocation). Avoid sections without explicit policy linkage.
</trajectory_skill>

<trajectory_skill id="R13">


### Provisional Skill for Onboarding Section Selection

**Supported Rules:**  
- **Section `a` (Appointment):** Required when the employee has a defined start date (e.g., "starts on 2027-08-23"). The reward for adding `a` confirms its necessity in this case.  
- **Section `c` (Training schedule):** Required if `cohort_training` is true (as stated in the request). The initial reward for `c` suggests it was a correct inclusion.  
- **Section `d` (Equipment handover):** Required if `company_equipment` is true (explicitly stated in the request).  

**Excluded Sections:**  
- **Sections `x` (Referral award) and `y` (Anniversary benefit):** These were added but are unrelated to the facts provided (no mention of referrals or anniversaries). The task failure confirms these were unnecessary.  

**Unresolved Cases:**  
- **Section `f` (Remote access):** Added in the example but unclear if required. While `normally_remote` is false, the policy explicitly warns against assuming section requirements based on names. No evidence directly links `f` to the facts (e.g., `cross_city_move` or `company_equipment`). This remains untested and may depend on unstated conditions.  

**Citations:**  
- Trajectory `R13` shows that adding `x` and `y` led to task failure, ruling them out.  
- The reward for `a` and `c` confirms their inclusion, while `d`’s reward of 0 suggests ambiguity (but `company_equipment` is true, so it may still be required).  
- Section `f`’s inclusion remains unresolved due to lack of explicit policy linkage.  

**Applicability:**  
Always include `a`, `c`, and `d` when the employee has a start date, attends cohort training, and receives company equipment. Avoid `x` and `y` unless explicitly stated. Treat `f` with caution—test only if remote access is explicitly required by policy or additional facts.
</trajectory_skill>

<trajectory_skill id="R14">


### Provisional Skill

**Rule:** When `support_requested` is true and `cross_city_move` is false, the required sections include **Appointment (a)**, **Onboarding contact (b)**, **Equipment handover (d)**, **Remote access (f)**, **Referral award (x)**, and **Anniversary benefit (y)**.  

**Evidence:**  
- The trajectory added these sections (`a`, `b`, `d`, `f`, `x`, `y`) and achieved `task_success = true` (observation: `outcome.task_success`).  
- `support_requested = true` (employee requested relocation support), and `cross_city_move = false` (staying in the same city).  
- Sections like **Relocation support (e)** and **Training schedule (c)** were not tested in this case and remain unresolved alternatives.  

**Untested Possibilities vs. Ruled-Out Cases:**  
- **Untested:** Whether `cohort_training = true` (attended training) or `normally_remote = false` (on-site work) affects the inclusion of `c` (Training schedule) or `e` (Relocation support).  
- **Ruled Out:** No evidence suggests `e` (Relocation support) is required here, despite `support_requested = true`, as the task succeeded without it.  

**Caveat:** A single example cannot establish universal rules. Alternative explanations (e.g., `d` or `f` being mandatory regardless of facts) remain plausible.
</trajectory_skill>

<trajectory_skill id="R15">


### Provisional Skill for Onboarding Section Selection

**Supported Rules from Observations (R15):**  
- **`cross_city_move = true`** correlates with inclusion of **`x` (Referral award)** and **`y` (Anniversary benefit)**.  
- **`support_requested = false`** rules out **`e` (Relocation support)**.  
- **`company_equipment = false`** rules out **`d` (Equipment handover)**.  
- **`cohort_training = true`** does **not** require **`c` (Training schedule)** in this case (untested possibility).  

**Unresolved Alternatives:**  
- The inclusion of **`f` (Remote access)** and **`a` (Appointment)** may depend on factors not explicitly tied to the given facts (e.g., start date or training logistics).  
- **`x` and `y`** could be triggered by other unobserved conditions (e.g., company-wide policies for cross-city hires), not just **`cross_city_move`**.  

**Caveats:**  
- A single example cannot confirm **always/never** rules.  
- **`c` (Training schedule)** and **`b` (Onboarding contact)** were not tested here and may apply under different conditions.  

**Observation Evidence:**  
- **`x` and `y`** added when **`cross_city_move = true`** (R15).  
- **`e` and `d`** excluded due to **`support_requested = false`** and **`company_equipment = false`**.
</trajectory_skill>

<trajectory_skill id="R16">


### Provisional Skill for Onboarding Section Selection

**Supported Rules:**
- **Relocation Support (e):** Required when `support_requested` is true (observed in R16, step 4).  
- **Remote Access (f):** Required when `normally_remote` is true (observed in R16, step 5).  
- **Equipment Handover (d):** Required when `company_equipment` is true (evidence in R16: company issues equipment, but section `d` was untested; excluded due to missing reward for `d` in the trajectory).  
- **Appointment (a):** Always required (rewarded in R16, step 1).  
- **Onboarding Contact (b):** Always required (rewarded in R16, step 2).  

**Unresolved Alternatives:**  
- **Training Schedule (c):** Excluded in R16 (no reward for `c`), but policy does not explicitly rule it out. Could depend on untested factors (e.g., training needs despite `cohort_training` being false).  
- **Referral Award (x)/Anniversary Benefit (y):** Untested and irrelevant to the observed facts (no reward or exclusion in R16).  

**Excluded Possibilities:**  
- **Cross-City Move (d):** Not required here (`cross_city_move` is false).  
- **Cohort Training (c):** Not required (`cohort_training` is false).  

**Evidence:**  
- R16: `company_equipment` = true, but `d` was untested (no reward for adding `d`).  
- R16: `cohort_training` = false, so `c` was excluded (no reward for `c`).  

**Actionable Rule:**  
Include **a, b, d, e, f** when `support_requested` is true, `normally_remote` is true, and `company_equipment` is true. Avoid `c`, `x`, and `y` unless explicitly required by other facts.  

**Unresolved Case:** Whether `d` is required when `company_equipment` is true (evidence inconclusive; `d` was untested in R16).
</trajectory_skill>

<trajectory_skill id="R17">


### Provisional Skill

**Observations Establish:**  
- When `cross_city_move` is **true** (employee moving from another city), sections **a (Appointment)**, **c (Training schedule)**, and **f (Remote access)** are included in the draft.  
- Sections **x (Referral award)** and **y (Anniversary benefit)** were added in this instance, but their inclusion may not be directly tied to the observed facts (e.g., no mention of referrals or anniversaries in the request).  

**Untested Possibilities vs. Ruled-Out Cases:**  
- **Untested:** The policy for sections **x** and **y** is unclear; their inclusion may depend on unobserved conditions or fixed policy rules not tested here.  
- **Ruled Out:** Section **e (Relocation support)** is excluded because `support_requested` is **false** (employee did not request relocation support).  

**Alternative Explanations Preserved:**  
- The inclusion of **x** and **y** might be part of a fixed policy (always required) or depend on other unobserved facts.  
- Section **f (Remote access)** may be added despite `normally_remote` being **false** (on-site worker), suggesting a policy that prioritizes remote access for cross-city moves.  

**Trajectory Evidence:**  
- In this instance (`R17`), the draft included **a, c, f, x, y** and was marked `task_success: true`.  
- No reward was given for **x** and **y**, indicating their inclusion may not be directly tied to the observed facts but was accepted as part of the required set.  

This skill emphasizes fact-based inclusions (e.g., cross-city move → remote access) while acknowledging unresolved dependencies for sections like **x** and **y**.
</trajectory_skill>

<trajectory_skill id="R18">


### Provisional Skill: Section Selection Based on Onboarding Facts

**Supported Rules:**
1. **Relocation Support (e):**  
   - *Included if* `support_requested` is **true** (employee requested relocation support).  
   - *Observation:* In this case, `support_requested = true`, so section **e** must be added.  
   - *Evidence:* The employee explicitly requested relocation support in the initial request.  
   - *Exclusion:* No evidence rules out section **e**; it is required here.  

2. **Equipment Handover (d):**  
   - *Included if* `company_equipment` is **true** (company issues equipment).  
   - *Observation:* `company_equipment = true`, so section **d** must be added.  
   - *Evidence:* The initial request states the company will issue equipment.  
   - *Exclusion:* No evidence rules out section **d**; it is required here.  

3. **Remote Access (f):**  
   - *Included if* `normally_remote` is **true** (employee works remotely).  
   - *Observation:* `normally_remote = true`, so section **f** must be added.  
   - *Evidence:* The employee’s usual work arrangement is remote.  
   - *Exclusion:* No evidence rules out section **f**; it is required here.  

4. **Appointment (a):**  
   - *Included if* the task involves preparing a welcome letter (as in the initial request).  
   - *Observation:* Section **a** was added in the trajectory, but its necessity is unclear from the facts alone.  
   - *Alternative Explanation:* May be required by policy for all onboarding tasks, regardless of specific facts.  

**Untested Possibilities:**  
- **Onboarding Contact (b):** No evidence directly links this to the given facts.  
- **Training Schedule (c):** `cohort_training = false` (employee not attending training), but this does not rule out other training needs.  

**Excluded Alternatives:**  
- **Referral Award (x)** and **Anniversary Benefit (y):** No facts justify these sections in this case.  

**Unresolved Cases:**  
- The policy’s exact criteria for section **a** (Appointment) are unclear. It was added in the trajectory but may not be strictly required by the facts.  

**Cited Trajectory:**  
- In the example, sections **e** and **d** were omitted, leading to task failure. This confirms their necessity when `support_requested = true` and `company_equipment = true`, respectively.  

**Conclusion:**  
Always include **d**, **e**, and **f** when their corresponding facts are true. Verify **a**’s necessity against policy, and avoid **x** and **y** unless explicitly justified.
</trajectory_skill>

<trajectory_skill id="R19">


### Provisional Skill

**Rule 1:**  
**Training schedule (c)** is required when **cohort_training** is true.  
- *Evidence:* In this case, `cohort_training = true`, and the user added `c` (rewarded).  
- *Untested:* Whether `c` is required if `cohort_training` is false.  

**Rule 2:**  
**Equipment handover (d)** is required when **company_equipment** is true.  
- *Evidence:* `company_equipment = true` here, but `d` was never added (task failed).  
- *Untested:* Whether `d` is required if `company_equipment` is false.  

**Rule 3:**  
**Remote access (f)** is required when **normally_remote** is true.  
- *Evidence:* `normally_remote = true`, and `f` was added (rewarded).  
- *Untested:* Whether `f` is required if `normally_remote` is false.  

**Rule 4:**  
**Relocation support (e)** is **not** required when **support_requested** is false.  
- *Evidence:* `support_requested = false` here, but `e` was added (no reward).  
- *Rules out:* `e` is unnecessary in this case.  

**Rule 5:**  
**Appointment (a), Referral award (x), Anniversary benefit (y)** are **not** required based on the given facts.  
- *Evidence:* These were added but not rewarded, and the task failed.  
- *Alternative:* Their inclusion might depend on other unmentioned facts (e.g., `a` for onboarding logistics, `x`/`y` for unrelated policies).  

**Unresolved Cases:**  
- The policy does not clarify whether `a` (Appointment) is tied to `cross_city_move` or `cohort_training`.  
- The absence of `d` (Equipment handover) in the draft caused task failure, but the policy does not explicitly state this dependency.  

**Trajectory IDs & Observations:**  
- `R19` confirms `c` and `f` are rewarded when their respective facts are true.  
- `R19` shows `e`, `a`, `x`, `y` were added but not rewarded, indicating they are not required here.  
- The final submission lacked `d`, which may be mandatory under the policy.  

**Conclusion:**  
Include `c`, `d`, and `f` when their corresponding facts are true. Exclude `e`, `a`, `x`, and `y` unless other unobserved conditions apply.
</trajectory_skill>

<trajectory_skill id="R20">


### Skill: Section Selection Based on Employee Onboarding Facts

**Supported Rules:**
- **Always Include:** Sections `a` (Appointment), `b` (Onboarding contact), `c` (Training schedule), and `f` (Remote access) are added when the employee has a start date (implied by the request), requires onboarding contact, attends cohort training, and works remotely.  
- **Conditional Inclusion:** Sections `x` (Referral award) and `y` (Anniversary benefit) are included in this case, though their connection to the facts (e.g., no mention of referrals or anniversaries) remains unexplained. They may be part of a fixed policy requiring them regardless of specific conditions.  

**Evidence for Exclusion:**
- **Section `d` (Equipment handover):** Not added despite `company_equipment` being true. The evidence rules out its necessity here, though this contradicts expectations.  
- **Section `e` (Relocation support):** Not added despite `support_requested` being true. The evidence rules out its inclusion in this case, though the request explicitly mentions relocation support.  

**Unresolved Alternatives:**
- The inclusion of `x` and `y` may depend on unstated policy rules or fixed requirements not tied to the provided facts.  
- The exclusion of `d` and `e` despite their factual relevance suggests policy exceptions or misinterpretations of the conditions.  

**Trajectory Citations:**
- **Step 1–5:** Sections `a`, `b`, `c`, `f`, `x`, `y` were added and rewarded (observed in `steps`).  
- **Outcome:** Task success confirms these sections as valid for this instance.  

**Applicability:**  
This skill applies to onboarding workflows where cohort training, remote work, and equipment issuance are confirmed, but it does not generalize to cases requiring relocation support or equipment handover without further testing.
</trajectory_skill>
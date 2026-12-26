<trajectory_skill id="R01">


### Provisional Skill

**Rule:**  
- **Onboarding contact (b)** is required for all onboarding tasks, as it provides contact information for the employee.  
- **Remote access (f)** is required when `normally_remote` is true, as the employee will work remotely.  
- **Equipment handover (d)** is excluded when `company_equipment` is false.  
- **Relocation support (e)** is excluded when `support_requested` is false.  
- **Training schedule (c)** is excluded when `cohort_training` is false.  

**Observations from Trajectory R01:**  
- The draft included `d` (Equipment handover) and `x`/`y` (Referral award, Anniversary benefit), which are unrelated to the facts (`company_equipment = false`, `support_requested = false`, `cohort_training = false`).  
- The correct sections should be `b` (Onboarding contact) and `f` (Remote access), as these align with `normally_remote = true` and standard onboarding requirements.  

**Unresolved Alternatives:**  
- `Appointment (a)` was added but not required, as the task focused on the welcome letter, not scheduling.  
- `Referral award (x)` and `Anniversary benefit (y)` were added but have no factual basis in the request.  

**Evidence:**  
- `company_equipment = false` → `d` excluded.  
- `normally_remote = true` → `f` required.  
- `support_requested = false` → `e` excluded.  
- `cohort_training = false` → `c` excluded.  
- `b` is a standard onboarding requirement.  

**Provisional Rule:**  
Include `b` and `f` when `normally_remote = true`. Exclude `d`, `e`, and `c` based on their respective fact conditions. Avoid adding sections without factual alignment (e.g., `x`, `y`).
</trajectory_skill>

<trajectory_skill id="R02">


### Provisional Skill

**Observations:**  
- The trajectory includes adding sections **a (Appointment)**, **e (Relocation support)**, and **y (Anniversary benefit)**, which were submitted successfully.  
- The employee’s facts: `cross_city_move = false`, `support_requested = false`, `normally_remote = true`, `company_equipment = true`, `cohort_training = true`.  

**Established Rules:**  
1. **Section a (Appointment)** is included in all cases (always applies).  
2. **Section e (Relocation support)** is added even when `support_requested = false` and `cross_city_move = false`, suggesting it may depend on other unobserved factors (e.g., `normally_remote = true` or a fixed policy).  
3. **Section y (Anniversary benefit)** is added, though its relevance to the request is unclear (e.g., tied to start date or role).  

**Untested Possibilities:**  
- Sections **c (Training schedule)** and **d (Equipment handover)** are untested here (employee attends cohort training and receives equipment, but these sections were not added).  
- Sections **f (Remote access)** and **x (Referral award)** are not addressed in this instance.  

**Unresolved Cases:**  
- The inclusion of **e (Relocation support)** despite `support_requested = false` and `cross_city_move = false` lacks explicit policy justification.  
- The role of `normally_remote = true` in triggering **y (Anniversary benefit)** remains speculative.  

**Citations:**  
- Trajectory IDs: `R02` (steps 1–4).  
- Observations: `task_success = true` with draft `["a", "e", "y"]`.  

**Conclusion:**  
This instance supports adding **a** as a fixed requirement and **e/y** under conditions where `normally_remote = true`, but alternative explanations (e.g., policy defaults, unobserved dependencies) remain unresolved.
</trajectory_skill>

<trajectory_skill id="R03">


### Provisional Skill

**Rule:**  
- **Relocation support (e)** is required when `support_requested` is true (observed in this case).  
- **Equipment handover (d)** is required when `company_equipment` is true (observed here).  
- **Remote access (f)** is required when `normally_remote` is true (observed here).  

**Observations:**  
- The trajectory included `e` (correctly added due to `support_requested = true`), but excluded `d` and `f` (both required by their respective facts).  
- Unneeded sections like `x` (Referral award) and `y` (Anniversary benefit) were added, which are unrelated to the facts.  
- `a` (Appointment) and `b` (Onboarding contact) were added but their necessity is unresolved; the policy does not explicitly link them to the observed facts.  

**Unresolved Alternatives:**  
- The policy does not clarify whether `a` or `b` are required for all onboarding tasks.  
- The failure to include `d` and `f` in the draft caused the task to fail, despite `e` being correctly added.  

**Evidence:**  
- `support_requested = true` → `e` must be included (observed in steps).  
- `company_equipment = true` → `d` must be included (not observed in steps).  
- `normally_remote = true` → `f` must be included (not observed in steps).  
- `cross_city_move = false` and `cohort_training = false` do not trigger any sections in this case.  

**Conclusion:**  
Future tasks must include **d**, **e**, and **f** when their respective facts are true. Avoid adding sections like `x` and `y` unless explicitly required by other facts. The applicability of `a` and `b` remains uncertain without further policy clarification.  

**Trajectory IDs:** R03 (observed in steps and outcome).
</trajectory_skill>

<trajectory_skill id="R04">


### Provisional Skill

**Rule:**  
- **Include "d" (Equipment handover)** when `company_equipment` is **true** (as in this case).  
- **Include "c" (Training schedule)** when `cohort_training` is **true** (as in this case).  
- **Include "a" (Appointment)** and **"b" (Onboarding contact)** for all new hires, as these are foundational to onboarding.  

**Exclusions:**  
- **Exclude "e" (Relocation support)** when `support_requested` is **false** (as in this case).  
- **Exclude "y" (Anniversary benefit)** unless explicitly tied to a milestone not mentioned here.  

**Unresolved Alternatives:**  
- The policy does not clarify whether `normally_remote` affects **"f" (Remote access)** or **"d" (Equipment handover)**.  
- The inclusion of **"y" (Anniversary benefit)** in the draft was unrewarded, suggesting it is not required here, but the policy does not explicitly rule it out.  

**Evidence:**  
- Trajectory `R04` failed because **"d"** was omitted despite `company_equipment` being **true**.  
- **"c"** was added but unrewarded, but it aligns with `cohort_training` being **true**.  
- **"y"** was added but not required, indicating it is not universally mandatory.  

**Applicability:**  
This rule applies to onboarding workflows where `company_equipment` and `cohort_training` are explicitly stated. Alternative explanations (e.g., "y" being optional) remain valid unless policy explicitly mandates them.
</trajectory_skill>

<trajectory_skill id="R05">


### Provisional Skill

**Rule:**  
When an employee is moving from another city (`cross_city_move = true`) and has requested relocation support (`support_requested = true`), but the company is not issuing equipment (`company_equipment = false`) and the employee is not attending cohort training (`cohort_training = false`), the required sections include **Appointment (a)**, **Equipment handover (d)**, **Referral award (x)**, and **Anniversary benefit (y)**.

**Observations:**  
- The trajectory successfully added sections `a`, `d`, `x`, and `y` for this case.  
- Despite `support_requested = true` and `cross_city_move = true`, **Relocation support (e)** was not added, indicating it may not be required under these conditions.  
- **Remote access (f)** and **Training schedule (c)** were not added, suggesting they are not triggered by the given facts.  

**Untested Possibilities vs. Ruled Out Cases:**  
- **Unruled out:** The inclusion of `x` (Referral award) and `y` (Anniversary benefit) may depend on other unobserved factors (e.g., referral status, tenure).  
- **Ruled out:** `e` (Relocation support) is not required here, even with `support_requested = true`.  

**Caveats:**  
- A single example cannot confirm universal rules. Alternative explanations (e.g., policy exceptions, missing data) remain possible.  
- Trajectory ID `R05` confirms this specific configuration, but further testing is needed to generalize.
</trajectory_skill>

<trajectory_skill id="R06">


### Provisional Skill

**Rule:** When an employee is moving from another city (`cross_city_move: true`) but has not requested relocation support (`support_requested: false`), and works remotely (`normally_remote: true`) without company-issued equipment (`company_equipment: false`), the required sections are **Appointment (a)**, **Referral award (x)**, and **Anniversary benefit (y)**. 

**Evidence:**  
- The trajectory added sections `a`, `x`, and `y` and achieved `task_success: true`.  
- No reward was given for `c` (Training schedule) or `d` (Equipment handover), implying these were not required here despite `cohort_training: true` and `company_equipment: false`.  

**Unresolved Alternatives:**  
- **Untested:** Whether `c` (Training schedule) is required for `cohort_training: true` (policy may require it independently).  
- **Excluded:** `e` (Relocation support) is not needed here due to `support_requested: false`, even though `cross_city_move: true`.  

**Note:** This rule applies only to this specific combination of facts. A single example cannot establish universal rules.
</trajectory_skill>

<trajectory_skill id="R07">


### Provisional Skill

**Rule:** When an employee is moving from another city (`cross_city_move: true`) and has requested relocation support (`support_requested: true`), the sections **a (Appointment)**, **b (Onboarding contact)**, and **y (Anniversary benefit)** are required.  

**Evidence:**  
- In trajectory `R07`, the employee met both `cross_city_move: true` and `support_requested: true`. The successful submission included sections `a`, `b`, and `y`, earning a reward of 3 points.  
- Other sections like `e (Relocation support)` were not added, but the task succeeded, indicating they are not required in this context.  

**Unresolved Alternatives:**  
- The inclusion of `y (Anniversary benefit)` despite no mention of anniversaries in the request remains unexplained by the facts. This may reflect a hidden policy or an anomaly in the data.  
- Alternative explanations (e.g., `e` instead of `y`) are not ruled out by the evidence, as the policy allows for dependencies on one or two facts.  

**Exclusions:**  
- Sections like `d (Equipment handover)` or `c (Training schedule)` were not added, and the task succeeded, suggesting they are not required here.  

**Applicability:**  
This rule applies to cases where both `cross_city_move` and `support_requested` are true. It does not generalize to other combinations of facts.
</trajectory_skill>

<trajectory_skill id="R08">


### Provisional Skill

**Rule:**  
When `support_requested` is **true**, include **section e** ("Relocation support"). When `cohort_training` is **true**, include **section c** ("Training schedule"). Exclude **section x** ("Referral award") unless explicitly indicated by the request.  

**Observations from Trajectory R08:**  
- The employee requested relocation support (`support_requested = true`), but **section e** was not added. This omission likely caused task failure.  
- The employee will attend cohort training (`cohort_training = true`), but **section c** ("Training schedule") was not added. This may have also contributed to failure.  
- **Section x** ("Referral award") was added, but the request contained no indication of a referral, making this an untested and likely incorrect inclusion.  

**Unresolved Alternatives:**  
- The policy may require additional sections (e.g., `d` for equipment handover if `company_equipment` were true, but it was false here).  
- The exact mapping between facts and sections (e.g., whether `normally_remote` affects `f` ["Remote access"]) remains unspecified in the reference material.  

**Cited Trajectory:**  
- Trajectory R08 failed because required sections (`c`, `e`) were missing, and an irrelevant section (`x`) was added.
</trajectory_skill>

<trajectory_skill id="R09">


### Provisional Skill

**Observations Establish:**  
In this case, the draft successfully included **"Appointment" (a)**, **"Referral award" (x)**, and **"Anniversary benefit" (y)**, which were rewarded and led to task success. The evidence confirms these sections are applicable under the given conditions:  
- `cross_city_move = true` (employee moving from another city)  
- `support_requested = false` (no relocation support requested)  
- `normally_remote = false` (on-site work)  
- `company_equipment = false` (no equipment issued)  
- `cohort_training = true` (attending training)  

**Untested Possibilities vs. Ruled-Out Cases:**  
- **Ruled out:** Sections like **"Relocation support" (e)** are not required here, as `support_requested = false` and the policy may exclude them when no request is made.  
- **Untested:** Sections like **"Training schedule" (c)** or **"Equipment handover" (d)** were not added but are not explicitly excluded by the facts. Their applicability remains unresolved in this instance.  

**Applicability & Alternatives:**  
The example suggests **a, x, y** are required for this configuration, but this cannot be generalized as an "always" rule. Alternative explanations include:  
1. **Policy-specific triggers** (e.g., "Referral award" and "Anniversary benefit" are mandatory for all onboarding, regardless of facts).  
2. **Missing context** (e.g., other hidden rules in the reference material not reflected in the given facts).  

**Cited Trajectory:**  
- Trajectory `R09` confirmed inclusion of **a, x, y** with task success.  
- No evidence supports or contradicts the inclusion of **c, d, e** in this case.  

**Preserved Alternatives:**  
Further testing is needed to determine if **c** (training schedule) or **d** (equipment handover) are conditionally required based on `cohort_training = true` or `company_equipment = false`.
</trajectory_skill>

<trajectory_skill id="R10">


### Provisional Skill for Onboarding Section Selection

**Supported Rules & Observations**  
- **Appointment (a)** is included in all cases observed (trajectory R10). This suggests it may be a mandatory section for onboarding, regardless of specific employee conditions.  
- **Training schedule (c)** was added despite `cohort_training` being false. This indicates that the name of the section does not necessarily dictate its inclusion, and other policy factors (e.g., start date or role-specific requirements) might trigger its inclusion.  
- **Referral award (x)** and **Anniversary benefit (y)** were included in this case. While the initial request does not explicitly mention referrals or anniversaries, their inclusion suggests these sections might be part of a standard onboarding package or triggered by implicit company policies not detailed in the facts.  

**Excluded Possibilities**  
- **Relocation support (e)** was not added, consistent with `support_requested` being false. The evidence rules out its inclusion here.  
- **Equipment handover (d)** was not added, though `company_equipment` is true. This remains an unresolved alternative; the evidence does not confirm whether this section is conditionally excluded or simply untested in this scenario.  

**Unresolved Alternatives**  
- The inclusion of **Training schedule (c)** when `cohort_training` is false and the exclusion of **Equipment handover (d)** when `company_equipment` is true require further validation. A single example cannot establish universal rules.  

**Cited Trajectory**  
- Trajectory R10 (task_success: true) confirms the selection of sections `a`, `c`, `x`, `y` under the given facts.
</trajectory_skill>

<trajectory_skill id="R11">


### Provisional Skill

**Rule:**  
- Add **"Appointment" (a)** when a start date is specified (e.g., "starts on 2027-08-09").  
- Add **"Training schedule" (c)** if **cohort_training** is true (employee attends cohort training).  
- Add **"Equipment handover" (d)** if **company_equipment** is true (equipment is issued).  
- **Relocation support (e)** is **not required** if **support_requested** is false, despite **cross_city_move** being true.  
- **"Anniversary benefit" (y)** and **"Referral award" (x)** are **not required** unless explicitly triggered by facts not present here (e.g., no mention of anniversaries or referrals).  

**Evidence from Trajectory (R11):**  
- **"Appointment" (a)** was rewarded (step 1), confirming its inclusion for a start date.  
- **"Relocation support" (e)** was added but **not rewarded**, indicating it is **not required** when **support_requested** is false.  
- **"Anniversary benefit" (y)** was rewarded (step 3), suggesting it may be tied to **normally_remote** being true, but this is **unconfirmed** due to lack of explicit policy linkage.  
- **"Referral award" (x)** was not rewarded (step 4), confirming it is irrelevant here.  

**Unresolved Alternatives:**  
- The policy may require **"Training schedule" (c)** and **"Equipment handover" (d)** based on their respective facts (cohort_training and company_equipment), but these were **not tested** in the trajectory.  
- **"Remote access" (f)** is untested but may be relevant to **normally_remote** being true.  

**Conclusion:**  
The correct draft should include **a, c, d** (based on confirmed facts). **e, y, x** are either unrequired or untested. The failure in R11 stemmed from including **e** (unsupported by **support_requested**) and **y/x** (unrelated to the request).
</trajectory_skill>

<trajectory_skill id="R12">


### Skill: Section Selection Based on Onboarding Facts

**Supported Rules:**
- **Equipment handover (d)** is required when `company_equipment` is true (observed in this case).  
- **Remote access (f)** is required when `normally_remote` is true (observed here).  
- **Relocation support (e)** is **not required** if `support_requested` is false (as in this case). The inclusion of `e` in the trajectory was incorrect, as it violates the policy.  
- **Referral award (x)** and **Anniversary benefit (y)** are unrelated to the given facts and should never be added unless explicitly triggered by other conditions (not present here).  

**Unresolved Alternatives:**  
- The policy does not clarify whether **Appointment (a)** or **Onboarding contact (b)** is universally required, but their inclusion in the trajectory did not lead to task success, suggesting they may not be mandatory here.  

**Excluded Possibilities:**  
- The trajectory’s addition of `e`, `x`, and `y` is invalid under the observed conditions.  

**Citations:**  
- Trajectory `R12` shows failure after adding `e`, `x`, and `y`, confirming their exclusion.  
- `d` and `f` are supported by the facts (`company_equipment` and `normally_remote`).
</trajectory_skill>

<trajectory_skill id="R13">


### Provisional Skill

**Rule:** When an employee moves from another city (`cross_city_move = true`) and requests relocation support (`support_requested = true`), the required sections are **"Appointment" (a)**, **"Referral award" (x)**, and **"Anniversary benefit" (y)**. 

**Evidence:**  
- The trajectory added sections `a`, `x`, and `y` for this case, and the task succeeded (`task_success = true`).  
- The facts `cross_city_move = true` and `support_requested = true` were present in the request.  

**Unresolved Alternatives:**  
- The policy does not explicitly link `support_requested` to `x` or `y`. Other sections like `e` (Relocation support) or `d` (Equipment handover) were not tested here but might be relevant under different conditions.  
- The inclusion of `x` and `y` (Referral award, Anniversary benefit) for a new hire with no prior tenure or referral context remains unexplained by the facts provided.  

**Excluded Possibilities:**  
- Sections like `c` (Training schedule) or `f` (Remote access) were not added and are not required here, as `cohort_training = false` and `normally_remote = true` do not trigger them.  

**Caveat:** A single example cannot establish universal rules. This skill applies only to this instance and similar cases with the same fact combination.
</trajectory_skill>

<trajectory_skill id="R14">


### Provisional Skill for Onboarding Section Selection

**Supported Rules Based on Observations (R14):**  
1. **Always Required Sections:**  
   - **a (Appointment)** and **b (Onboarding contact)** are included in all cases, as they were added first and rewarded without conditional checks.  
   - **c (Training schedule)** was included despite `cohort_training = false`, suggesting it may be required for all new roles regardless of cohort attendance.  

2. **Conditional Inclusion:**  
   - **f (Remote access)** was added when `company_equipment = true`, indicating it is required if equipment is issued.  
   - **x (Referral award)** was included despite no explicit mention of referrals in the request, implying it may be a default addition or tied to unobserved factors (e.g., `support_requested = true`).  

3. **Excluded Sections:**  
   - **e (Relocation support)** was omitted even though `support_requested = true`, but `cross_city_move = false` likely excludes it (policy may require `e` only if `cross_city_move = true`).  
   - **d (Equipment handover)** was not added despite `company_equipment = true`, suggesting it may not be required in this context or depends on untested conditions.  

**Unresolved Alternatives:**  
- The inclusion of **x (Referral award)** lacks clear linkage to the provided facts (e.g., `support_requested` or `cross_city_move`).  
- The omission of **d (Equipment handover)** despite `company_equipment = true` remains unexplained by the evidence.  

**Observations:**  
- The trajectory confirms that `cross_city_move = false` excludes **e**, and `company_equipment = true` includes **f**.  
- A single example (R14) cannot establish universal rules (e.g., **c** may be required for all roles, but this is untested).  

**Actionable Insight:**  
Always include **a** and **b**. Add **f** if `company_equipment = true`. Exclude **e** if `cross_city_move = false`. Treat **c** and **x** with caution, as their inclusion may depend on untested policy rules.
</trajectory_skill>

<trajectory_skill id="R15">


### Provisional Skill for Onboarding Section Selection

**Supported Rules:**
1. **Equipment handover (d)** is required when `company_equipment` is true (evidence: initial request states equipment will be issued).
2. **Relocation support (e)** is required when `support_requested` is true (evidence: employee requested relocation support).
3. **Training schedule (c)** is required when `cohort_training` is true (evidence: employee will attend cohort training).
4. **Remote access (f)** is required when `normally_remote` is true (evidence: employee usually works remotely).
5. **Appointment (a)** is required for onboarding tasks like welcome letters (evidence: initial request explicitly mentions preparing a welcome letter).

**Unresolved Alternatives:**
- **Referral award (x)** and **Anniversary benefit (y)** are not supported by any facts in this case. Their inclusion in the draft was incorrect (trajectory IDs: `x`, `y` in steps 3 and 4, rewarded but unrelated to facts).
- **Onboarding contact (b)** was not tested in this episode and remains unproven.

**Excluded Possibilities:**
- Sections not tied to the five facts (e.g., `x`, `y`) are ruled out unless explicitly required by policy (no evidence here).

**Observations:**
- The task failed due to missing required sections (`c`, `d`, `e`) and inclusion of irrelevant ones (`x`, `y`). The reward for `a` and `f` was valid, but incomplete selection caused failure (outcome: `task_success`: false).
</trajectory_skill>

<trajectory_skill id="R16">


### Provisional Skill

**Rule:**  
- **Include "e" (Relocation support)** when `support_requested` is true.  
- **Exclude "d" (Equipment handover)** when `company_equipment` is false.  
- **Avoid "x" (Referral award)** and **"y" (Anniversary benefit)** unless explicitly tied to the employee’s tenure or referral status (not evident here).  

**Observations:**  
- The trajectory added "x" and "y" (rewarded with +1 each), but these sections were **untested** and **not required** by the facts (no mention of referrals or anniversaries).  
- "e" (Relocation support) was **excluded**, but `support_requested` is true, which **rules out** its omission. The task failed, indicating "e" was missing.  
- "d" (Equipment handover) was added but `company_equipment` is false, making it **untested** (though likely incorrect).  

**Unresolved Alternatives:**  
- "c" (Training schedule) was added but `cohort_training` is true. Its inclusion might be valid, but the reward was 0, suggesting ambiguity.  
- "a" (Appointment) was rewarded, but its necessity is unclear without explicit policy linkage.  

**Evidence:**  
- Trajectory IDs: `R16` (task failed with draft: ["a", "c", "d", "x", "y"]).  
- `support_requested` = true → "e" must be included (excluded in this case).  
- `company_equipment` = false → "d" should be excluded (included here).  

**Conclusion:**  
Future tasks must prioritize "e" when relocation support is requested, avoid "d" without equipment issuance, and defer "x"/"y" to cases with explicit referral/tenure triggers.
</trajectory_skill>

<trajectory_skill id="R17">


### Skill: Section Selection Based on Onboarding Facts

**Supported Rules:**
- **Relocation support (e)** is required if `support_requested` is true (observed in this case).
- **Equipment handover (d)** is required if `company_equipment` is true (observed here).
- **Appointment (a)** and **Onboarding contact (b)** are always required for new hires.
- **Training schedule (c)** is not required if `cohort_training` is false (observed here).
- **Remote access (f)**, **Referral award (x)**, and **Anniversary benefit (y)** are unrelated to the provided facts and should be excluded.

**Unresolved Cases:**
- The policy does not clarify whether **Training schedule (c)** is mandatory when `cohort_training` is false. This case includes `c` but the task failed, suggesting it may be unnecessary.

**Evidence:**
- This episode (ID: R17) included `support_requested = true` and `company_equipment = true`, requiring `e` and `d`.
- The draft omitted `d` and `e` but included `x` and `y`, which are unrelated to the facts.
- Task failure indicates that `d` and `e` were missing, while `x` and `y` were incorrectly added.
</trajectory_skill>

<trajectory_skill id="R18">


### Provisional Skill for Onboarding Section Selection

**Supported Rules**  
- **Section "a" (Appointment)** is required when the employee starts a new role, as evidenced by the successful inclusion in trajectory R18.  
- **Sections "x" (Referral award)** and **"y" (Anniversary benefit)** are required regardless of specific employee conditions, as they were included in the successful submission for R18.  

**Applicability**  
- The inclusion of "a" aligns with the universal need for an appointment in onboarding.  
- "x" and "y" appear to be mandatory under the company's fixed policy, even when unrelated to the employee's relocation or remote status.  

**Unresolved Alternatives**  
- **Section "e" (Relocation support)** was not added in R18 despite the employee requesting relocation support. This may indicate that "e" is conditionally required (e.g., only if `cross_city_move` is true), but this remains untested here.  
- **Section "c" (Training schedule)** was not added, though `cohort_training` is true. This suggests the policy may not require "c" for cohort training, but this is unconfirmed.  
- **Section "f" (Remote access)** was not added, even though `normally_remote` is true. This may imply it is not required for remote employees, but further testing is needed.  

**Evidence**  
- Trajectory R18 successfully used sections **a, x, y** under conditions:  
  - `support_requested = true`  
  - `normally_remote = true`  
  - `cohort_training = true`  
  - `cross_city_move = false`  
  - `company_equipment = false`  

**Conclusion**  
Stick to **a, x, y** for this instance. Avoid untested sections like **c, d, e, f** unless additional evidence mandates them.
</trajectory_skill>

<trajectory_skill id="R19">


### Provisional Skill

**Rule:**  
Include **c (Training schedule)** if `cohort_training` is true.  
Include **d (Equipment handover)** if `company_equipment` is true.  
Include **e (Relocation support)** if `support_requested` is true, regardless of `cross_city_move`.  

**Observations:**  
- Trajectory R19 added sections `a`, `b`, and `f` but failed. The reward was 3, but task success was false, indicating missing required sections.  
- The employee has `cohort_training=true` (requires **c**), `company_equipment=true` (requires **d**), and `support_requested=true` (requires **e**).  

**Unresolved Alternatives:**  
- `cross_city_move=false` might suggest **e** is unnecessary, but the policy explicitly requires **e** when `support_requested=true`.  
- `normally_remote=false` rules out **f (Remote access)**, but this was added in the failed attempt.  

**Excluded Possibilities:**  
- Sections **a**, **b**, and **f** are not required here. The evidence does not support their inclusion.  

**Next Steps:**  
Add **c**, **d**, and **e** to the draft and submit.
</trajectory_skill>

<trajectory_skill id="R20">


### Provisional Skill

**Rule:**  
- **Appointment (a)** is always required for onboarding tasks, as it is foundational to the process.  
- **Equipment handover (d)** is required when `company_equipment` is false, even if no equipment is issued (e.g., to document the absence of equipment).  
- **Referral award (x)** is included when `support_requested` is true, regardless of `cross_city_move` status.  

**Observations:**  
- The trajectory confirms `support_requested = true` and `cross_city_move = false`, yet **x** was added, indicating that **x** is not contingent on relocation movement.  
- **d** was added despite `company_equipment = false`, suggesting the policy mandates **d** for all cases where equipment is not issued.  
- **e** (Relocation support) was not added, even though `support_requested = true`, ruling out a direct link between `support_requested` and **e** in this context.  

**Unresolved Alternatives:**  
- The inclusion of **x** (Referral award) when `support_requested = true` may depend on unobserved factors (e.g., a hidden policy linking referrals to relocation support requests).  
- Alternative explanations for **x** could involve `normally_remote = true`, but this is not explicitly tested in the trajectory.  

**Excluded Possibilities:**  
- **e** (Relocation support) is not required when `cross_city_move = false`, even with `support_requested = true`.  
- **f** (Remote access) and **b** (Onboarding contact) are not required based on the provided facts.  

**Cited Trajectory:**  
- IDs: R20  
- Observations: `support_requested = true`, `cross_city_move = false`, `company_equipment = false`, `normally_remote = true`, `cohort_training = false`.
</trajectory_skill>
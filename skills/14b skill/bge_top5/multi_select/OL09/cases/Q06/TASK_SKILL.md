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
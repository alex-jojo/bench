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
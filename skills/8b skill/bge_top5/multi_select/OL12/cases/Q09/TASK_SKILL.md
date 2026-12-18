<trajectory_skill id="R01">


**Skill:**  
When an employee is staying in the same city (`cross_city_move = false`), has requested relocation support (`support_requested = true`), and works remotely (`normally_remote = true`), the required sections are **a (Appointment)**, **x (Referral award)**, and **y (Anniversary benefit)**.  

**Observations:**  
- **Section a** is included, aligning with the need for an appointment in onboarding.  
- **Section x** is added despite no explicit referral context, suggesting it may be a fixed policy (e.g., all new hires receive a referral award).  
- **Section y** is included, possibly tied to the employee's start date (2027-05-31) or a general anniversary benefit for new hires, though this is untested.  

**Unresolved Alternatives:**  
- **Section e (Relocation support)** was not added, despite `support_requested = true`. This could reflect a policy where relocation support is conditional on `cross_city_move = true`, even if requested.  
- **Section f (Remote access)** was omitted, though `normally_remote = true`, indicating ambiguity in whether remote work necessitates this section.  

**Citation:**  
Trajectory R01: Sections a, x, y were rewarded and submitted successfully, with `task_success = true`. The evidence rules out section e due to `cross_city_move = false`, but leaves alternatives for x and y untested.
</trajectory_skill>

<trajectory_skill id="R07">


**Skill Extracted:**  
Based on the trajectory, the required sections depend on the facts:  
- **Relocation support (e)** is required because `support_requested` is true, despite `cross_city_move` being false.  
- **Equipment handover (d)** is required because `company_equipment` is true.  
- **Training schedule (c)** was added but is untested; the evidence does not confirm if it is required since `cohort_training` is false.  
- **Appointment (a)** and **Referral award (x)** were added but are unresolved; their necessity depends on policies not explicitly tied to the facts.  
- **Remote access (f)** and **Anniversary benefit (y)** are excluded due to lack of supporting facts.  

**Unresolved Alternatives:**  
- The policy may require **Onboarding contact (b)** if implicit in the welcome letter task, but this is untested.  
- **Training schedule (c)** could be optional or conditional on other factors not specified.  

**Evidence Rules Out:**  
- **Remote access (f)** and **Anniversary benefit (y)** are not required due to lack of relevant facts.  
- **Referral award (x)** is unrelated to the employee’s stated conditions.  

**Trajectory IDs:**  
- `R07` shows `e` and `d` were omitted, leading to `task_success: false`.  
- `a`, `c`, and `f` were added but do not align with the fixed policy for the given facts.  

This skill highlights the need to prioritize sections tied directly to explicit facts (e.g., `e` for relocation support) while excluding those without clear policy linkage.
</trajectory_skill>

<trajectory_skill id="R13">


**Skill:**  
When an employee is moving from another city (`cross_city_move = true`), has requested relocation support (`support_requested = true`), works remotely (`normally_remote = true`), and the company provides equipment (`company_equipment = true`), the required sections are **a (Appointment)**, **b (Onboarding contact)**, **c (Training schedule)**, **x (Referral award)**, and **y (Anniversary benefit)**.  

**Observations:**  
- **Sections a, b, c, x, y** were accepted and rewarded, indicating they align with the policy for the given facts.  
- **Section e (Relocation support)** was not added, despite the employee requesting relocation support. This could reflect an untested possibility (e.g., relocation support is optional if equipment is provided) or an unresolved alternative (e.g., the policy excludes it for remote roles).  
- **Section c (Training schedule)** was included despite `cohort_training = false`, suggesting the policy may require it regardless of training attendance.  

**Unresolved Alternatives:**  
- The exclusion of **section e** contradicts the explicit request for relocation support, leaving open whether the policy requires it under all circumstances or has exceptions (e.g., remote roles).  
- The inclusion of **section y (Anniversary benefit)** for a new employee (starting in 2027) may depend on untested rules (e.g., default inclusion or eligibility based on start date).  

**Citations:**  
- Trajectory R13: Steps 1–5 added and rewarded sections a, b, c, x, y; submission succeeded.  
- Policy ambiguity: No explicit rule links `support_requested` to **section e** or `normally_remote` to **section c**.
</trajectory_skill>

<trajectory_skill id="R14">


### Skill: Onboarding Section Selection for Cross-City Relocation with Support Request  
**Supported Rules:**  
- **Section "a" (Appointment)** is always required for onboarding.  
- **Section "c" (Training schedule)** is added when the employee is moving from another city (`cross_city_move = true`) or has requested relocation support (`support_requested = true`).  
- **Section "x" (Referral award)** and **"y" (Anniversary benefit)** are included as default components of onboarding for new hires, regardless of specific conditions.  

**Applicability:**  
- The observed trajectory (R14) confirms that `cross_city_move = true` and `support_requested = true` trigger sections **a**, **c**, **x**, and **y**.  
- **Section "e" (Relocation support)** is untested in this case; the evidence does not rule out its necessity, but the successful submission suggests it may not be required here.  

**Unresolved Alternatives:**  
- The inclusion of **x** and **y** lacks explicit policy linkage to the facts, leaving room for alternative explanations (e.g., default onboarding components).  
- **Section "e"** could be required for relocation support, but its absence in the draft does not invalidate the task success, indicating possible policy exceptions or untested rules.  

**Citation:**  
- Trajectory R14: `cross_city_move = true`, `support_requested = true`, and `cohort_training = false` led to the inclusion of **a**, **c**, **x**, **y**.  
- The reward for each added section and the successful submission validate the applicability of the observed rules.
</trajectory_skill>

<trajectory_skill id="R15">


**Skill: Onboarding Section Selection Based on Relocation and Training Needs**

**Supported Rules:**
1. **Appointment (a)** is required when the employee starts on a specific date, regardless of other factors (confirmed by reward for adding "a").
2. **Equipment Handover (d)** is required even if the company does not issue equipment (company_equipment is false), possibly due to relocation support or training logistics (rewarded, though policy rationale is unclear).
3. **Referral Award (x)** is included when relocation support is requested (support_requested is true), suggesting a policy linking relocation requests to referral incentives (rewarded).

**Established Observations:**
- The employee’s relocation support request (support_requested = true) directly correlates with including "x" (Referral award).
- "d" (Equipment handover) is added despite company_equipment = false, implying a policy requiring handover for training or relocation, even without issued equipment.
- "a" (Appointment) is universally required for onboarding, as it was rewarded without conditional dependencies.

**Unresolved Alternatives:**
- **Relocation Support (e)**: Not included in the final draft, but the employee requested support. This could indicate an untested policy gap (e.g., whether "e" is required independently of "x") or a misclassification in the trajectory. The evidence does not rule out "e" as a possible required section in similar cases.

**Policy Note:** The trajectory validates that "a", "d", and "x" are required under the given conditions, but the absence of "e" highlights an unresolved ambiguity in how relocation support is mapped to sections.
</trajectory_skill>
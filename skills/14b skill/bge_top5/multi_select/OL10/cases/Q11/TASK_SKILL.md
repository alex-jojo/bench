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
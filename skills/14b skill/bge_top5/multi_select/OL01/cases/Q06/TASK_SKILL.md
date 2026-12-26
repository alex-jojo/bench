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
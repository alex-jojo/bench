<trajectory_skill id="R01">


### Provisional Skill

**Rule:** When the initial request involves a new employee starting on a specific date (e.g., "starts on 2027-05-31") and mentions "relocation support" or "company equipment," **sections a (Appointment), x (Referral award), and y (Anniversary benefit)** are required. 

**Evidence:**  
- Trajectory `R01` successfully added sections `a`, `x`, and `y` and achieved `task_success: true`.  
- The initial request explicitly mentioned "relocation support" (support_requested = true) and "company equipment" (company_equipment = true), but sections `e` (Relocation support) and `d` (Equipment handover) were **not** added. This suggests the policy **does not** require these sections despite the facts.  

**Untested Possibilities:**  
- Whether sections `d` (Equipment handover) or `e` (Relocation support) are ever required for similar cases (e.g., if `support_requested` = true but `cross_city_move` = true).  
- Whether sections `x` and `y` are universally required for all new hires or only under specific conditions (e.g., tenure, referral status).  

**Excluded Alternatives:**  
- Sections `c` (Training schedule) and `f` (Remote access) were not added in this case, and the evidence does not rule out their use in other scenarios.  
- The absence of `section e` despite `support_requested = true` indicates that **relocation support** (section `e`) is **not** always required when requested, per the policy.  

**Note:** A single example cannot establish universal rules. The observed pattern may not generalize to cases where `cross_city_move` = true or `cohort_training` = true.
</trajectory_skill>

<trajectory_skill id="R04">


### Provisional Skill for Onboarding Section Selection

**Supported Rules:**
1. **Appointment (a)** and **Onboarding contact (b)** are always required for new hires, regardless of specific conditions (evidenced by their inclusion in the successful draft).
2. **Relocation support (e)** is triggered by `cross_city_move = true`, even if `support_requested = false` (included in the draft despite no explicit request).
3. **Anniversary benefit (y)** is required when `cohort_training = true`, as the employee attended cohort training (though this connection is not explicitly stated in the policy).

**Applicability:**
- Sections `a` and `b` are mandatory in all cases.
- Section `e` applies when the employee moves cities (`cross_city_move = true`), overriding the absence of a relocation support request.
- Section `y` is included if the employee participates in cohort training (`cohort_training = true`), though this is not explicitly codified in the policy.

**Unresolved Cases:**
- The inclusion of **Anniversary benefit (y)** lacks direct factual justification (no mention of anniversaries in the request). This may reflect a hidden policy or an error in the trajectory, but it was accepted as correct in this instance. Alternative explanations (e.g., default inclusion for new hires) remain plausible but untested. 

**Observations:**
- Trajectory `R04` confirms that `a`, `b`, and `e` are valid under the given facts. The inclusion of `y` remains ambiguous but was rewarded, suggesting it may be a policy-driven default.
</trajectory_skill>

<trajectory_skill id="R09">


### Provisional Skill for Onboarding Section Selection

**Supported Rules and Applicability:**

1. **Relocation Support (Section e)** is required when `support_requested` is **true**, regardless of `cross_city_move`.  
   - *Evidence*: The employee explicitly requested relocation support (`support_requested = true`), but section **e** was **not added** in the example. This omission likely caused the task failure.  
   - *Observation*: In the trajectory, `support_requested = true` but `e` was excluded, leading to an incomplete draft.

2. **Remote Access (Section f)** is required when `normally_remote` is **true**.  
   - *Evidence*: The employee usually works remotely (`normally_remote = true`), but section **f** was **not added** in the example.  
   - *Observation*: The absence of `f` in the draft suggests an unresolved alternative, as the policy may mandate `f` for remote workers.

3. **Equipment Handover (Section d)** is **not required** when `company_equipment` is **false**.  
   - *Evidence*: The company does not issue equipment (`company_equipment = false`), yet section **d** was added in the example.  
   - *Observation*: This inclusion was untested and likely incorrect, as the policy may exclude `d` when no equipment is issued.

4. **Training Schedule (Section c)** is required when `cohort_training` is **true**.  
   - *Evidence*: The employee attends cohort training (`cohort_training = true`), and section **c** was correctly added.  
   - *Observation*: This was a rewarded step, confirming its validity.

5. **Referral Award (Section x)** and **Anniversary Benefit (Section y)** are **untested** in this context.  
   - *Observation*: These sections were added but are not directly tied to the provided facts. Their inclusion may be policy-dependent or unrelated to the current task.

**Unresolved Alternatives:**  
- The policy does not explicitly link `normally_remote` to `f` or `support_requested` to `e`, but the example’s failure suggests these associations are critical.  
- Sections like `x` and `y` may depend on unstated conditions (e.g., prior referrals, anniversary dates), which were not evaluated here.

**Cited Trajectory IDs and Observations:**  
- *Step 1*: `add_section("a")` rewarded (1 point) — `Appointment` (section a) may be a mandatory first step.  
- *Step 4*: `add_section("x")` rewarded (1 point) — `Referral award` (section x) was untested but accepted.  
- *Outcome*: `task_success = false` due to missing `e` and `f`, despite including `d` (which may be invalid).  

**Conclusion:**  
Always include **e** if `support_requested = true`, **f** if `normally_remote = true`, and exclude **d** if `company_equipment = false`. Test other sections only if policy explicitly links them to the facts.
</trajectory_skill>

<trajectory_skill id="R12">


### Provisional Skill

**Supported Rules:**
- **Section "a" (Appointment)** is required when onboarding a new employee, as indicated by the initial request for a welcome letter. This is always applicable.
- **Section "b" (Onboarding contact)** is required for all new hires, as it establishes communication channels. This is always applicable.
- **Section "d" (Equipment handover)** is required when `company_equipment` is true (equipment is issued), as observed in the initial request.
- **Section "c" (Training schedule)** is required when `cohort_training` is true (employee attends training), which was explicitly stated in the request but **not added** in the trajectory, leading to task failure.
- **Section "e" (Relocation support)** is **excluded** because `support_requested` is false (employee did not request support), even though `cross_city_move` is true. The evidence rules out its inclusion here.

**Unresolved Alternatives:**
- **Section "f" (Remote access)** and **"x" (Referral award)**, **"y" (Anniversary benefit)** were added in the trajectory but are **not supported** by the given facts. Their inclusion is untested and likely incorrect under the policy.
- **Section "c" (Training schedule)** was omitted in the trajectory, which directly caused task failure. This highlights a critical gap in applying the policy.

**Citations:**
- Trajectory IDs: `R12` (initial request), steps 1–7 (actions and rewards).
- Observations: `cohort_training = true` (requires "c"), `support_requested = false` (excludes "e"), `company_equipment = true` (requires "d").
</trajectory_skill>

<trajectory_skill id="R17">


### Provisional Skill for Onboarding Section Selection

**Supported Rules:**
- **Section "a" (Appointment)** is required when the employee is starting a new role (evidenced by the initial request to "prepare the welcome letter for our new Project Analyst").
- **Sections "x" (Referral award)** and **"y" (Anniversary benefit)** are included in the draft when the employee is moving from another city (`cross_city_move = true`) and has requested relocation support (`support_requested = true`). This combination of facts, though not directly tied to referral or anniversary benefits, was rewarded in this instance.

**Applicability:**
- The inclusion of "a" aligns with the universal need for an appointment section during onboarding.
- The inclusion of "x" and "y" depends on the specific policy linking `cross_city_move` and `support_requested` to non-obvious sections. This is not explicitly explained by the facts but was validated by the task success.

**Unresolved Alternatives:**
- **Section "e" (Relocation support)** might be expected due to `support_requested = true`, but it was not added in this case. This suggests the policy may not require it here or that it is optional.
- **Sections "c" (Training schedule)** and **"d" (Equipment handover)** are not included, despite `cohort_training = true` and `company_equipment = true`. This implies these sections may not be required under the current policy, or their inclusion depends on other untested conditions.

**Evidence:**
- Trajectory `R17` shows that adding "a", "x", and "y" resulted in `task_success = true` (observation: reward 1 for each, final submission with 3 points).
- The policy explicitly states that section names do not guarantee applicability, and decisions must rely on the five facts and reference material. No direct policy rules link `cross_city_move` and `support_requested` to "x" or "y", but the evidence here establishes their inclusion as valid in this context.
</trajectory_skill>
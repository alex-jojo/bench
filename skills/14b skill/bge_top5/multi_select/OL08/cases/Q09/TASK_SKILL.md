<trajectory_skill id="R01">


### Provisional Skill for Onboarding Section Selection

**Supported Rules and Applicability:**
- **Sections `a` (Appointment) and `b` (Onboarding contact)** are required for all new hires, as evidenced by the reward for adding them in the trajectory. These are standard for preparing a welcome letter and establishing contact.
- **Section `d` (Equipment handover)** is required when `company_equipment` is true (as in this case), though the trajectory incorrectly awarded 0 for this step, suggesting a possible policy nuance or error in the example.
- **Section `c` (Training schedule)** was added and rewarded, but the employee is not attending cohort training. This may indicate the schedule includes non-cohort training, but the evidence is inconclusive.
- **Section `e` (Relocation support)** is excluded because `support_requested` is false, even though `cross_city_move` is true. The policy explicitly warns against assuming requirements based on section names alone.
- **Sections `x` (Referral award) and `y` (Anniversary benefit)** are unrelated to the facts and were incorrectly added, leading to task failure.

**Unresolved Alternatives:**
- The exclusion of `d` (Equipment handover) in the example despite `company_equipment` being true may reflect a policy exception or a reward misalignment. Further data is needed to confirm its required status.
- The inclusion of `c` (Training schedule) may depend on non-cohort training requirements, but the policy does not clarify this.

**Citations:**
- Trajectory `R01` shows rewards for `a`, `b`, and `x`, `y` (incorrectly), while `d` was not rewarded despite `company_equipment` being true.
- Policy emphasizes that section names do not imply requirements (e.g., `e` excluded due to `support_requested` being false).
</trajectory_skill>

<trajectory_skill id="R04">


### Provisional Skill for Onboarding Work Order Section Selection

**Established Rules:**
- **Relocation support (e)** is required when `support_requested` is **true**.  
  *Evidence:* In this case, the employee explicitly requested relocation support (`support_requested = true`), and section `e` was added and rewarded.

**Untested Possibilities:**
- **Equipment handover (d)** was added despite `company_equipment = false`. The policy may require this section regardless of equipment issuance, or it may depend on other factors (e.g., `normally_remote` or `cross_city_move`).  
  *Observation:* The reward for adding `d` was granted, but no explicit rule links `d` to `company_equipment = false`. This remains untested without further data.

**Excluded Possibilities:**
- **Training schedule (c)** was not added, though `cohort_training = true`. The policy does not mandate `c` for cohort training.  
  *Evidence:* The draft included `a` (Appointment) instead of `c`, and the task succeeded without `c`. This rules out a direct dependency between `cohort_training` and `c`.

**Alternative Explanations:**
- **Appointment (a)** and **Remote access (f)** may be required by default or tied to other unobserved facts (e.g., `normally_remote` or general onboarding mandates). Their inclusion here does not conflict with the given facts but cannot be confirmed as universally applicable.  

**Trajectory Citations:**  
- `R04` (steps 1–4): `e` was added for `support_requested = true`; `d` was added despite `company_equipment = false`; `c` was omitted despite `cohort_training = true`.  

**Note:** A single example cannot establish universal rules. Future cases must validate dependencies for `a`, `d`, and `f`.
</trajectory_skill>

<trajectory_skill id="R12">


### Provisional Skill for Onboarding Section Selection

**Supported Rules:**  
- **Equipment Handover (d)** is required when `company_equipment` is true. This is confirmed by the trajectory, as the employee was issued equipment, and section `d` was added and rewarded.  
- **Appointment (a)** and **Onboarding Contact (b)** are likely standard for all new hires, as they were added and rewarded without explicit conditional evidence.  

**Unresolved Cases:**  
- **Referral Award (x)** was added in this case (`cross_city_move` is true), but the policy explicitly warns against assuming section applicability based on names. This could be an untested possibility (e.g., `cross_city_move` → `x`) or a standard inclusion unrelated to the facts.  
- **Anniversary Benefit (y)** was added despite no mention of an anniversary in the request. This remains unexplained and untested.  

**Excluded Possibilities:**  
- **Relocation Support (e)** was not added, even though `cross_city_move` is true. The evidence rules out a direct dependency between `cross_city_move` and `e` in this instance (as the employee did not request support, and `e` was not included).  
- **Training Schedule (c)** was not added, despite `cohort_training` being true. This suggests `c` is not required under the current policy, even if training is involved.  

**Trajectory Citations:**  
- Sections `a`, `d`, and `b` were rewarded in steps 1, 3, and 4, respectively.  
- Sections `x` and `y` were rewarded in steps 2 and 5, though their alignment with facts remains unresolved.  

**Conclusion:**  
Stick to confirmed rules (e.g., `company_equipment` → `d`) and avoid assuming section applicability based on names alone. Treat `x` and `y` as unresolved until further evidence is available.
</trajectory_skill>

<trajectory_skill id="R13">


### Provisional Skill for Onboarding Section Selection

**Supported Rules and Evidence:**
- **Include "e" (Relocation support)** when `cross_city_move` and `support_requested` are both true (observed in R13, excluded in steps but required per policy).
- **Include "c" (Training schedule)** when `cohort_training` is true (missing in R13 steps; reward 0 for adding irrelevant sections like "x" and "y").
- **Include "d" (Equipment handover)** when `company_equipment` is true (correctly added in R13).
- **Include "a" (Appointment)** and **"b" (Onboarding contact)** as standard mandatory sections (rewarded in R13 steps).

**Unresolved Alternatives:**
- **"f" (Remote access)** is untested here (employee works on-site, but policy does not explicitly rule it out).
- **"x" (Referral award)** and **"y" (Anniversary benefit)** are not tied to any facts in this case and were incorrectly added in R13.

**Excluded Possibilities:**
- Sections not tied to the five facts (e.g., "x," "y") are ruled out unless additional context applies.

**Trajectory Citations:**
- R13 steps added irrelevant sections ("x," "y") and omitted required ones ("c," "e"), leading to task failure.  
- Reward patterns confirm "a," "b," and "d" are valid but "c" and "e" were missing.
</trajectory_skill>

<trajectory_skill id="R16">


### Provisional Skill for Onboarding Section Selection

**Supported Rules:**
- **Section "a" (Appointment)** is always required, as it was added first and rewarded in this case. This suggests it is a mandatory part of the onboarding process regardless of other conditions.
- **Section "e" (Relocation support)** is required when `support_requested` is true (as in this case). This aligns with the explicit request for relocation support in the initial task description.
- **Section "d" (Equipment handover)** was added even though `company_equipment` is false (no equipment issued). This suggests that "Equipment handover" may be a universal requirement for onboarding, or it may depend on other untested conditions (e.g., `normally_remote` or `cohort_training`).

**Unresolved Alternatives:**
- The inclusion of **section "d"** when `company_equipment` is false is unexplained by the given facts. While the task was successful, this does not confirm whether "Equipment handover" is always required or depends on another factor (e.g., remote work status). This remains an unresolved possibility.
- **Section "c" (Training schedule)** was not added, despite `cohort_training` being true. This does not rule out its potential relevance but indicates it is not required under the current conditions.

**Evidence Cited:**
- Trajectory R16: `support_requested` = true → section "e" added and rewarded.
- Trajectory R16: `company_equipment` = false → section "d" added (unexplained but accepted).
- Trajectory R16: Section "a" added first and rewarded, indicating mandatory inclusion. 

**Conclusion:**  
Always include "a" (Appointment) and "e" (Relocation support) when `support_requested` is true. Include "d" (Equipment handover) unless evidence explicitly rules it out. Avoid assumptions about "c" (Training schedule) unless `cohort_training` is explicitly tied to it in policy.
</trajectory_skill>
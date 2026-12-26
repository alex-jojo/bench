<trajectory_skill id="R01">


### Provisional Skill for Onboarding Section Selection

**Supported Rules:**
- **Section `e` (Relocation support)** is included when `support_requested` is true. This is supported by the initial request explicitly stating the employee requested relocation support, and the reward for adding `e` was 1 (indicating correctness).  
- **Section `d` (Equipment handover)** is excluded when `company_equipment` is false. The employee’s work order specifies no equipment issuance, yet `d` was added and rewarded (1), suggesting a policy conflict or error in the trajectory.  
- **Section `a` (Appointment)** and **`c` (Training schedule)** are included regardless of specific facts, as they were rewarded (1) in the trajectory, even though `cohort_training` is false. This implies these may be mandatory sections under the policy.  

**Untested Possibilities:**  
- **Sections `x` (Referral award)** and **`y` (Anniversary benefit)** are unrelated to the provided facts (e.g., no mention of referrals or anniversaries). Their inclusion in the draft (with `x` rewarded 1, `y` 0) suggests ambiguity in policy applicability.  

**Excluded Alternatives:**  
- **Section `b` (Onboarding contact)** and **`f` (Remote access)** were never added. The trajectory provides no evidence to require them, and their omission aligns with the policy’s fixed rules (e.g., `normally_remote` is true but does not necessitate `f` unless explicitly tied to the policy).  

**Unresolved Cases:**  
- The inclusion of **`d`** (Equipment handover) despite `company_equipment` being false remains unexplained by the evidence. This may indicate a policy exception or a misapplication in the trajectory.  
- The **zero reward for `e`** contradicts the explicit fact of `support_requested` being true, suggesting a possible error in the feedback mechanism or an unstated policy condition.  

**Citations:**  
- Trajectory `R01` shows `e` added with reward 1 (correct) and `d` added with reward 1 (potentially incorrect).  
- Outcome `task_success: false` indicates the draft included sections not aligned with the policy (e.g., `d`, `x`, `y`).  

**Applicability:**  
This skill applies to scenarios where `support_requested` is true (include `e`), `company_equipment` is false (exclude `d`), and mandatory sections like `a` and `c` are always required. Alternative explanations (e.g., `d` being required for non-equipment reasons) remain unresolved.
</trajectory_skill>

<trajectory_skill id="R02">


### Provisional Skill for Onboarding Section Selection

**Supported Rules:**  
1. **Equipment Handover (d)** is required when `company_equipment` is true (observed in this case; included in the draft but not confirmed as sufficient for success).  
2. **Relocation Support (e)** is required when `support_requested` is true (observed here; excluded from the draft, contributing to task failure).  
3. **Training Schedule (c)** is likely required when `cohort_training` is true (not added in this draft, possibly a missing requirement).  
4. **Remote Access (f)** may be required when `normally_remote` is true (not added here, unresolved).  

**Unresolved Alternatives:**  
- The inclusion of **Appointment (a)** and **Onboarding Contact (b)** in the draft was rewarded but not explicitly tied to any fact in the policy. Their necessity remains unconfirmed.  
- **Anniversary Benefit (y)** and **Referral Award (x)** were added but not linked to any fact in the request, suggesting they may be irrelevant or context-dependent.  

**Excluded Possibilities:**  
- The draft did not include **Relocation Support (e)** despite `support_requested` being true, which the evidence rules out as a valid omission.  
- **Training Schedule (c)** was not added, but `cohort_training` being true suggests it may be required (evidence does not confirm this definitively).  

**Trajectory Citations:**  
- Task failure (`task_success: false`) despite including `d` (Equipment Handover) indicates missing required sections like `e` (Relocation Support) and possibly `c` (Training Schedule).  
- Unrewarded additions of `y` and `x` suggest they are not required by the policy in this context.  

**Conclusion:**  
Always include sections directly tied to confirmed facts (`d` for equipment, `e` for relocation support). Avoid adding sections (`x`, `y`) unless explicitly required by policy. Further evidence is needed to confirm the role of `c` (Training Schedule) and `f` (Remote Access).
</trajectory_skill>

<trajectory_skill id="R05">


### Provisional Skill for Onboarding Section Selection

**Supported Rules:**  
1. **Relocation Support (Section e)** is required if `support_requested` is true, regardless of `cross_city_move`.  
   - *Evidence:* The employee requested relocation support (`support_requested = true`), so section **e** must be included. The example omitted this, contributing to task failure.  

2. **Equipment Handover (Section d)** is required if `company_equipment` is true.  
   - *Evidence:* The employee will receive company equipment (`company_equipment = true`), so section **d** is valid.  

3. **Remote Access (Section f)** is required if `normally_remote` is true.  
   - *Evidence:* The employee usually works remotely (`normally_remote = true`), so section **f** is valid.  

4. **Training Schedule (Section c)** is excluded if `cohort_training` is false.  
   - *Evidence:* The employee will not attend cohort training (`cohort_training = false`), so section **c** is unnecessary. The example incorrectly included it.  

5. **Referral Award (Section x)** and **Anniversary Benefit (Section y)** are unrelated to the provided facts and should be excluded unless other conditions apply.  
   - *Evidence:* No facts justify sections **x** or **y** in this case.  

**Unresolved Alternatives:**  
- The policy does not explicitly clarify whether **Appointment (a)** is required for all onboarding tasks. While included in the example, its necessity depends on unstated rules.  
- The role of **Onboarding Contact (b)** is not addressed in the facts or policy, so its applicability remains unresolved.  

**Excluded Possibilities:**  
- Sections **c**, **x**, and **y** are ruled out by the evidence (no training, no referral/anniversary context).  

**Trajectory Citations:**  
- The failure in the provided episode (`R05`) confirms that omitting **e** and including **x/y** leads to task failure.  
- Correct inclusion of **e** and exclusion of **c/x/y** would align with the facts and policy.  

**Applicability:**  
This skill applies to tasks where `support_requested`, `company_equipment`, and `normally_remote` are explicitly defined. Alternative explanations (e.g., hidden policy rules) remain possible but are not supported by the evidence.
</trajectory_skill>

<trajectory_skill id="R15">


### Provisional Skill for Onboarding Section Selection

**Supported Rules and Observations:**
- **Section "a" (Appointment)** is required (rewarded once). The initial request to prepare a welcome letter implies an appointment is needed.
- **Section "b" (Onboarding contact)** is required (rewarded once). Onboarding typically requires contact details.
- **Section "e" (Relocation support)** is required (rewarded once) despite `support_requested` being false. The fact that `cross_city_move` is true may trigger this section regardless of support requests.
- **Section "d" (Equipment handover)** is **not required** (rewarded once but likely incorrect). Since `company_equipment` is false, this section is excluded.
- **Sections "x" (Referral award)** and **"y" (Anniversary benefit)** are **not required** (rewarded but incorrect). These are unrelated to the employee’s status as a new hire with no referral or anniversary context.

**Unresolved Alternatives:**
- **Section "c" (Training schedule)** was added but not rewarded. The employee attends cohort training (`cohort_training` is true), but the policy may not require a training schedule in this case. This remains ambiguous.
- **Section "f" (Remote access)** was not tested. Since `normally_remote` is false, it may never apply, but this is unconfirmed.

**Excluded Possibilities:**
- Sections "d", "x", and "y" are ruled out by the facts (`company_equipment` false, no referral/anniversary context).
- Section "c" may be excluded based on the 0 reward, though the policy’s logic is unclear.

**Trajectory Evidence:**
- **Reward 1 for "a" and "b"** confirms their necessity.
- **Reward 0 for "c"** suggests it is not required despite cohort training.
- **Reward 1 for "e"** implies relocation support is triggered by `cross_city_move`, regardless of `support_requested`.

**Conclusion:**  
Always include "a" and "b". Include "e" if `cross_city_move` is true. Exclude "d", "x", and "y". Test "c" only if training schedules are explicitly mandated by policy, which is unresolved here.
</trajectory_skill>

<trajectory_skill id="R17">


### Provisional Skill for Onboarding Work Order Section Selection

**Supported Rules:**  
1. **Add "Appointment" (a)** when the employee starts on a specific date (as in this case, 2027-09-20). This is inferred from the presence of a start date in the request.  
2. **Add "Equipment handover" (d)** if `company_equipment` is true (equipment is issued).  
3. **Add "Training schedule" (c)** if `cohort_training` is true (employee attends training).  
4. **Add "Remote access" (f)** if `normally_remote` is true (employee works remotely).  

**Exclusions from Evidence:**  
- **Do not add "Relocation support" (e)** when both `cross_city_move` is false and `support_requested` is false (employee stays in the same city and did not request support). The trajectory shows adding `e` here led to an incomplete draft, suggesting it was unneeded.  

**Unresolved Alternatives:**  
- The policy does not explicitly require "Onboarding contact" (b) or "Referral award" (x) in this context. Their absence in the draft does not violate the policy, but their necessity in other cases remains unclear.  

**Cited Observations:**  
- Trajectory `R17` failed despite adding `a`, `d`, and `e`. The missing sections `c` (Training schedule) and `f` (Remote access) align with the facts (`cohort_training` = true, `normally_remote` = true).  
- The inclusion of `e` (Relocation support) was incorrect given `cross_city_move` = false and `support_requested` = false.  

**Applicability:**  
This skill applies to cases with a defined start date, equipment issuance, cohort training, and remote work. Alternative explanations (e.g., policy requiring `e` despite no request) are not ruled out but contradicted by the observed failure.
</trajectory_skill>
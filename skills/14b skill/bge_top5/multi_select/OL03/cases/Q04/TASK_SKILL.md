<trajectory_skill id="R07">


### Provisional Skill for Onboarding Section Selection

**Supported Rules:**  
1. **Relocation Support (Section e):** Required when `cross_city_move` is true **and** `support_requested` is true. Observations (R07) confirm both conditions, so section **e** must be included.  
2. **Equipment Handover (Section d):** Mandatory if `company_equipment` is true. The request explicitly states this, so section **d** is required.  
3. **Training Schedule (Section c):** Needed when `cohort_training` is true. The trajectory confirms this fact, so section **c** applies.  

**Excluded Possibilities:**  
- **Referral Award (Section x):** No evidence links this to the request. The facts do not mention referrals, so section **x** is irrelevant here.  

**Unresolved Alternatives:**  
- **Remote Access (Section f):** Policy does not explicitly tie this to `normally_remote` (false in this case). Alternative explanations exist (e.g., remote access might still be required for on-site roles), so this section remains untested.  
- **Anniversary Benefit (Section y):** Not applicable to onboarding, but policy does not explicitly rule it out.  

**Evidence Cited:**  
- Trajectory R07: `cross_city_move=true`, `support_requested=true`, `company_equipment=true`, `cohort_training=true`, `normally_remote=false`.  
- Outcome: Task failed due to missing sections **c**, **d**, and **e**; incorrect inclusion of **x**.  

**Applicability:**  
Always include **b** (Onboarding contact) for new hires. Test **c**, **d**, and **e** when their conditions are met. Avoid **x** and **y** unless explicitly required by policy.
</trajectory_skill>

<trajectory_skill id="R08">


### Provisional Skill for Onboarding Section Selection

**Supported Rules and Observations:**
- **Required Sections:**  
  - **a (Appointment):** Always required for new hires (rewarded in step 1).  
  - **b (Onboarding contact):** Always required (rewarded in step 2).  
  - **d (Equipment handover):** Required when `company_equipment` is true (employee receives equipment; added in step 3 but rewarded 0, suggesting ambiguity in policy).  
  - **c (Training schedule):** Likely required when `cohort_training` is true (employee attends training; not added, leading to task failure).  

- **Excluded Sections:**  
  - **e (Relocation support):** Not required when `support_requested` is false (employee did not request support; added in step 4 and rewarded 1, indicating policy conflict).  
  - **f (Remote access):** Not required when `normally_remote` is false (employee works on-site; added in step 5 with 0 reward).  
  - **x (Referral award):** Unrelated to the request (no referral context; added in step 6 with reward 1, suggesting incorrect inclusion).  
  - **y (Anniversary benefit):** Unrelated to a new hire (added in step 7 with reward 1, incorrect).  

**Unresolved Alternatives:**  
- **Section d (Equipment handover):** Policy ambiguity exists. While `company_equipment` is true, the reward for adding `d` was 0, implying it might not be required under the policy.  
- **Section c (Training schedule):** Not added in the trajectory, but `cohort_training` is true. The policy may require this section, but it was omitted, leading to task failure.  

**Citations:**  
- Trajectory R08: `company_equipment` = true, `cohort_training` = true, `support_requested` = false.  
- Observations: Adding `e`, `x`, and `y` were rewarded but unrelated to the facts. Missing `c` caused task failure.  

**Conclusion:**  
Include **a, b, c, d** based on factual conditions. Exclude **e, f, x, y** unless policy explicitly mandates them despite contradictory facts. Verify `c` and `d` applicability against policy to resolve ambiguities.
</trajectory_skill>

<trajectory_skill id="R09">


### Provisional Skill for Onboarding Section Selection

**Supported Rules and Evidence:**
- **Section "a" (Appointment)** is required when preparing a welcome letter for a new employee, as observed in this case (rewarded in step 1).
- **Section "e" (Relocation support)** is included despite `support_requested = false`, but `cross_city_move = true` (employee is moving from another city). This suggests relocation support may be triggered by cross-city movement regardless of the request (rewarded in step 2).
- **Section "f" (Remote access)** is added even though `normally_remote = false` (employee works on-site). This may indicate a policy requiring remote access for all new hires, or an untested dependency (rewarded in step 3).
- **Sections "x" (Referral award)** and **"y" (Anniversary benefit)** are included in this case, but no facts directly link them to the request. Their inclusion may reflect a fixed policy requiring these sections for all onboarding work orders (rewarded in steps 4 and 5).

**Unresolved Cases:**
- The inclusion of **"x"** and **"y"** cannot be tied to the provided facts. Alternative explanations (e.g., universal inclusion, unrelated policy triggers) remain untested.
- **Section "d" (Equipment handover)** is not added, though `company_equipment = true`. This may be an omission or a policy that does not require it for equipment issuance.

**Conclusion:**
This instance establishes that `cross_city_move = true` and `company_equipment = true` are associated with sections "a", "e", and possibly "f", but does not confirm universal rules. Sections "x" and "y" may be policy-fixed or contextually linked in other cases. Further evidence is needed to distinguish between these possibilities.
</trajectory_skill>

<trajectory_skill id="R12">


### Provisional Skill for Onboarding Section Selection

**Supported Rules and Evidence:**
1. **Relocation Support (e) is required** when `support_requested` is true (observed in this case). The trajectory shows this fact was present, but section **e** was not added, contributing to task failure.
2. **Remote Access (f)** should be included if `normally_remote` is true (observed here). This was untested in the example, leaving it as an unresolved alternative.
3. **Referral Award (x)** and **Anniversary Benefit (y)** are unrelated to the facts provided (no mention of referrals or anniversaries), so their inclusion was incorrect and ruled out by the evidence.
4. **Training Schedule (c)** was added but is irrelevant here since `cohort_training` is false. This was an untested possibility that did not align with the policy.

**Unresolved Alternatives:**
- Whether **Remote Access (f)** is required solely based on `normally_remote` remains untested. The policy does not explicitly link these, so alternative explanations exist (e.g., remote access might depend on other factors).

**Exclusions:**
- Sections **b**, **d**, and **g** (if any) are ruled out due to absence of relevant facts (e.g., no equipment issuance, no onboarding contact mention, no cross-city move).

**Trajectory Citations:**
- This instance (ID: R12) demonstrates that adding sections without direct factual alignment (e.g., x, y) fails the task, while missing critical sections (e) leads to incomplete drafts.
</trajectory_skill>

<trajectory_skill id="R15">


### Skill: Onboarding Section Selection Based on Relocation and Support Requests

**Supported Rules:**
- **Section "a" (Appointment)** is required when the employee is moving from another city (`cross_city_move = true`) and has requested relocation support (`support_requested = true`).  
- **Sections "x" (Referral award)** and **"y" (Anniversary benefit)** are also required under these conditions, regardless of other factors like remote work status or equipment issuance.  

**Applicability:**  
This rule applies when both `cross_city_move = true` and `support_requested = true`. The trajectory (ID: R15) confirms that adding sections **a**, **x**, and **y** led to task success.  

**Unresolved Alternatives:**  
- The evidence does not rule out other sections (e.g., **e** for relocation support or **f** for remote access) being required in similar cases.  
- The policy does not explicitly link `normally_remote = true` or `company_equipment = false` to any specific sections in this instance.  

**Citations:**  
- Trajectory R15: Added **a**, **x**, **y** and succeeded.  
- Policy note: Section names do not directly map to fact attributes (e.g., "Relocation support" is not section **e**).  

**Limitations:**  
A single example cannot establish universal rules. Alternative explanations (e.g., **e** being required in other cases) remain possible.
</trajectory_skill>
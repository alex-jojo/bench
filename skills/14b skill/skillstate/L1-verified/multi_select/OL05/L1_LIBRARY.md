# L1 Skill Library

## OL05-001

The L1 skill involves analyzing the onboarding work order's facts to determine required catalog sections. Based on the provided cases, sections like 'b' (Onboarding contact) are added early, followed by others such as 'a' (Appointment), 'd' (Equipment handover), and 'e' (Relocation support) depending on factors like company_equipment, cross_city_move, and support_requested. However, task success requires precise matching of all required sections (e.g., 'c', 'f', 'x', 'y') to the employee's conditions, as seen in the failed submissions where incomplete or incorrect selections were made. The skill emphasizes checking each catalog entry against the five facts and ensuring all required IDs are included exactly once in the draft before submission.

## OL05-002

The L1 skill involves analyzing task events and effects to determine required sections based on employee attributes and policy. By comparing pre-action states across cases, identify patterns in section additions (e.g., 'a' was rewarded, 'c' added but unrewarded). Use condition_statistics to track frequencies of initial states (e.g., 2/2 cases started with empty drafts) and correlate actions with outcomes (e.g., adding 'c' in R05/R20 yielded 0 reward). Note variability in required sections (e.g., 'b' present in R20 but not R05) and submission failures despite multiple additions. Emphasize checking each catalog entry against facts (e.g., 'e' for relocation support, 'd' for equipment) and avoiding assumptions based on section names. Highlight the need to track state changes (e.g., 'calls_left' decrementing) and use case_outcomes to validate choices against policy, even when task_success is false.

## OL05-003

The L1 skill requires strictly applying policy-defined conditions to select onboarding sections. Section d (Equipment handover) is required only when company_equipment is true. Section c (Training schedule) is required when cohort_training is true. Section e (Relocation support) depends on both cross_city_move and support_requested being true. Adding sections not explicitly triggered by the facts (e.g., d when company_equipment is false) contradicts policy, as seen in multiple counterexamples where such actions were rewarded despite violating the rule. The task demands fact-driven selection without assuming implicit links between section names and conditions.

## OL05-004

The L1 skill involves selecting onboarding sections based on factual conditions. Sections 'a' (Appointment) and 'b' (Onboarding contact) are always required. 'c' (Training schedule) is added if cohort_training is true, 'd' (Equipment handover) if company_equipment is true, and 'e' (Relocation support) only if support_requested is true. Other sections like 'f' (Remote access) depend on normally_remote. The analysis must strictly follow policy, avoiding assumptions based on section names. Adding 'e' when support_requested is false does not contribute to task success, as confirmed by counterexamples where such additions failed despite rewards in some cases, indicating policy adherence is critical.

## OL05-005

The L1 skill involves analyzing task requirements by cross-referencing policy conditions with factual data from the request. Required sections like `a` (Appointment), `b` (Onboarding contact), `c` (Training schedule), and `d` (Equipment handover) are consistently included. Section `e` (Relocation support) is added only when `support_requested` is true. Sections `x` and `y` are unneeded and lead to task failure. Section `f` (Remote access) is uncertain due to conflicting rewards in cases where `normally_remote` was false or true, indicating no clear policy linkage. The skill emphasizes verifying each catalog entry against the five facts to ensure compliance with policy rules, avoiding assumptions or untested claims.

## OL05-006

The L1 skill involves analyzing the task's factual conditions against the policy to determine required sections, avoiding assumptions based on section names. In this case, adding 'x' (Referral award) yielded no reward, indicating it wasn't required despite the employee's relocation support request. The correct approach is to use condition_statistics to cross-reference pre-action states (e.g., draft contents, calls_left) with the policy, ensuring sections are added only when their inclusion is mandated by the facts (e.g., 'e' for relocation support when requested). The task emphasizes verifying each catalog entry independently, avoiding unneeded sections like 'x' or 'y' (Anniversary benefit), and ensuring the draft aligns with the policy's fixed rules rather than intuitive guesses. The skill also requires recognizing that submission failures (task_success: false) often result from including sections not required by the underlying conditions, even if they appear relevant.

## OL05-007

The L1 skill involves analyzing task-specific conditions to identify required sections based on employee attributes. In the provided cases, adding section 'y' (Anniversary benefit) did not contribute to task success, indicating it is not required by the policy. The correct sections depend on attributes like `cross_city_move` (true in both cases) and `support_requested` (false in both), but neither case included 'e' (Relocation support) despite relocation being relevant. The presence of 'd' (Equipment handover) in R09 conflicts with `company_equipment` being false, while R20's inclusion of 'b' (Onboarding contact) may be unnecessary given `normally_remote` is true. Task success requires selecting sections strictly aligned with the five facts and policy rules, avoiding assumptions based on section names alone.

## OL05-008

The L1 skill involves selecting the correct section IDs for onboarding work orders based on the employee's attributes. The 'Appointment' section (a) is consistently added first in all cases. Other sections like 'Training schedule' (c) are included when cohort_training is true, 'Relocation support' (e) when support_requested is true, and 'Remote access' (f) when normally_remote is true. 'Equipment handover' (d) is added when company_equipment is true, though exceptions exist. 'Onboarding contact' (b) and other sections (x, y) may depend on additional factors not clearly defined in the provided data, requiring careful analysis of the specific conditions in each case.

## OL05-009

The L1 skill involves selecting section IDs based on factual triggers: 'b' (Onboarding contact) and 'e' (Relocation support) are required when support_requested is true, 'd' (Equipment handover) when company_equipment is true, and 'f' (Remote access) when normally_remote is true. Sections 'a' (Appointment) and 'c' (Training schedule) are standard and always included. 'x' (Referral award) and 'y' (Anniversary benefit) are added regardless of conditions. Counterexamples confirm 'b' earns 0 when support_requested is false, validating its conditional requirement. Other sections align with their factual triggers, with no evidence of exceptions.

## OL05-010

The L1 skill involves consistently adding section 'c' (Training schedule) as it was rewarded in all cases, regardless of cohort_training status. Other sections like 'd' (Equipment handover) and 'e' (Relocation support) vary based on company_equipment and support_requested facts, but their inclusion isn't strictly tied to these attributes. The task requires selecting sections based on the five facts and policy, with 'c' being a critical, always-rewarded choice, while others depend on case-specific conditions observed in the data.

## OL05-011

The L1 skill involves analyzing the five employee attributes to determine required onboarding sections. Key patterns include: **Equipment handover (d)** is added when **company_equipment** is true (e.g., R02, R04), **Relocation support (e)** when **support_requested** is true (R01, R05), **Referral award (x)** when **cross_city_move** is true (R10, R14), and **Remote access (f)** when **normally_remote** is true (R04, R10). However, exceptions exist (e.g., R10 includes d despite **company_equipment** being false), indicating nuanced policy rules. The agent must avoid unneeded sections, ensure no duplicates, and submit only when all required IDs are present once. Immediate rewards depend on alignment with observed patterns, though contradictions (e.g., R10, R14) suggest exceptions to direct mappings.

## OL05-012

The L1 skill involves identifying that adding section 'e' (Relocation support) is required when the employee has requested relocation support (support_requested is true). This action is rewarded (1 point) in all cases where support_requested is true, regardless of other sections. However, task success depends on including all required sections exactly once. The pattern shows that 'e' is added when support_requested is true, but the final submission's success hinges on the complete and correct inclusion of all necessary sections, as seen in cases like R01 (success) and R02 (failure due to missing sections). The reward for adding 'e' is independent of other sections, but the overall task requires careful selection of all required IDs without duplicates or omissions.

## OL05-013

The L1 skill involves recognizing that adding section 'f' (Remote access) is consistently associated with successful task submissions, often alongside section 'a' (Appointment). Sections like 'e' (Relocation support) are added when support_requested is true, while 'c' (Training schedule) and 'd' (Equipment handover) are included based on cohort_training and company_equipment status, though exceptions exist. The key pattern is that 'f' is frequently added regardless of normally_remote status, and 'a' is universally present in successful drafts, indicating their critical role in task completion.

## OL05-014

The L1 skill involves selecting the correct section IDs for onboarding work orders based on the employee's attributes and the company's policy. Analysis shows that section 'x' (Referral award) is rewarded when support_requested is true or cohort_training is true, though one counterexample contradicts this. Submissions fail when sections like 'y' (Anniversary benefit) are added unnecessarily. The key condition for 'x' appears to be support_requested or cohort_training being true, but the policy's exact requirements remain partially unclear, particularly for other sections. The reward for 'x' depends on these factors, but exceptions exist, and submissions must avoid unneeded sections to ensure success.

## OL05-015

The L1 skill involves recognizing that adding section 'y' (Anniversary benefit) is rewarded whenever the employee has requested relocation support (support_requested is true), as evidenced by 14 out of 14 cases where 'y' was added and rewarded with 1 point. However, task success depends on additional sections being included in the draft, as seen in cases like R01 (success with 'a', 'c', 'd', 'e', 'f', 'x', 'y') versus R02 (failure with 'a', 'c', 'd', 'e', 'f', 'y'). The presence of 'y' alone does not guarantee success, but it is a consistent action when support is requested, regardless of other factors like company_equipment or cross_city_move. The required sections vary based on the interplay of multiple facts, necessitating careful selection beyond just 'y'.

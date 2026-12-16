# L1 Skill Library

## OL10-001

The L1 skill involves adding the 'Onboarding contact' section (ID 'b') when the employee is moving from another city (cross_city_move: true), regardless of relocation support requests. However, this action alone does not ensure task success, as evidenced by zero reward in both cases. The required sections likely depend on additional facts: 'Relocation support' (ID 'e') is needed when support_requested is true, and 'Remote access' (ID 'f') may apply if normally_remote is true. The draft in both cases included 'a' (Appointment) and other sections, but missing or incorrect sections like 'e' or 'f' may have caused task failure. The policy indicates that sections apply based on specific conditions, requiring careful alignment with the five facts to achieve task_success.

## OL10-002

The required sections for the onboarding work order are determined by these conditions: 'Appointment' (a) is always required. 'Training schedule' (c) is required only if cohort_training is true. 'Relocation support' (e) is required if both support_requested and cross_city_move are true. 'Remote access' (f) is required if normally_remote is true. 'Equipment handover' (d) is required if company_equipment is true. 'Onboarding contact' (b) is required only if cross_city_move is false and support_requested is false. The initial conditions for 'c' and 'e' were contradicted by cross_feedback examples, necessitating adjustments to exclude cases where cohort_training is false or support_requested is true without cross_city_move being true.

## OL10-003

The required sections for onboarding work orders are determined by the following conditions: 'a' (Appointment) is always required. 'b' (Onboarding contact) is required if the employee is moving from another city (cross_city_move: true) and has requested relocation support (support_requested: true). 'c' (Training schedule) is required if the employee attends cohort training (cohort_training: true). 'e' (Relocation support) is required if the employee has requested relocation support (support_requested: true). 'f' (Remote access) is required if the employee usually works remotely (normally_remote: true). 'd' (Equipment handover) is required if the employee has requested relocation support (support_requested: true) and the company will not issue equipment (company_equipment: false). Sections 'x' (Referral award) and 'y' (Anniversary benefit) are not required.

## OL10-004

The L1 skill involves selecting required section IDs based on the employee's onboarding attributes. 'a' (Appointment) is always required. 'c' (Training schedule) is needed if cohort_training = true. 'd' (Equipment handover) applies when company_equipment = true. 'f' (Remote access) is required if normally_remote = true. 'e' (Relocation support) is required only when support_requested = true, not based on cross_city_move. The cross_feedback examples contradict the initial rule, but the correct rule is that 'e' is required solely when support_requested is true, as the counterexamples may involve other factors not covered by the policy.

## OL10-005

The L1 skill requires selecting sections based on specific facts: 'e' (Relocation support) is mandatory when support_requested is true, 'f' (Remote access) is required if normally_remote is true, 'c' (Training schedule) when cohort_training is true, and 'd' (Equipment handover) if company_equipment is true. In the observed cases, 'f' was incorrectly added in R18 (where normally_remote was false), and 'e' was omitted in R18 despite support_requested being true. The skill emphasizes that sections depend solely on their defined conditions, not on other factors, ensuring alignment with policy.

## OL10-006

Add section 'a' (Appointment) for all onboarding work orders. Add 'c' (Training schedule) when cohort_training is true. Add 'e' (Relocation support) when support_requested is true. Add 'f' (Remote access) when normally_remote is true. Add 'b' (Onboarding contact) when cross_city_move is true. Avoid adding 'x' (Referral award) as it is not required based on the provided facts.

## OL10-007

The 'y' section (Anniversary benefit) is added when the company is issuing equipment (company_equipment is true), regardless of whether the employee is moving cities (cross_city_move) or other factors. This conclusion is based on the observation that 'y' was added in multiple cases where company_equipment was true, including instances where cross_city_move was true or false. The initial claim that cross_city_move must be false was contradicted by counterexamples where 'y' was added despite cross_city_move being true. However, the consistent pattern across rewarded actions is the presence of company_equipment being true.

## OL10-008

The L1 skill involves selecting the 'Appointment' section (a) as a mandatory component for all onboarding work orders. Additional sections are determined by specific conditions: if the employee is moving from another city (cross_city_move = true), the 'Relocation support' (e) section is added if relocation support was requested (support_requested = true). The 'Equipment handover' (d) section is included when company equipment is issued (company_equipment = true). The 'Remote access' (f) section is required if the employee works remotely (normally_remote = true). The 'Training schedule' (c) is added if cohort training is attended (cohort_training = true). Sections 'Referral award' (x) and 'Anniversary benefit' (y) are included in varying cases, possibly as standard additions or based on other unobserved criteria. The skill requires evaluating these conditions to determine the exact set of required sections.

## OL10-009

The required section for all onboarding work orders is 'b' (Onboarding contact), as it was consistently added and rewarded across all cases. Other sections depend on specific conditions: 'e' (Relocation support) is required when support_requested is true, 'd' (Equipment handover) when company_equipment is true, 'c' (Training schedule) when cohort_training is true, and 'f' (Remote access) when normally_remote is true. However, 'b' is always mandatory, as evidenced by its universal inclusion in all successful submissions.

## OL10-010

The required sections for the onboarding work order are 'a' (Appointment) and 'c' (Training schedule) when cross_city_move is false and cohort_training is false. 'b' (Onboarding contact) is required when cross_city_move is true. 'a' is always required, while 'c' and 'b' depend on cross_city_move and cohort_training status. Other sections like 'd', 'e', 'f', or 'y' are not consistently required and should not be added unless explicitly needed. The reward for adding 'c' is 1 only when cross_city_move is false and cohort_training is false, otherwise 0. Adding 'b' is rewarded when cross_city_move is true, but no explicit rule exists for other sections.

## OL10-011

The required section for onboarding is 'd' (Equipment handover) when cross_city_move is true or support_requested is true. In observed cases, adding 'd' was rewarded when either condition applied, but task_success varied, suggesting additional context (e.g., 'x' for Referral award) may influence outcomes. The counterexample where cross_city_move was true but 'd' was not rewarded indicates uncertainty, but the policy emphasizes factual combinations over direct attribute matches. Thus, 'd' is consistently correct when cross_city_move or support_requested are true, though other dependencies may exist in specific scenarios.

## OL10-012

In the onboarding task, adding 'Relocation support' (ID 'e') is required when cohort_training is true, despite no explicit relocation support request (support_requested: false). This is supported by R09, where cohort_training: true led to success, while R06 (cohort_training: false) failed. However, a counterexample (R10) shows that cohort_training: true does not guarantee success, as adding 'e' resulted in a reward of 0. This suggests that other factors, such as cross_city_move or support_requested, might influence the requirement, but their exact role remains uncertain due to limited data. The decisive factor appears to be cohort_training, but the presence of conflicting evidence introduces uncertainty.

## OL10-013

The 'Remote access' (f) section is required when support_requested is true, as evidenced by three cases (R03, R19, R20) rewarding this addition. 'Appointment' (a) and 'Onboarding contact' (b) are always required. 'Training schedule' (c) is required when cohort_training is true. Counterexamples where f was added without reward may involve other unobserved conditions, but the policy mandates f when support_requested is true. Other sections like 'Relocation support' (e) are not consistently required by the facts.

## OL10-014

The required sections for the onboarding work order are determined by the employee's circumstances. 'a' (Appointment) is always required. 'x' (Referral award) is added when the employee is moving from another city (cross_city_move is true) or has requested relocation support (support_requested is true). 'y' (Anniversary benefit) is required if the employee is moving from another city. 'd' (Equipment handover) is needed when the company will issue equipment (company_equipment is true). 'e' (Relocation support) is required only if the employee has requested relocation support and the company does not issue equipment. These selections align with observed patterns across all cases, ensuring compliance with the policy's conditional dependencies.

## OL10-015

The 'Anniversary benefit' section (y) is required when the employee is moving from another city (cross_city_move is true) or has requested relocation support (support_requested is true). This pattern is observed across multiple cases where these conditions are met, and the section is consistently added to the draft. However, there are instances where 'y' is added even when neither condition is explicitly met, suggesting additional factors may influence its inclusion. The policy indicates that sections can depend on one or two facts, and 'y' appears to be tied to cross_city_move and support_requested, though further clarification on edge cases is needed.

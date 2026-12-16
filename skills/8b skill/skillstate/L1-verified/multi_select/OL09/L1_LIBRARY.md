# L1 Skill Library

## OL09-001

The required sections are 'e' (Relocation support) when support_requested is true, 'd' (Equipment handover) when company_equipment is true, 'c' (Training schedule) when cohort_training is true, and 'f' (Remote access) when normally_remote is true. 'b' (Onboarding contact) is not universally required but appears in cross_feedback as a possible exception, though its condition remains uncertain. The initial claim of 'b' being mandatory is contradicted, and its inclusion depends on unresolved factors.

## OL09-002

The required sections for the onboarding work order depend on specific employee attributes. 'a' (Appointment) and 'b' (Onboarding contact) are always included. 'c' (Training schedule) is required if cohort_training is true. 'd' (Equipment handover) is needed when company_equipment is true. 'e' (Relocation support) applies if support_requested is true. 'f' (Remote access) is added when normally_remote is true. In the observed cases, adding 'c' alone was insufficient, indicating additional sections based on the facts are necessary for task success.

## OL09-003

The L1 skill for this bucket involves selecting required section IDs based on specific employee attributes. 'a' (Appointment) is always required. 'd' (Equipment handover) is needed when company_equipment is true. 'e' (Relocation support) applies if support_requested is true. 'c' (Training schedule) is required when cohort_training is true. 'f' (Remote access) is necessary if normally_remote is true. Sections 'x' (Referral award) and 'y' (Anniversary benefit) are not consistently required across cases and were included in unsuccessful submissions, indicating they may not be mandatory under the observed policy conditions.

## OL09-004

The required sections for the onboarding work order depend on the employee's specific circumstances. Sections 'a' (Appointment) and 'b' (Onboarding contact) are always required. Section 'd' (Equipment handover) is required if company_equipment is true. Section 'e' (Relocation support) is required if support_requested is true. Section 'f' (Remote access) is required if normally_remote is true. These selections align with the observed patterns in the cases, where 'e' was added for both requested support and cross-city moves, 'd' for company equipment, and 'a'/'b' as baseline requirements.

## OL09-005

The required sections for the onboarding work order are determined by the following conditions: **Appointment (a)** is always required. **Training schedule (c)** is needed if cohort_training = true. **Equipment handover (d)** is required when company_equipment = true. **Relocation support (e)** is mandatory if support_requested = true. **Remote access (f)** is inconsistently applied—added in cases where normally_remote = false (contradicting the explicit policy condition), indicating potential ambiguity or additional dependencies not defined in the facts. The observed cases show consistency in adding e when support_requested = true, while f's inclusion varies, leaving its dependency rules uncertain.

## OL09-006

The L1 skill involves selecting onboarding sections based on employee attributes. Section 'c' (Training schedule) is required when cohort_training is true. Section 'd' (Equipment handover) is required when company_equipment is true. Section 'e' (Relocation support) is required only if cross_city_move and support_requested are both true. Section 'f' (Remote access) is required when normally_remote is true. Section 'x' (Referral award) is not required, as evidenced by zero reward in the initial examples and contradicted by cross_feedback. The skill emphasizes aligning sections strictly with policy rules, avoiding unneeded additions like 'x' which do not contribute to task success.

## OL09-007

The L1 skill involves adding the 'y' (Anniversary benefit) section in both cases, regardless of whether the employee requested relocation support. However, this action did not contribute to task success, as evidenced by the false task_success flag in both case outcomes. The required sections likely depend on other conditions, such as the presence of relocation support requests (support_requested) and company equipment issuance (company_equipment), but the exact selection criteria remain unclear from the observed data. The pattern shows that 'y' was consistently added, yet it was not part of the required sections, indicating a potential misalignment between the policy and the actual task requirements.

## OL09-008

The L1 skill for this bucket involves selecting the 'Appointment' (a) section as a mandatory requirement for all onboarding work orders. Additional sections are conditionally added based on specific employee attributes: 'Relocation support' (e) is included when the employee has requested relocation support (support_requested = true), 'Equipment handover' (d) is added if the company provides equipment (company_equipment = true), 'Remote access' (f) is required for employees who usually work remotely (normally_remote = true), and 'Anniversary benefit' (y) is consistently included. The 'Onboarding contact' (b) and 'Training schedule' (c) sections are added based on cross-city moves (cross_city_move = true) and cohort training attendance (cohort_training = true), respectively. These patterns align with the observed case outcomes, where successful submissions included these sections when their corresponding conditions were met.

## OL09-009

When an employee requests relocation support (support_requested is true), the Onboarding contact section (ID 'b') is required. This is evidenced by all five cases (R07-R19) rewarding the addition of 'b' in their initial steps, regardless of other factors like cross-city moves or training attendance. The section is consistently added first, indicating it is a mandatory step for relocation support requests, as seen in the rewarded actions across all member records.

## OL09-010

The L1 skill for this bucket involves selecting the 'Appointment' (a) section as a mandatory component for all onboarding work orders. The 'Training schedule' (c) is consistently added when the employee will not attend cohort training (cohort_training is false). The 'Equipment handover' (d) is required when the company issues equipment (company_equipment is true). 'Relocation support' (e) is included when the employee has requested relocation support (support_requested is true). 'Referral award' (x) and 'Anniversary benefit' (y) are added in all successful cases, suggesting they are standard additions regardless of specific conditions. These patterns are derived from observing three cases where the draft included these sections, aligning with the facts provided in the requests.

## OL09-011

The required sections for onboarding work orders depend on the employee's circumstances. When the employee is moving from another city (cross_city_move: true), the Equipment handover (d) section is consistently added, as company_equipment is false in all cases. Relocation support (e) is added only when the employee has requested relocation support (support_requested: true), but this is not always the case. Additionally, the Appointment (a) section is always included, and Referral award (x) and Anniversary benefit (y) are added in some scenarios, though their necessity is less clear. The policy indicates that sections apply based on specific facts, with d being required when company_equipment is false and e when support_requested is true, but other sections may vary based on additional factors not explicitly tied to the given facts.

## OL09-012

The L1 skill requires adding 'Relocation support' (ID 'e') when the employee is staying in the same city (cross_city_move=false) and has not requested relocation support (support_requested=false). This is confirmed by the reward for adding 'e' in both in_bucket examples. Other sections like 'Equipment handover' (ID 'd') are required when company_equipment=true, 'Remote access' (ID 'f') when normally_remote=true, and 'Training schedule' (ID 'c') when cohort_training=true. These conditions are met in the current request, making 'e', 'd', 'f', and 'c' mandatory. 'Anniversary benefit' (ID 'y') and 'Appointment' (ID 'a') are not required under the given conditions.

## OL09-013

The L1 skill for this bucket involves selecting the required sections for onboarding based on the employee's attributes. The analysis shows that sections 'a' (Appointment) and 'b' (Onboarding contact) are consistently added across all cases. Section 'e' (Relocation support) is required when the employee has requested relocation support (support_requested = true), which is present in all cases. Section 'f' (Remote access) is required when the employee usually works on site (normally_remote = false), which is also consistent. The section 'x' (Referral award) was erroneously added in some cases, leading to task failure, indicating it is not required. The required sections are 'a', 'b', 'e', and 'f', determined by the facts: support_requested and normally_remote.

## OL09-014

The required sections for the onboarding work order are 'a' (Appointment) and 'x' (Referral award). 'a' is consistently added in all cases, while 'x' is required in scenarios where the employee has requested relocation support or is moving from another city. 'b' (Onboarding contact) is not universally required, as evidenced by counterexamples where it was omitted. The initial claim that 'x' is universally required is invalid, as counterexamples show it can be rejected. 'a' is always required, and 'x' depends on relocation support or cross-city move status.

## OL09-015

The 'y' section (Anniversary benefit) is consistently added when the employee is moving from another city (cross_city_move is true), regardless of whether they have requested relocation support (support_requested). This pattern is observed across multiple cases where cross_city_move is true, including instances where support_requested is false. However, 'y' is not added in cases where cross_city_move is false, indicating that relocation status is the primary trigger for this section. The addition of 'y' appears to be independent of other factors like company equipment or training attendance, aligning with the policy that sections depend on specific factual conditions.

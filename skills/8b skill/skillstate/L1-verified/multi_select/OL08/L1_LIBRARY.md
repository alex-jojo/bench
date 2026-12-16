# L1 Skill Library

## OL08-001

Section 'e' (Relocation support) is required when cross_city_move is true and support_requested is true, as evidenced by cross_feedback examples where 'e' was missing despite both conditions being met. No other sections are consistently required based on the provided evidence.

## OL08-002

The required sections for onboarding depend on the employee's attributes. 'a' (Appointment) and 'b' (Onboarding contact) are always required. 'c' (Training schedule) applies if cohort_training is true. 'd' (Equipment handover) is needed when company_equipment is true. 'e' (Relocation support) is required if support_requested is true. 'f' (Remote access) applies when normally_remote is true. In the observed cases, 'c' was added but not rewarded, suggesting it may not be required in all scenarios, while 'd' and 'e' aligned with their respective conditions.

## OL08-003

The condition for section 'd' (Equipment handover) is not solely dependent on company_equipment=true. Counterexamples show 'd' was rewarded with company_equipment=false, indicating other factors like support_requested or cross_city_move may influence its inclusion. However, no consistent pattern emerges across cases, leaving the exact dependencies uncertain. The policy's explicit condition (company_equipment) is invalid, and the true condition remains unresolved due to inconsistent evidence.

## OL08-004

In all observed cases, the 'Relocation support' section (ID 'e') is added when the employee has requested relocation support (support_requested = true), but there are counterexamples where 'e' is added even when support_requested = false, contradicting this rule. The addition of 'e' is inconsistent with the stated condition, suggesting the policy may not strictly depend on support_requested alone. Other factors like cross_city_move or cohort_training might influence the decision, but no clear pattern exists. The reward for adding 'e' varies, with some cases rewarding it despite false support_requested, indicating the policy may have exceptions or additional conditions not observed in the data. No definitive rule can be established due to conflicting evidence.

## OL08-005

The required sections for onboarding depend on the employee's circumstances. 'a' (Appointment) is always included. 'b' (Onboarding contact) is added when cross_city_move is true. 'd' (Equipment handover) is required if company_equipment is true. 'e' (Relocation support) is added when support_requested is true. 'f' (Remote access) is not consistently tied to normally_remote, as counterexamples show it was rewarded when normally_remote was false, contradicting initial assumptions. These conditions are derived from observed patterns, with 'f' remaining uncertain due to conflicting evidence.

## OL08-006

The required sections are determined by specific employee attributes. 'Relocation support' (e) is required if cross_city_move and support_requested are both true. 'Training schedule' (c) is mandatory when cohort_training is true. 'Remote access' (f) is needed if normally_remote is true. 'Equipment handover' (d) is not required when company_equipment is false. 'Referral award' (x) and 'Anniversary benefit' (y) are not required based on observed patterns, despite some counterexamples where they were rewarded, which may indicate policy inconsistencies or errors in recorded rewards.

## OL08-007

The evidence indicates that section 'y' (Anniversary benefit) is not required, as its addition was inconsistently rewarded (0 in some cases, 1 in others) and contradicts the policy's fact-based dependency rules. Sections 'e' (Relocation support) and 'd' (Equipment handover) are reliably added when support_requested is true and company_equipment is false, respectively. 'c' (Training schedule) aligns with cohort_training. 'a' (Appointment) and 'b' (Onboarding contact) are standard. 'x' (Referral award) lacks clear dependency. The required sections are 'a', 'b', 'c', 'd', 'e', but 'x' and 'y' are uncertain due to conflicting examples.

## OL08-008

The L1 skill for this bucket involves selecting required onboarding sections based on employee attributes. The Appointment (a) is always added. Equipment handover (d) is required when company_equipment is true. Relocation support (e) is required when support_requested is true. Training schedule (c) is required when cohort_training is true. Remote access (f) is required when normally_remote is true. Referral award (x) and Anniversary benefit (y) are added in some cases but not all, likely based on additional factors. The successful submissions consistently include a, and combinations of d, e, c, f depending on the specific facts provided in each request.

## OL08-009

The required sections for the onboarding work order are determined by these conditions: 'Appointment' (a) is always included. 'Onboarding contact' (b) is required if cross_city_move = true and support_requested = false. 'Equipment handover' (d) is needed if company_equipment = true. 'Training schedule' (c) is required if cohort_training = true. 'Relocation support' (e) is added if support_requested = true. 'Remote access' (f) is required if normally_remote = true. Sections x and y are not tied to the five facts and are not required here.

## OL08-010

The L1 skill involves adding 'Training schedule' (c) when cross_city_move = true, as evidenced by five in_bucket cases where this section was rewarded. However, two cross_feedback counterexamples show that adding 'c' when cross_city_move = true can result in a reward of 0, indicating uncertainty about the policy's consistency. The policy may require 'c' for cross_city_move = true, but exceptions exist where other conditions (e.g., cohort_training = true) override this rule. Other sections like 'Relocation support' (e) or 'Equipment handover' (d) depend on additional factors like support_requested or company_equipment, but 'c' remains primarily tied to cross_city_move = true, with uncertain exceptions.

## OL08-011

The L1 skill for this bucket is to add the 'Equipment handover' section (ID 'd') whenever the employee is moving from another city (cross_city_move is true) or has requested relocation support (support_requested is true). This is evidenced by 14 cases where adding 'd' was rewarded, indicating it is required in these scenarios. The section is consistently added across all cases, regardless of whether company equipment is issued, as the policy prioritizes relocation-related actions over equipment provision. The observed pattern shows that 'd' is mandatory for cross-city moves or relocation support requests, ensuring proper onboarding logistics.

## OL08-012

The required sections for onboarding work orders are determined by the following conditions: 'a' (Appointment) is always included. 'e' (Relocation support) is added when the employee has requested relocation support (support_requested = true). 'd' (Equipment handover) is required if the company will issue equipment (company_equipment = true). 'f' (Remote access) is included when the employee usually works remotely (normally_remote = true). 'c' (Training schedule) is added if the employee will attend cohort training (cohort_training = true). These selections ensure compliance with the policy based on observed patterns in successful submissions across all cases.

## OL08-013

The required sections for onboarding depend on specific employee attributes. Section 'a' (Appointment) is always required. Section 'd' (Equipment handover) is consistently added regardless of company equipment status. Section 'e' (Relocation support) applies when the employee requests relocation support. Section 'b' (Onboarding contact) is needed for cross-city moves. Section 'f' (Remote access) is required when the employee works on-site. The 'y' (Anniversary benefit) section appears in one case but lacks clear policy linkage, suggesting potential variability or additional criteria not explicitly defined in the facts.

## OL08-014

The L1 skill involves adding the 'Referral award' (section x) when the employee has requested relocation support (support_requested = true) or when company equipment is issued (company_equipment = true). Section 'Appointment' (a) is always included. 'Onboarding contact' (b) is added when the employee is moving from another city (cross_city_move = true). 'Relocation support' (e) is included when support is requested. The skill also notes that 'Training schedule' (c) is added when cohort training is not required (cohort_training = false), and 'Equipment handover' (d) is added when company equipment is issued. Success in submission depends on including all required sections, with 'Referral award' being conditionally added based on relocation support or equipment provision.

## OL08-015

The 'Relocation support' section (y) is added when the employee is moving from another city (cross_city_move is true) or has requested relocation support (support_requested is true). Across 14 cases, 'y' was consistently added in scenarios where cross_city_move was true, regardless of support_requested status. Additionally, 'y' was added when support_requested was true, even if cross_city_move was false. However, there were instances where 'y' was added despite neither condition being met, indicating potential policy flexibility or additional factors not captured by the two primary conditions. The observed pattern suggests that 'y' is required for relocation-related scenarios, but its inclusion may also depend on other implicit factors or exceptions in the policy.

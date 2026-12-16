# L1 Skill Library

## OL08-001

When support_requested is true, section 'e' (Relocation support) is required, and section 'b' (Onboarding contact) is consistently added. However, task success depends on including all necessary sections, which was not achieved in the cases, as evidenced by the false task_success flag despite adding 'b' and 'e' in one case and missing 'e' in the other. The reward for adding 'b' was 0, indicating it may not be required, but it was still added in both instances.

## OL08-002

The required sections for onboarding depend on the employee's attributes. 'a' (Appointment) and 'b' (Onboarding contact) are always required. 'c' (Training schedule) applies if cohort_training is true. 'd' (Equipment handover) is needed when company_equipment is true. 'e' (Relocation support) is required if support_requested is true. 'f' (Remote access) applies when normally_remote is true. In the observed cases, 'c' was added but not rewarded, suggesting it may not be required in all scenarios, while 'd' and 'e' aligned with their respective conditions.

## OL08-003

The L1 skill involves selecting section 'd' (Equipment handover) when company_equipment is true, as observed in both cases R01 and R18. However, task success remained false in both instances, indicating that additional sections like 'e' (Relocation support) or 'f' (Remote access) may have been required based on other facts (e.g., cross_city_move, support_requested, normally_remote). The reward for adding 'd' was 0 in both cases, suggesting that the policy's dependency on specific fact combinations (e.g., company_equipment + cross_city_move) was not fully aligned with the final required sections. Case R01 (cross_city_move=true, support_requested=false) added 'd' but also included 'e' and 'x', while R18 (support_requested=true, normally_remote=true) added 'd', 'e', 'f', and 'x', highlighting variability in section dependencies despite shared company_equipment=true. The process points accumulated (3 and 1 respectively) reflect partial alignment with policy, but the final task_success=false implies missing or incorrect section requirements.

## OL08-004

In all observed cases where the employee is moving from another city (cross_city_move = true), the 'Relocation support' section (ID 'e') is added regardless of whether relocation support was requested (support_requested). However, task_success remains false in all instances, indicating that adding 'e' alone is insufficient. The addition of 'e' occurs consistently when cross_city_move is true, but other factors (e.g., cohort_training, company_equipment) may influence the final outcome. No other sections are universally required across these cases.

## OL08-005

The required sections for onboarding depend on the employee's circumstances. 'a' (Appointment) is always included. 'b' (Onboarding contact) is added when the employee is moving from another city (cross_city_move is true). 'd' (Equipment handover) is required if the company will issue equipment (company_equipment is true). 'e' (Relocation support) is added when the employee has requested relocation support (support_requested is true). 'f' (Remote access) is included if the employee usually works remotely (normally_remote is true) or if they attend cohort training (cohort_training is true). These conditions are derived from the observed patterns across the three cases, where sections were consistently added based on the specified facts.

## OL08-006

The L1 skill for this bucket involves selecting sections based on specific employee attributes. When an employee is moving from another city (cross_city_move=true), the 'Relocation support' (e) section is required if they have requested relocation support (support_requested=true). The 'Training schedule' (c) is mandatory for employees attending cohort training (cohort_training=true). The 'Remote access' (f) section is needed if the employee usually works remotely (normally_remote=true). The 'Referral award' (x) was added in both cases but was not a required section, as evidenced by the failed task success in submissions. The 'Equipment handover' (d) was included in drafts but is not required when company_equipment is false. The 'Anniversary benefit' (y) was added in submissions but is not a mandatory section based on the observed patterns.

## OL08-007

In both cases where relocation support was requested (support_requested: true), the 'y' (Anniversary benefit) section was added to the draft, despite the task failing to meet success criteria. This suggests a pattern of adding 'y' when relocation support is requested, though it does not directly correlate with task success. The addition of 'y' occurred in both scenarios where the employee was moving (R14) or staying in the same city (R07), indicating it may depend on the support_requested fact rather than other attributes like cross_city_move or cohort_training. However, since the task_success remained false in both cases, 'y' appears to be an unneeded section in these contexts, highlighting a potential policy gap where 'y' is added based on support_requested but does not contribute to task completion.

## OL08-008

The L1 skill for this bucket involves selecting required onboarding sections based on employee attributes. The Appointment (a) is always added. Equipment handover (d) is required when company_equipment is true. Relocation support (e) is required when support_requested is true. Training schedule (c) is required when cohort_training is true. Remote access (f) is required when normally_remote is true. Referral award (x) and Anniversary benefit (y) are added in some cases but not all, likely based on additional factors. The successful submissions consistently include a, and combinations of d, e, c, f depending on the specific facts provided in each request.

## OL08-009

The required sections for the onboarding work order depend on the employee's attributes. If the employee is moving from another city (cross_city_move = true), the 'Onboarding contact' (b) is required. If the company will issue equipment (company_equipment = true), 'Equipment handover' (d) is needed. 'Training schedule' (c) is required if cohort training is attended (cohort_training = true). 'Relocation support' (e) is added if the employee requested support (support_requested = true). 'Remote access' (f) is required if the employee usually works remotely (normally_remote = true). 'Appointment' (a) is always included as the first section. Sections like 'Referral award' (x) and 'Anniversary benefit' (y) are added based on additional criteria not explicitly tied to the five facts, but they appear in successful submissions when other conditions are met.

## OL08-010

The L1 skill involves adding the 'Training schedule' (section 'c') when the employee is moving from another city (cross_city_move = true), as evidenced by all five cases where this section was added. This action is rewarded in every instance, indicating it is required for cross-city moves regardless of other factors like relocation support or remote work status. Other sections like 'Equipment handover' (d) or 'Relocation support' (e) are added based on additional conditions, but 'c' is consistently mandated for cross-city moves.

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

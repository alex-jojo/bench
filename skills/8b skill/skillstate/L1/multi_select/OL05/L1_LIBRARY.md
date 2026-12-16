# L1 Skill Library

## OL05-001

In the observed bucket, all three cases initiated with adding section 'b' (Onboarding contact) as the first action, which was accepted but did not earn a reward (reward 0). The submissions included varying sections (e.g., 'a', 'b', 'c', 'd', 'e', 'f', 'x', 'y'), but task_success remained false across all cases. The required sections likely depend on specific facts like cross_city_move and support_requested, but the exact dependencies were not fulfilled in these instances. The pattern shows that 'b' was consistently added, yet it did not align with the final required set, indicating a need to evaluate other conditions (e.g., cohort_training, company_equipment, normally_remote) to determine correct section dependencies.

## OL05-002

The required sections for onboarding depend on specific employee attributes. Section 'c' (Training schedule) is always required due to cohort training. Section 'f' (Remote access) is mandatory for employees who usually work remotely. Section 'e' (Relocation support) is needed when the employee has requested relocation assistance. Section 'd' (Equipment handover) is required if the company will issue equipment. Section 'a' (Appointment) is always included. Section 'b' (Onboarding contact) is added when the employee is moving from another city. These selections align with the observed patterns in the provided cases, where 'c' and 'f' were consistently added, 'e' and 'd' varied based on the facts, and 'b' was included when cross-city movement was indicated.

## OL05-003

The L1 skill for this bucket involves adding the 'd' (Equipment handover) section when company_equipment is true, which is consistently required in both cases. The 'e' (Relocation support) section is added when cross_city_move is true, as seen in R03 but not R18. Additionally, 'c' (Training schedule) is included when cohort_training is true. These selections align with the observed patterns in the case outcomes, where 'd' was always added, 'e' was added in R03, and 'c' was included in R03's draft. The skill emphasizes conditional dependencies based on the five facts, ensuring sections are added only when their corresponding conditions are met.

## OL05-004

The required section for onboarding work orders is 'e' (Relocation support) when the employee is moving from another city (cross_city_move: true) and has not requested relocation support (support_requested: false). Additionally, 'd' (Equipment handover) is required if the company issues equipment (company_equipment: true), and 'f' (Remote access) is needed if the employee usually works remotely (normally_remote: true). These selections are based on the observed patterns in the cases, where 'e' was consistently added for cross-city moves without support requests, while other sections depend on specific attributes like equipment provision and remote work status. The task success was false in submissions, indicating potential misalignment with the required sections, but the core requirement for 'e' remains consistent across all cases.

## OL05-005

The L1 skill involves selecting sections based on employee attributes. When an employee is normally remote (normally_remote: true) and the company provides equipment (company_equipment: true), the 'Remote access' (f) section is added. However, task success was not achieved in either case, suggesting additional required sections may depend on other factors like relocation status (cross_city_move: true) and relocation support requests (support_requested: true). In the first case, 'Relocation support' (e) was not included despite the cross-city move and support request, while in the second case, 'Relocation support' (e) was included but the task still failed. This indicates that the required sections may vary based on unobserved or additional policy conditions beyond the explicitly stated facts.

## OL05-006

The required sections for the onboarding work order depend on the employee's attributes. 'a' (Appointment) and 'c' (Training schedule) are always required. 'd' (Equipment handover) is required if company_equipment is true. 'e' (Relocation support) is required if support_requested is true. 'x' (Referral award) is always included. 'f' (Remote access) is required when normally_remote is true. 'y' (Anniversary benefit) is added upon submission, but its necessity is not explicitly tied to any fact. The examples show 'y' is included in both cases, suggesting it may be a standard addition, though its policy basis is unclear.

## OL05-007

In both cases (R09 and R20), the section 'y' (Anniversary benefit) was added to the draft when the employee was moving from another city (cross_city_move: true) and had not requested relocation support (support_requested: false). However, the task_success remained false, and the reward was 0 in both instances, indicating that 'y' was not a required section for task completion. The addition of 'y' occurred despite variations in other facts: R09 involved an on-site worker without company equipment (company_equipment: false, normally_remote: false), while R20 involved a remote worker with company equipment (company_equipment: true, normally_remote: true). The policy suggests that 'y' may not be conditionally required, as its inclusion did not align with task success, and the reward system did not recognize it as a necessary step.

## OL05-008

The required sections for the onboarding work order are always 'Appointment' (a). Additionally, 'Training schedule' (c) is required when the employee attends cohort training (cohort_training is true). 'Relocation support' (e) is required if the employee has requested relocation support (support_requested is true). 'Remote access' (f) is required if the employee usually works remotely (normally_remote is true). The sections 'Equipment handover' (d), 'Referral award' (x), and 'Anniversary benefit' (y) are not consistently required based on the provided data and may depend on additional factors not specified in the task.

## OL05-009

The required sections for the onboarding work order are determined by the following conditions: 'b' (Onboarding contact) and 'a' (Appointment) are always added. 'e' (Relocation support) is required when support_requested is true. 'd' (Equipment handover) is added if company_equipment is true. 'f' (Remote access) is included when normally_remote is true. 'c' (Training schedule) is added if cohort_training is false. Sections 'x' (Referral award) and 'y' (Anniversary benefit) are inconsistently added across cases but appear in successful submissions, possibly based on additional criteria not explicitly tied to the five facts. The exact set of required sections depends on the combination of these conditions, with 'b' and 'a' serving as mandatory starting points.

## OL05-010

The required sections for the onboarding work order are determined by the employee's specific circumstances. Section 'a' (Appointment) is always required. Section 'b' (Onboarding contact) is needed if the employee is moving from another city (cross_city_move is true). Section 'c' (Training schedule) is required if the employee will attend cohort training (cohort_training is true). Section 'd' (Equipment handover) is necessary when the company issues equipment (company_equipment is true). Section 'e' (Relocation support) applies if the employee has requested relocation support (support_requested is true). Section 'f' (Remote access) is required when the employee usually works remotely (normally_remote is true). These selections ensure compliance with the company's policy based on the provided facts.

## OL05-011

The required sections for onboarding are determined by the employee's circumstances. **Appointment (a)** is always included. **Training schedule (c)** is added when cohort training is required. **Equipment handover (d)** is necessary if the company issues equipment or if relocation support is requested. **Relocation support (e)** is included when support is requested. **Remote access (f)** is added if the employee works remotely. **Onboarding contact (b)** is required for cross-city moves or when relocation support is requested. These selections align with observed patterns where 'd' and 'e' are frequently added alongside 'a' and 'c', and 'b' is included for relocation or cross-city scenarios.

## OL05-012

The required sections for the onboarding work order include 'e' (Relocation support) when the employee has requested relocation support (support_requested = true). Additionally, 'a' (Appointment) is always added, 'c' (Training schedule) is required if the employee attends cohort training (cohort_training = true), and 'd' (Equipment handover) is needed if the company issues equipment (company_equipment = true). These selections align with observed patterns in the cases, where 'e' was consistently added for requested support, while other sections depend on specific conditions. The final draft must include these sections to ensure task success, as evidenced by the reward and submission outcomes in the case studies.

## OL05-013

The required section 'f' (Remote access) is added when the employee is moving from another city (cross_city_move=true) and has requested relocation support (support_requested=true), or when they usually work remotely (normally_remote=true) and the company provides equipment (company_equipment=true). Across 14 cases, 'f' was consistently added in scenarios where these conditions overlapped. Notably, in 9 instances where cross_city_move and support_requested were both true, 'f' was included, while in 5 cases where normally_remote and company_equipment were both true, 'f' was also added. This pattern aligns with the policy of requiring remote access for relocation scenarios or when remote work and equipment provision co-occur, ensuring alignment with operational needs.

## OL05-014

The L1 skill for this bucket involves selecting the required section IDs for onboarding work orders based on the provided facts. The required sections are determined by the following patterns: 'a' (Appointment) is always included. 'c' (Training schedule) is added when cohort_training is true. 'd' (Equipment handover) is included if company_equipment is true. 'e' (Relocation support) is required when support_requested or cross_city_move is true. 'f' (Remote access) is added if normally_remote is true. 'x' (Referral award) is included when support_requested is true. These selections are consistently rewarded in the case outcomes, indicating their necessity based on the underlying policy and observed patterns in the data.

## OL05-015

The 'Relocation support' section (ID 'y') is required whenever the employee has requested relocation support (support_requested is true). This is evidenced by multiple cases where adding 'y' was rewarded and led to task success when support_requested was true. While other factors like cross_city_move or company_equipment may vary, the presence of support_requested being true consistently triggers the need for 'y'. Cases where support_requested was false (e.g., R08) still added 'y' but resulted in task success, indicating that 'y' may be required regardless of support_requested status. However, the majority of successful outcomes align with 'y' being required when support_requested is true.

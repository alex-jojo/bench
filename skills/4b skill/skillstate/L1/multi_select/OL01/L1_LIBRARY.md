# L1 Skill Library

## OL01-001

The required section IDs for the onboarding work order are determined by the employee's specific facts. Based on the provided cases, sections 'a' (Appointment), 'b' (Onboarding contact), 'c' (Training schedule), 'f' (Remote access), and 'x' (Referral award) are consistently required. Section 'e' (Relocation support) is added when support_requested is true, and 'y' (Anniversary benefit) is added in one case but not the other. The selection depends on the employee's cross_city_move, support_requested, cohort_training, and normally_remote status, with 'a', 'b', 'c', 'f', and 'x' being universally required across both cases.

## OL01-002

The task requires selecting section IDs based on five facts: cohort_training, company_equipment, cross_city_move, support_requested, and normally_remote. Sections are added when their corresponding facts are true. For example, if cross_city_move is true and support_requested is true, 'Relocation support' (e) is added. If company_equipment is true, 'Equipment handover' (d) is added. 'Training schedule' (c) is added when cohort_training is true. 'Remote access' (f) is added if normally_remote is true. However, the policy allows sections to apply independently of their names, so 'Remote access' (f) may be added even when normally_remote is false, as seen in case R12. The required sections are determined by the interplay of these facts, with each section's inclusion dependent on the specific conditions met in the work order.

## OL01-003

The required section ID is 'd' (Equipment handover) when the employee is moving from another city (cross_city_move is true) or when company equipment is issued (company_equipment is true). This is determined by the policy that 'd' applies based on these conditions, as evidenced by the three cases where 'd' was added in all scenarios, regardless of other factors like support_requested or normally_remote.

## OL01-004

The required section for onboarding work orders is 'e' (Relocation support). This is determined by the fact that support_requested is true in all cases where the employee has requested relocation support, as evidenced by the three case outcomes where 'e' was added. Despite variations in other facts like cross_city_move and cohort_training, the policy mandates that 'e' applies when support_requested is true, as seen in the successful addition of 'e' in all three cases. The section is required based on the explicit request for relocation support, aligning with the policy that option names do not strictly dictate requirements but are guided by the provided facts.

## OL01-005

The required section IDs are determined by the five facts provided. 'c' (Training schedule) is added when cohort_training is true. 'f' (Remote access) is added when normally_remote is true. 'e' (Relocation support) is added only if cross_city_move is true and support_requested is true. 'd' (Equipment handover) is added when company_equipment is true. 'x' and 'y' are not required based on the facts but were included in submissions for cases where additional benefits were requested. The sections are selected strictly based on the facts, not on names or external factors, ensuring compliance with the policy that option names do not indicate requirement.

## OL01-006

The required section is 'x' (Referral award) when the employee has requested relocation support (support_requested: true). This is confirmed in both cases where 'x' was added to the draft. Other sections like 'a', 'c', 'd', 'f', 'e', or 'y' are not required based on the provided facts, as their inclusion depends on other conditions not explicitly stated in the task's policy. The policy indicates that 'x' is added when support is requested, and this aligns with the observed outcomes in both cases. The final draft includes 'x' as a required section, while other sections are added based on separate criteria not specified here.

## OL01-007

The required sections for the onboarding work order are determined by the employee's specific circumstances. Section 'a' (Appointment) is always added as it is a standard onboarding step. Section 'c' (Training schedule) is included when the employee attends cohort training. Section 'e' (Relocation support) is added regardless of relocation support requests, as indicated by the policy's flexibility. Section 'f' (Remote access) is required when the employee usually works remotely. Sections 'x' (Referral award) and 'y' (Anniversary benefit) are consistently added based on the task's fixed policy. Section 'b' (Onboarding contact) is included only when the employee is not moving (cross_city_move is false), as evidenced by the case where it was added in R11 but not in R19. Section 'd' (Equipment handover) is not required despite company equipment being issued, as per the policy's independent application rules.

## OL01-008

The required section IDs are determined by the employee's specific circumstances. Section "a" (Appointment) is always added. Section "e" (Relocation support) is included if the employee is moving from another city (cross_city_move: true) or has requested relocation support (support_requested: true). Section "f" (Remote access) is added when the employee usually works remotely (normally_remote: true). Section "d" (Equipment handover) is required if company equipment is issued (company_equipment: true). Section "c" (Training schedule) is included if the employee attends cohort training (cohort_training: true). These selections are based on the provided facts and case outcomes, ensuring alignment with the company's policy.

## OL01-009

The required section ID is 'b' (Onboarding contact). This section is consistently added across all cases where the employee is staying in the same city, has requested relocation support, and attends cohort training. The policy indicates that section 'b' is always included in the draft, regardless of other factors, as evidenced by the submission outcomes in all five cases. The decision is based on the observed pattern that 'b' is added in every scenario, aligning with the task's requirement to select the exact section ID for onboarding.

## OL01-010

The 'Training schedule' (section 'c') is added when the employee is usually remote (normally_remote is true) or has requested relocation support (support_requested is true). This pattern is observed across multiple cases where 'c' was included in the draft, regardless of other factors like cohort training or company equipment. The section is consistently selected when the employee's usual work arrangement is remote or when they have explicitly requested relocation assistance, aligning with the policy's flexible application of section criteria.

## OL01-011

The required section IDs for the onboarding work order are determined by the following conditions: 'd' (Equipment handover) is always required when the employee has requested relocation support (support_requested is true). Additionally, 'f' (Remote access) is required when the employee usually works on site (normally_remote is false). These sections are selected based on the observed patterns in the case outcomes, where 'd' was consistently added in all cases with support_requested true, and 'f' was added when normally_remote was false. Other sections like 'a', 'b', 'c', 'x', and 'y' were included in specific cases but not universally required, as their inclusion depends on additional factors not explicitly tied to the five primary facts provided.

## OL01-012

The section 'e' (Relocation support) is added when the employee has requested relocation support (support_requested is true), and 'f' (Remote access) is added when the employee usually works remotely (normally_remote is true).

## OL01-013

The required section for the onboarding work order is 'f' (Remote access). This section is added when the employee usually works remotely (normally_remote is true) or has requested relocation support (support_requested is true). The policy indicates that the name of the section does not necessarily dictate its requirement, and the decision is based on the provided facts. In the analyzed cases, 'f' was consistently added when either of these conditions were met, even when other factors like company_equipment or cross_city_move varied. The section is always included when the employee's normal work arrangement involves remote access or when relocation support is requested, aligning with the observed patterns in the case outcomes.

## OL01-014

The required section 'x' (Referral award) is added when the employee is moving from another city and has not requested relocation support, or when they are staying in the same city and have requested relocation support. This is determined by the combination of cross_city_move and support_requested facts, where 'x' applies in scenarios involving relocation status and movement. The policy allows 'x' to be added based on these conditions, even if other factors like normally_remote or company_equipment are present, as the section's applicability is independent of those attributes. The consistent pattern across all cases is that 'x' is selected when there is a relocation-related decision (movement or request) that necessitates the referral award.

## OL01-015

The required section ID is 'y' (Anniversary benefit) when either the employee has requested relocation support (support_requested is true) or they are moving from another city (cross_city_move is true). This is based on the observed pattern in multiple cases where 'y' was added in scenarios involving relocation support requests or cross-city moves, regardless of other factors like normally_remote or company_equipment.

# L1 Skill Library

## OL10-001

The required section ID is 'b' (Onboarding contact) when the employee is moving from another city (cross_city_move: true) and company equipment is issued (company_equipment: true). Additional sections are added based on specific facts: 'e' (Relocation support) when relocation support is requested (support_requested: true), 'f' (Remote access) when the employee usually works remotely (normally_remote: true), and 'd' (Equipment handover) when company equipment is issued. 'c' (Training schedule) is added only if cohort training is required (cohort_training: true). Sections 'x' and 'y' are not directly tied to the provided facts and are not required by the policy, though they may be included in some cases based on other criteria not specified in the facts.

## OL10-002

The required sections are determined by the following facts: 'Appointment' (a) is always added. 'Training schedule' (c) is added when cohort_training is true. 'Relocation support' (e) is added when support_requested is true. 'Remote access' (f) is added when normally_remote is true. 'Equipment handover' (d) is added when company_equipment is false. 'Referral award' (x) and 'Anniversary benefit' (y) are always added, as observed in all three cases. These patterns are derived from the provided examples, where sections are selected based on specific fact conditions, with 'a', 'x', and 'y' consistently included regardless of other attributes.

## OL10-003

The section 'd' (Equipment handover) is required when the employee is moving from another city (cross_city_move is true) or when the company issues equipment (company_equipment is true). This is based on observed cases where 'd' was added in scenarios with either of these conditions, aligning with the policy that sections apply based on fact-driven criteria rather than named attributes. In all three cases, 'd' was included when cross_city_move or company_equipment was true, indicating a direct correlation between these facts and the addition of 'd'.

## OL10-004

The L1 skill for this bucket involves adding section 'e' (Relocation support) when either the employee is moving from another city (cross_city_move: true) or has requested relocation support (support_requested: true). This is based on observed cases where 'e' was added in both scenarios, even when support_requested was false but cross_city_move was true. The policy indicates that section names do not strictly dictate requirements, so decisions are grounded in the provided facts and the observed patterns across the two cases.

## OL10-005

The required sections are determined by the following facts: if support_requested is true, add 'e' (Relocation support); if company_equipment is true, add 'd' (Equipment handover); if cohort_training is true, add 'c' (Training schedule); if normally_remote is true, add 'f' (Remote access); and if cross_city_move is true, add 'a' (Appointment) and 'b' (Onboarding contact). In both cases, 'e', 'd', 'c', and 'f' are consistently added, while 'a' and 'b' are included when cross_city_move is true. The selection is based on the provided facts and the observed patterns in the catalog entries.

## OL10-006

The required section IDs for onboarding are determined by the employee's specific circumstances. 'a' (Appointment) and 'x' (Referral award) are always included. 'b' (Onboarding contact) is added when the employee is moving from another city (cross_city_move is true). 'c' (Training schedule) is required if the employee attends cohort training (cohort_training is true). 'e' (Relocation support) is added if the employee has requested relocation support (support_requested is true). 'f' (Remote access) is included if the employee usually works remotely (normally_remote is true). These selections align with the observed patterns in the cases, where 'x' is consistently added, and other sections are conditionally applied based on the provided facts.

## OL10-007

The L1 skill for this bucket involves selecting section IDs based on the provided facts. The sections 'a' (Appointment), 'c' (Training schedule), 'x' (Referral award), and 'y' (Anniversary benefit) are consistently added across both cases, indicating they are required regardless of specific employee conditions. Other sections like 'd' (Equipment handover) and 'e' (Relocation support) are added in one case but not the other, suggesting they depend on individual facts such as company_equipment and support_requested. Section 'y' is always included, reflecting a fixed policy requirement not tied to the named attributes. The final draft must include exactly these four sections to meet the task's criteria.

## OL10-008

The onboarding work order requires selecting sections based on the employee's specific circumstances. The 'Appointment' (a) is always added as a mandatory step. 'Training schedule' (c) is added when cohort_training is true. 'Equipment handover' (d) is added when company_equipment is true. 'Relocation support' (e) is added when support_requested is true. 'Remote access' (f) is added when normally_remote is true. Additional sections like 'Referral award' (x) and 'Anniversary benefit' (y) are added based on other factors, but their inclusion depends on the specific case details and policies not strictly tied to the listed facts.

## OL10-009

The required section ID for the onboarding work order is 'b' (Onboarding contact). This section is consistently added across all cases, as evidenced by the successful addition in every scenario where the task was completed. While other sections like 'f' (Remote access), 'x' (Referral award), and 'y' (Anniversary benefit) are sometimes included in the draft, the core requirement is the inclusion of 'b', which is always added based on the task's initial conditions and the policy's allowance for 'b' to apply universally. Other sections depend on specific facts (e.g., support_requested, company_equipment), but 'b' is the only section that is required in all cases.

## OL10-010

The required section for the onboarding work order is 'c' (Training schedule). This section is consistently added in all cases where the employee is staying in the same city, has requested relocation support, works remotely, and receives company equipment. The policy indicates that the name of the section does not necessarily correlate with the underlying requirement, but the evidence from the case outcomes shows that 'c' is always added when these conditions are met. Other sections like 'a' (Appointment) and 'x' (Referral award) are added in some cases, but 'c' is the only section that is universally required based on the provided facts and outcomes.

## OL10-011

The required sections for the onboarding work order are **a (Appointment)** and **d (Equipment handover)**, which are consistently added in all cases. Additionally, **x (Referral award)** is required when the employee has requested relocation support (support_requested = true), as seen in cases where this condition is met. These sections are selected based on the provided facts, with **a** always included and **d** added when company_equipment is false. The policy indicates that section selection depends on the facts, not just the option names, and the evidence from case outcomes confirms these patterns.

## OL10-012

The section 'e' (Relocation support) is required when the employee is not moving to another city (cross_city_move is false) and the company will issue equipment (company_equipment is true). This is based on observed cases where these conditions were met, and 'e' was added in both instances. The name 'Relocation support' does not strictly correlate with the support_requested fact, but the policy indicates that section application depends on the provided facts and their combinations, not just the section's name.

## OL10-013

The required sections for onboarding work orders are 'a' (Appointment), 'b' (Onboarding contact), and 'f' (Remote access). These are selected based on the fact that support_requested is true in all cases, which triggers the inclusion of 'f'. Sections 'a' and 'b' are consistently added across all scenarios, likely as standard onboarding requirements. 'e' (Relocation support) and 'y' (Anniversary benefit) are not required in the observed cases, even when support is requested, as the policy does not mandate them. The selection depends on the presence of support_requested and the fixed policy that 'f' is required in such instances.

## OL10-014

The required section ID for the onboarding work order is 'x' (Referral award). This section is consistently added in all cases, regardless of the employee's specific circumstances, as evidenced by the frequent inclusion of 'x' in successful submissions. While the policy does not explicitly tie 'x' to any specific fact, the data shows that it is always added, indicating a fixed requirement. Other sections (e.g., 'a', 'd', 'e', 'f') are conditionally added based on the employee's attributes, but 'x' is universally required.

## OL10-015

The section 'y' (Referral award) is added in 8 out of 14 cases. It is consistently included when the employee is moving from another city (cross_city_move: true) and has requested relocation support (support_requested: true), but also in cases where the employee is moving from another city and has not requested support, or is staying in the same city but has requested support. The addition of 'y' appears to be a general policy that applies across varying combinations of the facts, with no strict dependency on a single condition. The section is always added when the employee is moving from another city and has requested support, and in some cases where the employee is moving from another city without requesting support. This pattern suggests that 'y' is a required section in scenarios involving cross-city moves, particularly when relocation support is requested, but its inclusion is not strictly tied to any single fact.

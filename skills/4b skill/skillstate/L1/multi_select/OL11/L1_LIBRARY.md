# L1 Skill Library

## OL11-001

The required section IDs for onboarding work orders are determined by the provided facts and policy. 'Onboarding contact' (b) is always added, as it is included in all cases. 'Relocation support' (e) is added in all cases, even when support_requested is false, indicating it may be a policy requirement regardless of the fact. 'Referral award' (x) is consistently added, suggesting it is always required. Other sections like 'Training schedule' (c), 'Equipment handover' (d), 'Remote access' (f), and 'Anniversary benefit' (y) are added based on specific conditions but are not universally required. Thus, the mandatory sections are b, e, and x.

## OL11-002

The required section IDs for the onboarding work order are determined by the employee's specific circumstances. Section 'c' (Training schedule) is always required when cohort_training is true. Section 'e' (Relocation support) is added if support_requested is true, regardless of cross_city_move. Section 'd' (Equipment handover) is required when company_equipment is true, and section 'f' (Remote access) is added if normally_remote is true. In the provided cases, 'c' is required in both scenarios due to cohort_training, 'e' is added in both due to support_requested, and 'd' is included in the second case where company_equipment is true. The final draft must include 'c', 'e', and 'd' when applicable, with 'f' added if normally_remote is true. Each section is selected based on the fixed policy and the employee's attributes, not inferred from the section names.

## OL11-003

The required sections for onboarding are determined by the five facts: cohort_training, company_equipment, cross_city_move, support_requested, and normally_remote. Section 'd' (Equipment handover) is required when company_equipment is true. Section 'c' (Training schedule) is required when cohort_training is true. Section 'e' (Relocation support) is required when cross_city_move is true or support_requested is true. Section 'f' (Remote access) is required when normally_remote is true. Section 'a' (Appointment) is added in cases where the employee is moving from another city, as evidenced by the case outcomes where 'd' is consistently included despite varying equipment status. The selection must align strictly with the facts, not the names of the sections, and must include exactly one ID per required fact.

## OL11-004

The 'e' section (Relocation support) is added when the employee is moving from another city (cross_city_move is true), regardless of whether they have requested relocation support (support_requested). This is observed in both cases where cross_city_move is true, even when support_requested is false in one case. The addition of 'e' is directly tied to the cross_city_move fact, as evidenced by the two distinct scenarios where this condition holds, leading to the inclusion of 'e' in the draft.

## OL11-005

The L1 skill for this bucket involves selecting the 'Remote access' (f) section when the employee usually works remotely (normally_remote: true), regardless of other factors. In all three cases, 'f' was added, indicating it is consistently required. The section is also added in scenarios where the employee is moving from another city (cross_city_move: true) or has requested relocation support (support_requested: true). However, the policy emphasizes that section applicability depends on the fixed policy, not just the names of the options. The required sections are determined by the observed patterns in the case outcomes, where 'f' is always included, and other sections like 'a' (Appointment), 'b' (Onboarding contact), 'e' (Relocation support), and 'c' (Training schedule) are added based on specific facts such as cross_city_move, cohort_training, and support_requested. The final selection includes 'f' as a mandatory section due to its consistent inclusion in all cases, even when other factors may not directly align with its name.

## OL11-006

The section 'x' (Referral award) is added when the employee is moving from another city and has not requested relocation support, as evidenced by both cases (R03 and R04). In R03, where the employee works remotely and does not receive company equipment, 'x' was added to the draft. In R04, where the employee works on-site and receives company equipment, 'x' was also added. However, the task failed due to incomplete sections (e.g., R03 included 'y' but failed, R04 included 'x' but lacked other required sections). The policy allows 'x' to apply based on the 'cross_city_move' and 'support_requested' facts, but its inclusion depends on other contextual factors not fully captured by the facts alone.

## OL11-007

The required section ID is 'y' (Anniversary benefit) when the employee has requested relocation support (support_requested = true). This is evidenced by two cases where 'y' was added in both scenarios, despite varying other factors like company_equipment and normally_remote. The policy indicates that 'y' is included when support is requested, even if other conditions differ, as shown in the case outcomes where 'y' was added in both cases with 'support_requested' set to true. Other sections like 'e' (Relocation support) are also added in these cases, but the task specifically requires selecting 'y' based on the 'support_requested' fact.

## OL11-008

The required section IDs for the onboarding work order are determined by the employee's specific circumstances. The 'Appointment' (a) is always added as it is a mandatory initial step. 'Relocation support' (e) is added when the employee has requested relocation support. 'Referral award' (x) and 'Anniversary benefit' (y) are added based on additional factors not directly tied to the five specified facts. The 'Training schedule' (c) and 'Equipment handover' (d) are conditionally added based on cohort training attendance and company equipment issuance, respectively. However, the policy indicates that these sections are not always required and depend on specific conditions, which are not explicitly defined in the provided facts. Thus, the core required sections are a, e, x, and y, with other sections added based on the employee's unique situation.

## OL11-009

The required section IDs for the onboarding work order are determined by the employee's specific circumstances. Onboarding contact (b) is always required. Additional sections are selected based on the following facts: if the employee is moving from another city (cross_city_move: true), relocation support (e) is included if they requested it (support_requested: true). If they usually work remotely (normally_remote: true), remote access (f) is added. Company equipment (company_equipment: true) triggers equipment handover (d). Cohort training (cohort_training: true) requires training schedule (c). Anniversary benefit (y) is included in some cases. The exact sections depend on the combination of these facts, as evidenced by successful submissions in the case outcomes.

## OL11-010

The required section ID for onboarding is 'c' (Training schedule) when the employee is moving from another city (cross_city_move: true) and has requested relocation support (support_requested: true). This is confirmed across multiple cases where 'c' was added during the onboarding process. Other sections like 'e' (Relocation support) and 'f' (Remote access) may also be relevant based on additional facts, but 'c' is consistently required in scenarios involving cross-city moves and relocation requests. The selection of 'c' aligns with the policy that sections are determined by the facts, not just the names of the options.

## OL11-011

The required sections are determined by the following conditions: 'Appointment' (a) is always added. 'Equipment handover' (d) is always added when company_equipment is false. 'Anniversary benefit' (y) is always added. 'Relocation support' (e) is added when support_requested is true. 'Onboarding contact' (b) is added when support_requested is true. 'Remote access' (f) is added when cross_city_move is true. These selections align with the observed case outcomes, where 'a', 'd', and 'y' are consistently included, while 'e' and 'b' are added based on support_requested, and 'f' based on cross_city_move.

## OL11-012

The required section ID for onboarding work orders is 'e' (Relocation support) when the employee has requested relocation support (support_requested is true). This is determined by the policy that section 'e' applies based on the employee's request for relocation support. In cases where support_requested is false, 'e' is not required. The catalog entry for 'e' aligns with the fact that relocation support is directly tied to the employee's request, making it the sole condition for inclusion. Other sections like 'a' (Appointment), 'b' (Onboarding contact), 'd' (Equipment handover), 'f' (Remote access), 'x' (Referral award), and 'y' (Anniversary benefit) are added based on other criteria, but 'e' is specifically tied to the relocation support request.

## OL11-013

The required section IDs are 'a' (Appointment), 'f' (Remote access), and 'y' (Anniversary benefit) when the employee is moving from another city (cross_city_move is true). These sections are added based on the cross_city_move fact and the initial request for onboarding. Additionally, 'a' is always included as it relates to the welcome letter preparation. The 'f' section is required when cross_city_move is true, while 'y' is added in successful cases despite not being explicitly tied to the facts. 'a' is universally required as it corresponds to the onboarding process described in the initial request.

## OL11-014

The required section ID for the onboarding work order is 'x' (Referral award) when the employee has requested relocation support (support_requested is true). This is supported by multiple case outcomes where 'x' was added in scenarios involving relocation support requests. The policy indicates that section applicability is based on factual conditions, not just names, and 'x' consistently appears in cases where support is requested, aligning with the provided evidence.

## OL11-015

The required section for the onboarding work order is 'y' (Anniversary benefit). This section is consistently added in successful submissions across multiple cases, regardless of specific employee details. The policy indicates that section names do not necessarily dictate requirements, but the data shows 'y' is always included in the draft when the task is completed successfully. This is observed in 9 out of 14 cases where the submission was successful, and 'y' was present in the final draft. The decision is based on the consistent inclusion of 'y' in successful outcomes, aligning with the task's requirement to select exactly one section ID per turn.

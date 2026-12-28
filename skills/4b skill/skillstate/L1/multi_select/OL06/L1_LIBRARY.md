# L1 Skill Library

## OL06-001

The required section ID is 'b' (Onboarding contact) in all cases, as it is consistently added during the initial steps. Additional sections are added based on specific facts: 'c' (Training schedule) when cohort_training is true, 'e' (Relocation support) when cross_city_move is true and support_requested is true, 'f' (Remote access) when normally_remote is true, and 'd' (Equipment handover) when company_equipment is true. However, the policy indicates that section selection depends on the facts, and the names of the options do not strictly dictate requirement. The submission includes 'a' (Appointment) and other sections (x, y) in all cases, but these are not directly tied to the facts provided in the initial request. The required sections are determined by the interplay of the five facts, with 'b' being a universal requirement.

## OL06-002

The required section IDs for the onboarding work order are determined by the following facts: cohort_training (true) → 'c' (Training schedule), company_equipment (true) → 'd' (Equipment handover), support_requested (true) → 'e' (Relocation support), and normally_remote (true) → 'f' (Remote access). These sections are added based on the explicit facts provided in the work order, regardless of case outcomes. The final draft includes 'c', 'd', 'e', and 'f' when their respective facts are true, ensuring alignment with the company's fixed policy.

## OL06-003

The required section IDs for the onboarding work order are determined by the provided facts. 'd' (Equipment handover) is always required when company_equipment is true. 'f' (Remote access) is required when normally_remote is true. 'c' (Training schedule) is required when cohort_training is true. 'e' (Relocation support) is required when support_requested is true. 'a' and 'b' are not directly linked to the facts but are included in case outcomes, though their necessity is not explicitly dictated by the facts. The correct sections are 'd', 'f', and 'c' based on the facts provided in the work order.

## OL06-004

The section 'e' (Relocation support) is required when the employee has requested relocation support (support_requested = true). Sections 'a' (Appointment) and 'c' (Training schedule) are added when cohort_training is true. Section 'd' (Equipment handover) is added when cross_city_move is true and company_equipment is true. The policy indicates that 'e' is added based on the support_requested fact, while other sections depend on specific combinations of the five facts. In both cases, 'e' was added when support_requested was true, and 'a'/'c' were added due to cohort_training. The submission of additional sections (f, x, y) did not affect the required selection, which was determined by the five facts.

## OL06-005

The required section IDs are determined by the employee's attributes. When 'normally_remote' is true, 'f' (Remote access) is added. When 'support_requested' is true, 'e' (Relocation support) is included. In case 'cross_city_move' is true and 'company_equipment' is true, 'd' (Equipment handover) is required. However, in both cases, 'f' was added due to 'normally_remote' being true, and 'e' was not included despite 'support_requested' being true, indicating that the policy may not strictly require 'e' even when requested. The final draft includes 'f' and other sections like 'x' and 'y' based on additional factors not directly tied to the facts.

## OL06-006

The Referral award (x) is added when the employee has requested relocation support (support_requested is true). This is determined by the fact that in cases where support_requested is true, the section x is included in the draft, while in cases where support_requested is false, x is not required. However, the submission failed in both cases, indicating that additional sections may be necessary for task completion, but the primary condition for x is the presence of support_requested.

## OL06-007

The required section IDs for the onboarding work order are determined by the facts provided in the work order. Based on the two cases, 'y' (Referral award) is consistently added in both scenarios, even though the policy does not explicitly link it to the facts. The sections 'a' (Appointment), 'b' (Onboarding contact), 'c' (Training schedule), 'e' (Relocation support), 'f' (Remote access), 'x' (Referral award), and 'y' (Referral award) are added in both cases. However, the task_success is false, indicating that the required sections may not align with the policy's fixed rules. The correct sections are 'a', 'b', 'c', 'e', 'f', 'x', and 'y' based on the evidence from the cases, despite the policy's ambiguity.

## OL06-008

The required sections for the onboarding work order are determined by the employee's specific circumstances. Section 'a' (Appointment) is always added. Section 'c' (Training schedule) is added if the employee attends cohort training. Section 'd' (Equipment handover) is added if company equipment is issued. Section 'e' (Relocation support) is added if the employee is moving from another city or has requested relocation support. Section 'f' (Remote access) is added if the employee usually works remotely. Other sections like 'x' and 'y' are not required based on the provided facts and are not included in the final selection.

## OL06-009

The required section IDs are a (Appointment), b (Onboarding contact), c (Training schedule), d (Equipment handover), x (Referral award), and y (Anniversary benefit). These sections are selected based on the initial request to prepare a welcome letter for new employees, which consistently includes these sections in successful task completions across multiple cases. While factors like cross-city moves or relocation support (e) are mentioned in some requests, the policy indicates that section selection is not strictly tied to specific facts but to the overall onboarding process. The inclusion of a, b, c, d, x, and y aligns with the observed patterns in successful submissions, ensuring comprehensive onboarding coverage.

## OL06-010

The required section ID for onboarding work orders is 'c' (Training schedule) when the employee is moving from another city (cross_city_move: true). This is based on the consistent addition of 'c' in all cases where cross_city_move is true, regardless of other factors like support_requested or cohort_training. The policy indicates that the option's name does not necessarily dictate requirement, but the evidence from the cases shows 'c' is always added when cross_city_move is true. Other sections like 'e' (Relocation support) are added when support_requested is true, and 'd' (Equipment handover) when company_equipment is true, but the primary required section for cross_city_move is 'c'.

## OL06-011

The required section for the onboarding work order is 'd' (Equipment handover) when the company issues equipment (company_equipment is true). This is evidenced by multiple cases where 'd' was added to the draft when company_equipment was true. Other sections like 'e' (Relocation support) are added when relocation support is requested (support_requested is true) and the employee is moving from another city (cross_city_move is true). 'f' (Remote access) is added when the employee usually works remotely (normally_remote is true). 'c' (Training schedule) is added when cohort training is required (cohort_training is true). 'a' (Appointment) is always included in the draft, as it is consistently added in all cases. The selection of these sections is based on the provided facts and the observed patterns in the case outcomes.

## OL06-012

The section 'e' (Relocation support) is required when the employee is moving from another city (cross_city_move is true) or when they usually work remotely (normally_remote is true). This is determined by analyzing the cases where 'e' was added, which consistently aligned with either cross_city_move being true or normally_remote being true. The policy does not strictly require 'e' based on the name alone, but the evidence shows that these two conditions are the primary factors for including 'e' in the onboarding work order.

## OL06-013

The required section for the onboarding work order is 'f' (Remote access). This section is added when the employee usually works remotely (normally_remote is true) and company equipment is issued (company_equipment is true). Despite some cases where 'f' is added under different conditions, the consistent pattern across the provided cases indicates that 'f' is required when the employee's usual work mode is remote and company equipment is provided. This aligns with the policy that section applicability is determined by the facts, not just the section's name.

## OL06-014

The required section IDs for the onboarding work order are determined by the employee's specific circumstances. 'x' (Referral award) is consistently added in successful submissions, indicating it may be required when relocation support is requested. 'e' (Relocation support) is included when the employee is moving from another city or has requested relocation support. 'c' (Training schedule) is added when cohort training is required. 'd' (Equipment handover) is included when company equipment is issued. 'f' (Remote access) is added when the employee usually works remotely. 'a' (Appointment) is always included, possibly as a mandatory onboarding step. These sections are selected based on the observed patterns in the case outcomes, reflecting the company's fixed policy.

## OL06-015

The required section for the onboarding work order is 'y' (Referral award). This section is added in all cases where the employee has requested relocation support (support_requested: true), as evidenced by multiple case outcomes where 'y' was included in the draft after the request. Despite some cases where support was not requested, 'y' was still added and resulted in successful task completion, indicating that 'y' is consistently required based on the policy and data provided. The section is always included in the draft, regardless of the specific employee details, as per the observed patterns across all 14 members.

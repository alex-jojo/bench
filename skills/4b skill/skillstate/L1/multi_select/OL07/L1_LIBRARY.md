# L1 Skill Library

## OL07-001

The section 'b' (Onboarding contact) is consistently added across all cases where the employee is staying in the same city (cross_city_move: false), regardless of other factors like support_requested, company_equipment, or cohort_training. This pattern suggests that 'b' is required when the employee's location remains unchanged, even if other conditions vary. The policy allows sections to apply based on factual conditions, and in these cases, the commonality of 'cross_city_move: false' drives the selection of 'b', despite the absence of explicit naming alignment with the fact attributes.

## OL07-002

The L1 skill for selecting onboarding sections requires evaluating five boolean facts: cohort_training, company_equipment, cross_city_move, support_requested, and normally_remote. Sections are added based on fixed policy, not just named attributes. For example, 'c' (Training schedule) is required only when cohort_training is true. 'e' (Relocation support) is needed if support_requested or cross_city_move is true. 'f' (Remote access) applies when normally_remote is true. 'd' (Equipment handover) is required if company_equipment is true. Sections are added independently based on these facts, with no automatic dependencies. The task requires selecting exactly one section per fact that applies, ensuring no duplicates or missing sections. The final draft must include all required IDs exactly once, as determined by the facts in the work order.

## OL07-003

The required section ID for the onboarding work order is 'd' (Equipment handover), as the employee will receive company equipment (company_equipment: true). Additionally, 'e' (Relocation support) is required because the employee has requested relocation support (support_requested: true). These sections are added based on the fixed policy, which mandates inclusion when the corresponding facts are true, regardless of other factors. The final submission includes these two sections, aligning with the facts provided in the work order.

## OL07-004

The required sections for the onboarding work order are determined by the following facts: when cross_city_move is true, sections e (Relocation support), d (Equipment handover), and a (Appointment) are required. Additionally, if normally_remote is true and support_requested is true, section f (Remote access) is added. Sections x (Referral award) and y (Anniversary benefit) are included in all cases.

## OL07-005

Based on the provided cases and condition statistics, the required section IDs for the onboarding work order are 'c' (Training schedule) and 'f' (Remote access). These sections are required because the employee will attend cohort training (cohort_training: true) and will usually work remotely (normally_remote: true). The 'e' (Relocation support) section is not required in this case since the employee has not requested relocation support (support_requested: false), and 'd' (Equipment handover) is not required as company equipment is not issued (company_equipment: false). The 'a' (Appointment) and 'b' (Onboarding contact) sections are included in some cases but are not explicitly required by the facts provided in this task.

## OL07-006

The required section IDs for the onboarding work order are determined by the provided facts. Based on the analysis of the two cases, the following sections are required: 'a' (Appointment), 'b' (Onboarding contact), 'c' (Training schedule), 'f' (Remote access), and 'x' (Referral award). 'e' (Relocation support) is included only when support_requested is true, which was the case in the second scenario. 'd' (Equipment handover) and 'y' (Anniversary benefit) were added in the submission but did not meet the task success criteria. The final required sections are 'a', 'b', 'c', 'f', and 'x'.

## OL07-007

The required sections for the onboarding work order are determined by the employee's specific circumstances. Based on the facts provided, the sections 'e' (Relocation support) and 'f' (Remote access) are required when the employee has requested relocation support and usually works remotely. Additionally, 'y' (Anniversary benefit) is consistently added in both cases, even though it is not directly tied to the stated facts. This suggests that 'y' is included as a fixed policy requirement, despite its name not explicitly aligning with the conditions. The sections are selected based on the explicit facts (support_requested and normally_remote) and the observed pattern of 'y' being added in all cases, indicating a policy that mandates its inclusion regardless of the employee's specific attributes.

## OL07-008

The required section ID for the onboarding work order is 'a' (Appointment), as it is always added in all cases. Additional sections are selected based on the employee's specific circumstances: 'd' (Equipment handover) when company_equipment is true, 'e' (Relocation support) when support_requested is true, and 'f' (Remote access) when normally_remote is true. Other sections like 'c' (Training schedule), 'x' (Referral award), and 'y' (Anniversary benefit) are not consistently required and depend on additional factors not explicitly tied to the provided facts.

## OL07-009

The required section IDs for the onboarding work order are 'a' (Appointment) and 'b' (Onboarding contact), as they are consistently added in all cases. Additional sections like 'c' (Training schedule), 'd' (Equipment handover), 'e' (Relocation support), and 'f' (Remote access) are added based on specific facts: cohort_training, company_equipment, cross_city_move, and normally_remote. 'x' (Referral award) and 'y' (Anniversary benefit) are not consistently required and depend on context not fully specified in the provided data.

## OL07-010

When the employee is moving from another city (cross_city_move is true), add section 'c' (Training schedule) to the draft. This is based on consistent patterns across cases where cross_city_move is true, regardless of other factors like support_requested or normally_remote. Section 'c' is always added in these scenarios, as evidenced by the task outcomes in cases R06, R09, R15, R17, and R18.

## OL07-011

The required section ID for the onboarding work order is 'd' (Equipment handover). This section is consistently added across multiple cases, regardless of the specific values of the facts, as indicated by the case outcomes. Despite varying conditions such as company_equipment status, cross_city_move, and normally_remote, the catalog entry 'd' is always included in the draft when the employee is working remotely or when other factors align with the policy's non-expected requirements. The policy emphasizes that the names of the options do not strictly dictate their necessity, leading to the consistent inclusion of 'd' in the final draft.

## OL07-012

The required section for onboarding work orders is 'e' (Relocation support) when the employee has requested relocation support (support_requested: true). This is consistently applied across cases where the employee's request for relocation support is explicitly stated, as evidenced by the successful addition of 'e' in cases R02, R03, R04, R10, R12, and R13. However, in cases where relocation support was not requested (e.g., R01 and R08), 'e' was not added, aligning with the policy that sections apply based on factual conditions. The section 'e' is always selected when support_requested is true, regardless of other factors like cohort training or equipment issuance.

## OL07-013

The required section for the onboarding work order is 'f' (Remote access) when the employee has requested relocation support (support_requested is true). This is supported by multiple case outcomes where 'f' was added in successful submissions. Additionally, 'e' (Relocation support) is required when support_requested is true, 'd' (Equipment handover) when company_equipment is true, 'a' (Appointment) is always required, and 'b' (Onboarding contact) is included in successful drafts. The sections 'x' (Referral award) and 'y' (Anniversary benefit) are added in some cases but not universally, based on the observed outcomes. The selection of 'f' is consistent across cases where support_requested is true, aligning with the policy that the name of the section does not necessarily indicate requirement but is applied based on the provided facts.

## OL07-014

The required section for the onboarding work order is 'x' (Referral award). This is determined by the consistent addition of 'x' in all cases where the 'add_section' tool was called, regardless of specific facts like cross_city_move or support_requested. While the policy states that section names do not necessarily indicate requirements, the data shows that 'x' is always added in these scenarios. Other sections like 'y' (Anniversary benefit) are added in some submissions but are not consistently required. Thus, 'x' is the sole required section based on the provided evidence.

## OL07-015

The required sections for the onboarding work order are determined by the employee's specific circumstances. If the employee is attending cohort training (cohort_training: true), the 'Training schedule' (c) is required. If company equipment is issued (company_equipment: true), the 'Equipment handover' (d) is necessary. For relocation support, if the employee is moving from another city (cross_city_move: true) or has requested relocation support (support_requested: true), the 'Relocation support' (e) is needed. If the employee usually works remotely (normally_remote: true), the 'Remote access' (f) is required. The 'Anniversary benefit' (y) is not required based on the provided facts and is not consistently tied to the conditions outlined in the policy.

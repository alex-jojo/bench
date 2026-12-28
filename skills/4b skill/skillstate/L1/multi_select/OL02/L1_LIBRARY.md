# L1 Skill Library

## OL02-001

The required section IDs for the onboarding work order are determined by the facts provided in the work order. Based on the analysis of the two cases, the following sections are required: 'b' (Onboarding contact) is always added as it is part of the welcome letter preparation. 'c' (Training schedule) is added when cohort_training is true. 'd' (Equipment handover) is added when company_equipment is true. 'x' (Referral award) and 'y' (Anniversary benefit) are added in both cases, though their requirement is not explicitly tied to the facts. 'e' (Relocation support) is added only when support_requested is true, and 'f' (Remote access) is added when normally_remote is true. However, in the case where normally_remote is false, 'f' is added, suggesting it may not be strictly tied to the fact. The final required sections are 'b', 'c', 'd', 'x', and 'y' based on the observed patterns in the case outcomes.

## OL02-002

The required sections for onboarding are determined by the employee's specific circumstances. 'c' (Training schedule) is always required. 'd' (Equipment handover) is added when company_equipment is true. 'e' (Relocation support) is added when support_requested is true. 'f' (Remote access) is added when normally_remote is true. 'a' (Appointment) is always included, while 'b' (Onboarding contact) and 'x' (Referral award), 'y' (Anniversary benefit) are not consistently required based on the facts provided.

## OL02-003

The required section IDs for the onboarding work order are determined by the employee's specific circumstances. The 'd' (Equipment handover) section is always required when cohort training is true, as seen in all three cases. 'a' (Appointment), 'f' (Remote access), 'x' (Referral award), and 'y' (Anniversary benefit) are consistently added across all cases, indicating they are universally required. 'e' (Relocation support) is added only when relocation support is requested, and 'b' (Onboarding contact) is added based on cross-city moves or support requests. However, the core required sections that apply universally are 'a', 'd', 'f', 'x', and 'y'.

## OL02-004

The section 'e' (Relocation support) is required when the employee is moving from another city (cross_city_move is true) or has requested relocation support (support_requested is true). This is evidenced by cases where 'e' was added in both scenarios: one where the employee is moving but did not request support, and another where support was requested despite not moving. The policy does not strictly require 'e' based on the option names alone, but the evidence shows that 'e' is added when either of these conditions is met.

## OL02-005

The required section is 'f' (Remote access) when the employee is moving from another city (cross_city_move is true). This is based on the observed cases where 'f' was added in both scenarios with cross_city_move set to true, regardless of other factors like support_requested or company_equipment. The policy indicates that section names do not necessarily dictate requirements, but the consistent addition of 'f' in these cases suggests it is required when cross_city_move is true. Other sections like 'a' (Appointment) are added in both cases, but the task focuses on the specific condition of cross_city_move, making 'f' the primary required section in this context.

## OL02-006

The required section IDs are a, x, and y. These are consistently added in both cases, reflecting the onboarding process for employees who are staying in the same city, usually work remotely, and have not requested relocation support. The sections 'a' (Appointment), 'x' (Referral award), and 'y' (Anniversary benefit) are included based on the observed patterns in the cases.

## OL02-007

The 'y' section (Referral award) was added in both cases (R01 and R08) despite the submission failing. In R01, the employee is moving (cross_city_move: true) and not receiving company equipment (company_equipment: false), while in R08, the employee is staying in the same city (cross_city_move: false) but receiving company equipment (company_equipment: true). The 'y' section was included in the draft for both cases, with the draft containing ['a', 'e', 'f', 'x', 'y'] after addition. However, the submission resulted in task_success: false, indicating the required sections may not align with the policy's fixed criteria, even though 'y' was added based on the observed conditions.

## OL02-008

The required section IDs for onboarding are determined by the employee's specific circumstances. 'a' (Appointment) is always required. 'e' (Relocation support) is added when the employee is moving from another city (cross_city_move: true) or has requested relocation support (support_requested: true). 'f' (Remote access) is required if the employee usually works remotely (normally_remote: true). 'd' (Equipment handover) is needed if company equipment is issued (company_equipment: true). 'c' (Training schedule) is added if cohort training is attended (cohort_training: true). 'x' (Referral award) and 'y' (Anniversary benefit) are included based on additional factors not strictly tied to the five facts, as evidenced by successful case outcomes where these sections were added in conjunction with other conditions.

## OL02-009

The required section ID is 'b' (Onboarding contact), which is always added when the employee is staying in the same city (cross_city_move is false). This is observed across all cases where the employee's initial request specifies they are staying in the same city, regardless of other factors like support_requested or normally_remote. The policy indicates that section 'b' applies based on the employee's location, and in all provided examples, it is included in the draft after 'a' (Appointment) is added. The decision is grounded in the consistent inclusion of 'b' in all valid case outcomes, even when other conditions vary.

## OL02-010

The required section for the onboarding work order is 'c' (Training schedule). This section is consistently added in all cases where the employee is not attending cohort training, regardless of other factors. While other sections like 'f' (Remote access), 'x' (Referral award), and 'y' (Anniversary benefit) are sometimes included in submissions, they are not required based on the provided facts. The key requirement is 'c' (Training schedule), which is always rewarded when added, indicating it is a mandatory section for the task.

## OL02-011

The required section IDs for the onboarding work order are **a**, **b**, and **d**. These sections are selected based on the following criteria: **a** (Appointment) is always required for onboarding processes. **b** (Onboarding contact) is necessary when the employee is staying in the same city (cross_city_move is false). **d** (Equipment handover) is required when the company does not issue equipment (company_equipment is false). Other sections like **x** and **y** are added in some cases but are not universally required and depend on additional factors not specified in the provided facts. The selection strictly adheres to the policy of using the five facts and the catalog definitions, ensuring no unnecessary or duplicate sections are included.

## OL02-012

The required sections for onboarding are determined by the employee's specific conditions. 'e' (Relocation support) is added when the employee stays in the same city and has not requested relocation support. 'f' (Remote access) is required if the employee usually works remotely. 'a' (Appointment) and 'b' (Onboarding contact) are always included. Additional sections like 'x' (Referral award) and 'y' (Anniversary benefit) are added based on case-specific outcomes, though their inclusion depends on the task's success and the employee's attributes. The policy prioritizes factual conditions over named options, ensuring sections align with the employee's needs and the company's fixed rules.

## OL02-013

The section 'f' (Remote access) is selected when the employee usually works remotely (normally_remote is true) or is moving from another city (cross_city_move is true). This pattern is observed across multiple cases where 'f' was added, aligning with the policy that section names do not strictly dictate requirements but are based on the provided facts. In cases where the employee is working remotely or moving, 'f' is consistently included in the draft, reflecting the underlying policy's prioritization of remote work and relocation scenarios.

## OL02-014

The 'x' section (Referral award) is added when the employee has requested relocation support (support_requested is true), as observed in multiple cases. However, there are exceptions where 'x' is added even when support_requested is false, such as when the employee is moving from another city (cross_city_move is true) and other conditions are met. The primary pattern is that 'x' is consistently included in scenarios where relocation support is requested, though additional factors like cross_city_move and company_equipment may also influence its inclusion. The section is always added when the employee's request for relocation support is present, aligning with the policy that options may apply based on the provided facts, not just their names.

## OL02-015

The required section IDs for the onboarding work order are determined by the employee's specific circumstances. Section 'y' (Anniversary benefit) is consistently added across multiple cases, suggesting it is a required component regardless of the employee's individual facts. Sections 'c' (Training schedule), 'd' (Equipment handover), 'e' (Relocation support), and 'f' (Remote access) are added based on the employee's cohort training status, company equipment issuance, relocation support request, and remote work status, respectively. These sections are required when the corresponding facts are true, while 'y' is added in all cases, indicating it is always required. The final selection includes 'y' and the other sections based on the employee's specific attributes.

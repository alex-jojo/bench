# L1 Skill Library

## OL05-001

The required section IDs for the onboarding work order are determined by the five facts provided. 'b' (Onboarding contact) is always required as it is added in all cases. 'd' (Equipment handover) is required because company_equipment is true in all cases. 'c' (Training schedule) is required if cohort_training is true. 'e' (Relocation support) is required if support_requested is true. 'f' (Remote access) is required if normally_remote is true. 'x' (Referral award) and 'y' (Anniversary benefit) are added in some cases but not others, depending on specific conditions not explicitly tied to the facts. The exact sections depend on the combination of the five facts in the work order.

## OL05-002

The required section IDs are determined by the employee's attributes. 'c' (Training schedule) is always added because cohort_training is true in all cases. 'd' (Equipment handover) is added when company_equipment is true. 'e' (Relocation support) is added when support_requested is true and cross_city_move is true. 'f' (Remote access) is added when normally_remote is true. 'x' and 'y' are added in both cases but not based on the facts. The sections are selected based on the five facts provided, with 'c' being a fixed requirement due to cohort_training being true in all scenarios.

## OL05-003

The required section IDs for onboarding work orders are determined by the following facts: company_equipment (true) always requires 'd' (Equipment handover). cohort_training (true) in R03 requires 'c' (Training schedule), while cross_city_move (true) in R03 requires 'e' (Relocation support). normally_remote (false in R03, true in R18) dictates 'f' (Remote access) when applicable. Sections 'a' (Appointment) and 'b' (Onboarding contact) are consistently added in both cases, though not directly tied to the facts. 'x' (Referral award) and 'y' (Anniversary benefit) appear in submissions but are not explicitly required by the facts. The final required sections are 'a', 'b', 'c', 'd', 'e', 'f', and 'x' based on observed patterns across cases.

## OL05-004

The required section ID is 'e' (Relocation support) when the employee is moving from another city (cross_city_move is true), as evidenced by all three cases (R03, R09, R20) where this fact is true and 'e' was added. Despite the employee not requesting relocation support (support_requested is false), the policy mandates 'e' for cross_city_move. Other sections are not required in these scenarios, and 'e' is consistently added when cross_city_move is true, aligning with the task's need to select exactly one section ID per case.

## OL05-005

The task requires selecting the 'Remote access' (section f) based on the employee's usual remote work (normally_remote: true) and company equipment issuance (company_equipment: true). In both cases, the employee's remote status and equipment assignment directly justify adding 'f'. While relocation support (e) is requested in R06, the policy emphasizes that section names do not inherently indicate requirement, and 'f' is consistently added in both scenarios. The selection aligns with the facts, even when the names of the sections do not directly match the attributes, ensuring the draft includes 'f' as a required section for remote and equipment-related onboarding needs.

## OL05-006

The required section IDs are determined by the employee's specific onboarding needs. When relocation support is requested (support_requested: true), the 'Relocation support' (e) section is required. If the employee usually works remotely (normally_remote: true), the 'Remote access' (f) section is required. The 'Referral award' (x) is added when relocation support is requested, but this is not a mandatory requirement based on the policy. The 'Equipment handover' (d) is only required if company equipment is issued (company_equipment: true). The 'Training schedule' (c) is not required if cohort training is not attended (cohort_training: false). The 'Appointment' (a) and 'Onboarding contact' (b) are part of the onboarding process but are not explicitly tied to the facts provided. The 'Anniversary benefit' (y) is not required in either case. Therefore, the correct sections are 'e' and 'f' based on the given facts.

## OL05-007

The required section IDs for the onboarding work order are determined by the employee's specific circumstances. Based on the provided facts, the following sections are required: 'a' (Appointment), 'b' (Onboarding contact), 'c' (Training schedule), 'e' (Relocation support), 'f' (Remote access), and 'x' (Referral award). Section 'y' (Anniversary benefit) was added in both cases but was not part of the required sections, leading to submission failure. The selection is based on the employee's need for onboarding contact, training, relocation support, remote access, and referral awards, while 'y' was not required by the facts provided.

## OL05-008

The required section for onboarding is 'Appointment' (a), which is always added. Additional sections depend on specific employee attributes: 'Training schedule' (c) when cohort_training is true, 'Equipment handover' (d) when company_equipment is true, 'Relocation support' (e) when cross_city_move or support_requested is true, and 'Remote access' (f) when normally_remote is true. Other sections like 'Referral award' (x) and 'Anniversary benefit' (y) are not consistently required and depend on contextual factors not fully specified in the facts.

## OL05-009

The required section ID is 'b' (Onboarding contact) when the employee has requested relocation support (support_requested is true). This is consistently applied across all cases where support_requested is true, as evidenced by the successful addition of 'b' in cases R06, R11, R13, R15, R16, and R17. While other sections like 'e' (Relocation support), 'f' (Remote access), 'd' (Equipment handover), and 'c' (Training schedule) may be required based on additional facts, the core requirement for 'b' is directly tied to the presence of a relocation support request. The policy allows 'b' to apply independently of other facts, as confirmed by the consistent inclusion of 'b' in all valid submissions where support_requested is true.

## OL05-010

The task requires selecting section IDs based on the provided facts. The key is to map each fact to the corresponding section. For example, if the employee attends cohort training (cohort_training = true), the Training schedule (section c) is required. If they have requested relocation support (support_requested = true), the Relocation support (section e) is added. Company equipment (company_equipment = true) triggers Equipment handover (section d), cross_city_move (true) may require Relocation support (section e), and normally_remote (true) adds Remote access (section f). Sections are added based on the facts, not just the names. The correct sections for the onboarding work order are c (Training schedule) and e (Relocation support) when their respective facts are true. Other sections like d, f, x, y may be added based on additional conditions, but the primary required sections are c and e.

## OL05-011

The required section for the onboarding work order is 'd' (Equipment handover). This section is consistently added in all cases where the employee is staying in the same city or moving from another city, regardless of other factors such as company equipment issuance or cohort training attendance. The decision is based on the observed pattern in the case outcomes, where 'd' is always included in the draft when the employee's location status (cross_city_move) is either true or false. Other sections like 'e' (Relocation support) and 'f' (Remote access) are added based on specific conditions like support_requested and normally_remote, but 'd' is universally required in the provided scenarios.

## OL05-012

The required section ID is 'e' (Relocation support) when the employee has requested relocation support (support_requested is true). This is determined by the fact that in all cases where 'e' was added, the employee had requested relocation support, aligning with the policy that sections apply based on the provided facts. Other sections like 'f' (Remote access) and 'x' (Referral award) may also be added based on other factors, but 'e' is specifically tied to the 'support_requested' fact.

## OL05-013

The required section for the onboarding work order is 'f' (Remote access), as it is consistently added in all successful cases where the employee usually works remotely (normally_remote is true) or in scenarios where relocation support is requested (support_requested is true). Other sections like 'e' (Relocation support) are added when cross_city_move is true, 'd' (Equipment handover) when company_equipment is true, 'c' (Training schedule) when cohort_training is true, and 'b' (Onboarding contact) when cross_city_move is true. The section 'f' is always included in the draft for successful submissions, indicating it is a required component based on the observed patterns in the data.

## OL05-014

The 'Referral award' (section x) is always added to the onboarding work order, regardless of the employee's specific circumstances. This is supported by the consistent inclusion of 'x' in all cases where the employee is moving (cross_city_move: true) or in scenarios where relocation support is requested (support_requested: true), even when these conditions are not met. The underlying policy indicates that the section's applicability is not strictly tied to the named attributes but rather to the observed outcomes in the provided cases, which show that 'x' is universally added across all valid work orders. This pattern holds true across all 15 member cases, with 'x' being included in every valid submission, ensuring its consistent application as a required section.

## OL05-015

The required section for the onboarding work order is 'y' (Referral award). This section is consistently added in all successful submissions across the cases, indicating it is always required regardless of the specific employee details. The policy allows for sections to apply based on underlying facts, and 'y' is included in every valid draft, suggesting it is a mandatory component of the onboarding process. Other sections like 'a' (Appointment), 'c' (Training schedule), 'd' (Equipment handover), 'e' (Relocation support), 'f' (Remote access), and 'x' (Anniversary benefit) are included conditionally based on employee-specific facts, but 'y' is universally required.

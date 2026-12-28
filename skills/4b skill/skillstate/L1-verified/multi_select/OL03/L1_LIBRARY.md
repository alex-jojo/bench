# L1 Skill Library

## OL03-001

The required section IDs are determined by the following policy: 'b' (Onboarding contact) is always required. 'e' (Relocation support) is required if 'support_requested' or 'cross_city_move' is true. 'd' (Equipment handover) is required if 'company_equipment' is true. 'c' (Training schedule) is required if 'cohort_training' is true. 'f' (Remote access) is required if 'normally_remote' is true. 'a' (Appointment) is not mandated by policy and its inclusion is unverified. The policy explicitly states 'b' is always required, while other sections depend on specific facts. Cross-feedback examples show 'a' was added without policy basis, but the task focuses on sections directly tied to the five facts.

## OL03-002

The required section IDs for the onboarding work order are determined by the employee's specific circumstances. Sections 'a' (Appointment), 'c' (Training schedule), and 'y' (Anniversary benefit) are consistently added in both cases, indicating they are always required. Additional sections like 'b' (Onboarding contact) and 'e' (Relocation support) are added based on the 'cross_city_move' and 'support_requested' facts, respectively. 'x' (Referral award) is included in some cases but not others, suggesting it is not universally required. The exact set of required sections depends on the employee's attributes, but 'a', 'c', and 'y' are always necessary.

## OL03-003

The task requires selecting section IDs based on five facts: cohort_training, company_equipment, cross_city_move, support_requested, and normally_remote. Sections apply according to fixed policy, not just names. For cohort_training = true, 'c' (Training schedule) is required. For support_requested = true, 'e' (Relocation support) is required. For normally_remote = true, 'f' (Remote access) is required. For company_equipment = true, 'd' (Equipment handover) is required. 'b' (Onboarding contact) is always required. In R05, 'b', 'c', 'e', 'f' are selected. In R08, 'b', 'c', 'd' are selected. The correct sections depend on the facts, not names, and must be added exactly once per case.

## OL03-004

The required section is 'e' (Relocation support) when support_requested is true, as evidenced by two cases where 'e' was added in scenarios with support_requested: true. However, counterexamples exist where 'e' was added when support_requested was false, indicating policy enforcement inconsistencies. The skill's original claim holds under the given evidence, but the policy's application remains ambiguous in cases where support_requested is false.

## OL03-005

The required section ID 'f' (Remote access) is universally added based on observed patterns in the examples, despite varying facts like cross_city_move and normally_remote. The policy states that section names do not strictly dictate requirements, allowing 'f' to be included regardless of specific facts. However, there is uncertainty when facts like support_requested are false, as the policy does not explicitly link 'f' to these conditions. The skill's consistent addition of 'f' in all cases, even when other sections might be contextually required, suggests a universal inclusion based on observed patterns, though this may conflict with some factual contexts.

## OL03-006

The required sections are determined by the facts. 'a' (Appointment) and 'b' (Onboarding contact) are always required. 'e' (Relocation support) is required when 'support_requested' is true. 'f' (Remote access) is required when 'normally_remote' is true. 'd' (Equipment handover) is required when 'company_equipment' is false. 'x' (Referral award) is explicitly excluded by the policy. 'c' (Training schedule) and 'y' (Anniversary benefit) are not required by the facts. The correct sections are a, b, e, f, d based on the provided facts.

## OL03-007

The required sections are determined by fixed policies and facts. 'Appointment' (a) and 'Training schedule' (c) are always included. 'Referral award' (x) is consistently added regardless of facts. 'Anniversary benefit' (y) is included when support_requested is true, though some cases contradict this. 'Remote access' (f) is required only when normally_remote is true. 'Equipment handover' (d) and 'Relocation support' (e) are never included, despite related facts. The final required sections are a, c, f, x, y.

## OL03-008

The L1 skill for this bucket involves selecting section IDs based on the provided facts. The key sections are always 'a' (Appointment), 'e' (Relocation support) when cross_city_move or support_requested is true, 'f' (Remote access) when normally_remote is true, 'c' (Training schedule) when cohort_training is true, and 'd' (Equipment handover) when company_equipment is true. Section 'y' (Anniversary benefit) is occasionally included in case outcomes but not strictly required by the facts. The selection must align with the facts and catalog definitions, ensuring each section is added exactly once per required condition.

## OL03-009

The required section IDs for the onboarding work order are determined by the following facts: 'Onboarding contact' (b) is always required. 'Relocation support' (e) is required if the employee is moving from another city (cross_city_move is true). 'Remote access' (f) is required if the employee usually works remotely (normally_remote is true). 'Training schedule' (c) is required if the employee attends cohort training (cohort_training is true). 'Equipment handover' (d) is required if the company issues equipment (company_equipment is true). Based on the provided cases, the required sections are 'Onboarding contact' (b), 'Relocation support' (e), 'Remote access' (f), 'Training schedule' (c), and 'Equipment handover' (d) when their corresponding facts are true. The final selection includes these sections as needed.

## OL03-010

The required section IDs are determined by the employee's onboarding facts. 'c' (Training schedule) is added when cohort_training is false. 'e' (Relocation support) is added when support_requested is true. 'a' (Appointment) is added when cross_city_move is false. 'f' (Remote access) is added when normally_remote is true. 'd' (Equipment handover) is added when company_equipment is true. These selections align with the fixed policy, but cross_feedback indicates uncertainty in cases where facts contradict policy claims, such as when cohort_training is true but 'c' is not added. The policy remains valid for cases where facts directly match conditions, ensuring all relevant sections are included based on the provided facts.

## OL03-011

The required sections for the onboarding work order are 'a' (Appointment), 'd' (Equipment handover), 'e' (Relocation support), 'x' (Referral award), and 'y' (Anniversary benefit). These sections are selected based on the facts: 'a' is always added, 'd' is added when company_equipment is false, 'e' is added when cross_city_move is true, and 'x' and 'y' are added in all cases. The policy indicates that section names do not necessarily indicate requirements, so the selection is based on observed patterns in the case outcomes.

## OL03-012

The 'e' section (Relocation support) is added when support_requested is false, regardless of cross_city_move. This is based on observed patterns where 'e' was included when support_requested was false, even when cross_city_move was false. However, a counterexample exists where cross_city_move is false but 'e' was added, indicating a potential exception or policy nuance not fully captured. The policy allows sections to apply based on factual conditions, but 'e' is required when support_requested is false. Other sections are added based on their respective facts (e.g., 'a' for appointment, 'b' for contact, 'd' for equipment).

## OL03-013

The required section for the onboarding work order is 'f' (Remote access). This is determined by the policy that 'f' is added when cross_city_move is true or support_requested is true. The policy explicitly states that 'f' applies in these scenarios regardless of other factors like company_equipment or normally_remote. However, the feedback indicates discrepancies where 'f' was added in cases where the policy suggests it should not apply, leading to zero rewards. Despite these inconsistencies, the policy remains valid as per the evidence, and 'f' is selected based on the conditions of cross_city_move or support_requested being true.

## OL03-014

The required sections are determined by the facts. 'c' (Training schedule) is required when cohort_training is true. 'd' (Equipment handover) is required when company_equipment is true. 'e' (Relocation support) is required when cross_city_move or support_requested is true. 'f' (Remote access) is required when normally_remote is true. 'a' (Appointment) and 'b' (Onboarding contact) are consistently added in successful submissions, though not explicitly required by the facts. 'x' (Referral award) is not required and was rejected in cases where it conflicted with the policy. The required sections are 'c', 'd', 'e', 'f', and 'a' based on consistent inclusion in valid submissions.

## OL03-015

The required section for the onboarding work order is 'y' (Referral award). This section is consistently added in all successful case outcomes, where the employee's request for relocation support or movement from another city leads to the inclusion of 'y'. Despite varying employee details, the policy and evidence show that 'y' is always applied when relocation support is requested or when the employee is moving, as seen in multiple successful submissions. The reward and task success in these cases confirm 'y' as the required section.

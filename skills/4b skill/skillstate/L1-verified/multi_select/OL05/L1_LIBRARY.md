# L1 Skill Library

## OL05-001

The required section IDs are determined by the five facts. 'b' (Onboarding contact) is always required. 'd' (Equipment handover) is required when company_equipment is true. 'c' (Training schedule) is required if cohort_training is true. 'e' (Relocation support) is required if support_requested is true. 'f' (Remote access) is required if normally_remote is true. 'a' (Appointment) is not mandated by policy, and 'x'/'y' are not tied to the facts. The skill explicitly states 'b' is always required, but 'a' is not mandated, as shown in feedback.

## OL05-002

The required sections are determined by the five facts and the policy. 'c' (Training schedule) is always added due to the policy's fixed requirement. 'd' (Equipment handover) is added when company_equipment is true. 'e' (Relocation support) is added when both support_requested and cross_city_move are true. 'f' (Remote access) is added when normally_remote is true. 'x' and 'y' are always added regardless of facts, as per the policy. 'a' and 'b' are not explicitly required by the policy and are not added based on the provided facts. The policy's fixed rule for 'c' overrides conflicting facts, but 'd', 'e', and 'f' depend on specific attributes. 'x' and 'y' are added in all cases, even without factual basis, as per the policy.

## OL05-003

The required section IDs for onboarding work orders are determined by the following facts: company_equipment (true) always requires 'd' (Equipment handover). cohort_training (true) in R03 requires 'c' (Training schedule), while cross_city_move (true) in R03 requires 'e' (Relocation support). normally_remote (false in R03, true in R18) dictates 'f' (Remote access) when applicable. Sections 'a' (Appointment) and 'b' (Onboarding contact) are consistently added in both cases, though not directly tied to the facts. 'x' (Referral award) and 'y' (Anniversary benefit) appear in submissions but are not explicitly required by the facts. The final required sections are 'a', 'b', 'c', 'd', 'e', 'f', and 'x' based on observed patterns across cases.

## OL05-004

The required section ID is 'e' (Relocation support) when the employee is moving from another city (cross_city_move is true), as evidenced by all three cases (R03, R09, R20) where this fact is true and 'e' was added. Despite the employee not requesting relocation support (support_requested is false), the policy mandates 'e' for cross_city_move. Other sections are not required in these scenarios, and 'e' is consistently added when cross_city_move is true, aligning with the task's need to select exactly one section ID per case.

## OL05-005

The skill correctly identifies 'Remote access' (f) as required when both 'normally_remote' and 'company_equipment' are true. In the current case, both facts are true, so 'f' is justified. While 'Relocation support' (e) is requested, the policy states that section names do not inherently indicate requirement, and 'f' is consistently added in scenarios where the two facts are true. The selection aligns with the facts and policy, even when section names do not directly match attributes. Other sections like 'e' are not required based on the policy's explicit conditions for 'f'.

## OL05-006

The required sections are determined by the employee's specific onboarding needs. When relocation support is requested (support_requested: true), the 'Relocation support' (e) section is required. If the employee usually works remotely (normally_remote: true), the 'Remote access' (f) section is required. The 'Equipment handover' (d) is only required if company equipment is issued (company_equipment: true), which is false here. The 'Training schedule' (c) is not required if cohort training is not attended (cohort_training: false). The 'Referral award' (x) is optional when relocation support is requested but not explicitly mandated by policy. The 'Appointment' (a) and 'Onboarding contact' (b) are part of onboarding but not tied to the facts. The 'Anniversary benefit' (y) is not required. Thus, the mandatory sections are 'e' and 'f' based on the given facts.

## OL05-007

The required sections are determined by the employee's specific circumstances. Sections 'a' (Appointment), 'b' (Onboarding contact), 'c' (Training schedule), 'e' (Relocation support), 'f' (Remote access), and 'x' (Referral award) are required based on the facts. 'y' (Anniversary benefit) is never required, as it is explicitly excluded by the policy and contradicted by all counterexamples. 'd' (Equipment handover) is only required when company_equipment is true, and 'c' (Training schedule) is required when cohort_training is true. 'e' (Relocation support) is required when cross_city_move is true, regardless of support_requested. 'f' (Remote access) is required when normally_remote is true. 'x' (Referral award) is required when support_requested is true. 'y' is never required and leads to submission failures when added without explicit policy support.

## OL05-008

The required section for onboarding is 'Appointment' (a), which is always added. Additional sections depend on specific employee attributes: 'Training schedule' (c) when cohort_training is true, 'Equipment handover' (d) when company_equipment is true, 'Relocation support' (e) when cross_city_move or support_requested is true, and 'Remote access' (f) when normally_remote is true. Other sections like 'Referral award' (x) and 'Anniversary benefit' (y) are not consistently required and depend on contextual factors not fully specified in the facts.

## OL05-009

The required section ID is 'b' (Onboarding contact) when the employee has requested relocation support (support_requested is true). This is consistently applied across all cases where support_requested is true, as evidenced by the successful addition of 'b' in cases R06, R11, R13, R15, R16, and R17. While other sections like 'e' (Relocation support), 'f' (Remote access), 'd' (Equipment handover), and 'c' (Training schedule) may be required based on additional facts, the core requirement for 'b' is directly tied to the presence of a relocation support request. The policy allows 'b' to apply independently of other facts, as confirmed by the consistent inclusion of 'b' in all valid submissions where support_requested is true.

## OL05-010

The task requires selecting section IDs based on the provided facts. The key is to map each fact to the corresponding section. For example, if the employee attends cohort training (cohort_training = true), the Training schedule (section c) is required. If they have requested relocation support (support_requested = true), the Relocation support (section e) is added. Company equipment (company_equipment = true) triggers Equipment handover (section d), cross_city_move (true) may require Relocation support (section e), and normally_remote (true) adds Remote access (section f). Sections are added based on the facts, not just the names. The correct sections for the onboarding work order are c (Training schedule) and e (Relocation support) when their respective facts are true. Other sections like d, f, x, y may be added based on additional conditions, but the primary required sections are c and e.

## OL05-011

The required section for the onboarding work order is 'd' (Equipment handover). This section is consistently added in all cases where the employee is staying in the same city or moving from another city, regardless of other factors such as company equipment issuance or cohort training attendance. The decision is based on the observed pattern in the case outcomes, where 'd' is always included in the draft when the employee's location status (cross_city_move) is either true or false. Other sections like 'e' (Relocation support) and 'f' (Remote access) are added based on specific conditions like support_requested and normally_remote, but 'd' is universally required in the provided scenarios.

## OL05-012

The required section ID is 'e' (Relocation support) when the employee has requested relocation support (support_requested is true). This is supported by 7 consistent cases where 'e' was added only when support_requested was true. However, one counterexample exists where 'e' was added despite support_requested being false, indicating a policy exception. The policy explicitly ties 'e' to 'support_requested', but the counterexample suggests ambiguity. Other sections like 'f' (Remote access) and 'x' (Referral award) may apply based on separate factors, but 'e' is specifically tied to 'support_requested'.

## OL05-013

The required section for the onboarding work order is 'f' (Remote access), as it is consistently added in all successful cases where the employee usually works remotely (normally_remote is true) or in scenarios where relocation support is requested (support_requested is true). Other sections like 'e' (Relocation support) are added when cross_city_move is true, 'd' (Equipment handover) when company_equipment is true, 'c' (Training schedule) when cohort_training is true, and 'b' (Onboarding contact) when cross_city_move is true. The section 'f' is always included in the draft for successful submissions, indicating it is a required component based on the observed patterns in the data.

## OL05-014

The 'Referral award' (section x) is always added to the onboarding work order, regardless of the employee's specific circumstances. This is supported by the consistent inclusion of 'x' in all cases where the employee is moving (cross_city_move: true) or in scenarios where relocation support is requested (support_requested: true), even when these conditions are not met. The underlying policy indicates that the section's applicability is not strictly tied to the named attributes but rather to the observed outcomes in the provided cases, which show that 'x' is universally added across all valid work orders. This pattern holds true across all 15 member cases, with 'x' being included in every valid submission, ensuring its consistent application as a required section.

## OL05-015

The required section for the onboarding work order is 'y' (Referral award). This section is consistently added in all successful submissions across the cases, indicating it is always required regardless of the specific employee details. The policy allows for sections to apply based on underlying facts, and 'y' is included in every valid draft, suggesting it is a mandatory component of the onboarding process. Other sections like 'a' (Appointment), 'c' (Training schedule), 'd' (Equipment handover), 'e' (Relocation support), 'f' (Remote access), and 'x' (Anniversary benefit) are included conditionally based on employee-specific facts, but 'y' is universally required.

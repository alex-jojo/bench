# L1 Skill Library

## OL01-001

The required sections are 'a' (Appointment), 'b' (Onboarding contact), and 'x' (Referral award), which are universally required. 'c' (Training schedule) is required when cohort_training is true. 'f' (Remote access) is required when normally_remote is true. 'e' (Relocation support) is added only when support_requested is true. 'd' (Equipment handover) is not required if company_equipment is false. The skill's claim that 'c' and 'f' are universally required is contradicted by policy, which specifies dependencies. 'a', 'b', and 'x' are consistently required, while 'c' and 'f' depend on specific facts.

## OL01-002

The task requires selecting section IDs based on five facts: cohort_training, company_equipment, cross_city_move, support_requested, and normally_remote. Sections are added when their corresponding facts are true. 'Training schedule' (c) is added when cohort_training is true. 'Equipment handover' (d) is added when company_equipment is true. 'Relocation support' (e) is added when cross_city_move and support_requested are both true. 'Remote access' (f) may apply independently of normally_remote, but is not required here. The required sections for the Design Assistant are c (cohort_training true), d (company_equipment true), and e (cross_city_move and support_requested true).

## OL01-003

The required section ID is 'd' (Equipment handover) when the employee is moving from another city (cross_city_move is true) or when company equipment is issued (company_equipment is true). This is determined by the policy that 'd' applies based on these conditions, as evidenced by the three cases where 'd' was added in all scenarios, regardless of other factors like support_requested or normally_remote.

## OL01-004

The required section is 'e' (Relocation support) when support_requested is true. Policy explicitly links 'e' to support_requested, but the third in_bucket case (support_requested=false) incorrectly added 'e', contradicting the policy. Cross_feedback confirms this as a counterexample. The policy mandates 'e' only when support_requested is true, regardless of other facts. Other sections depend on untested factors (e.g., remote work, equipment) not explicitly required by policy. Thus, 'e' is required solely based on support_requested being true.

## OL01-005

The required sections are determined by the five facts. 'c' (Training schedule) is added when cohort_training is true. 'd' (Equipment handover) is added when company_equipment is true. 'e' (Relocation support) is added only if cross_city_move is true and support_requested is true. 'f' (Remote access) is added only when normally_remote is true. 'x' and 'y' are not required based on the facts. Sections are selected strictly based on the facts, not names or external factors, ensuring compliance with the policy that option names do not indicate requirement.

## OL01-006

The required section is 'x' (Referral award) when the employee has requested relocation support (support_requested: true). This is confirmed in both cases where 'x' was added to the draft. Other sections like 'a', 'c', 'd', 'f', 'e', or 'y' are not required based on the provided facts, as their inclusion depends on other conditions not explicitly stated in the task's policy. The policy indicates that 'x' is added when support is requested, and this aligns with the observed outcomes in both cases. The final draft includes 'x' as a required section, while other sections are added based on separate criteria not specified here.

## OL01-007

The required sections are determined by fixed policy. Section 'a' (Appointment) is always added. Section 'e' (Relocation support) is always added regardless of support_requested. Sections 'x' (Referral award) and 'y' (Anniversary benefit) are always added. Section 'c' (Training schedule) applies when cohort_training is true. Section 'f' (Remote access) applies when normally_remote is true. Section 'b' (Onboarding contact) is added only when cross_city_move is false. Section 'd' (Equipment handover) is never added despite company_equipment being true. Policy overrides contextual factors, and 'f' is strictly tied to normally_remote.

## OL01-008

The required section IDs are determined by the employee's specific circumstances. Section "a" (Appointment) is always added. Section "e" (Relocation support) is included if the employee is moving from another city (cross_city_move: true) or has requested relocation support (support_requested: true). Section "f" (Remote access) is added when the employee usually works remotely (normally_remote: true). Section "d" (Equipment handover) is required if company equipment is issued (company_equipment: true). Section "c" (Training schedule) is included if the employee attends cohort training (cohort_training: true). These selections are based on the provided facts and case outcomes, ensuring alignment with the company's policy.

## OL01-009

The required section ID is 'b' (Onboarding contact) when the employee is staying in the same city, has requested relocation support, and attends cohort training. Section 'b' is added only when all three conditions are met, as confirmed by four out of five examples. The counterexample shows that when cohort_training is false, 'b' is not added, aligning with the policy. The decision is based on observed patterns where 'b' is added exclusively when all three conditions are satisfied, and not otherwise.

## OL01-010

The 'Training schedule' (section 'c') is added when the employee is usually remote (normally_remote is true) or has requested relocation support (support_requested is true). This pattern is observed across multiple cases where 'c' was included in the draft, regardless of other factors like cohort training or company equipment. The section is consistently selected when the employee's usual work arrangement is remote or when they have explicitly requested relocation assistance, aligning with the policy's flexible application of section criteria.

## OL01-011

The required section IDs for the onboarding work order are determined by the following conditions: 'd' (Equipment handover) is always required when the employee has requested relocation support (support_requested is true). Additionally, 'f' (Remote access) is required when the employee usually works on site (normally_remote is false). These sections are selected based on the observed patterns in the case outcomes, where 'd' was consistently added in all cases with support_requested true, and 'f' was added when normally_remote was false. Other sections like 'a', 'b', 'c', 'x', and 'y' were included in specific cases but not universally required, as their inclusion depends on additional factors not explicitly tied to the five primary facts provided.

## OL01-012

The section 'e' (Relocation support) is added when the employee has requested relocation support (support_requested is true). The section 'f' (Remote access) is added when the employee usually works remotely (normally_remote is true). However, the policy may require additional conditions based on cross-city moves (cross_city_move) and equipment issuance (company_equipment), as evidenced by counterexamples where 'e' was rejected despite support_requested being true. The skill is primarily based on the given facts, but the cross-feedback indicates that exceptions or additional factors may influence the decision.

## OL01-013

The required section is 'f' (Remote access) when normally_remote is true or support_requested is true. This is based on the policy that 'f' is added if either of these conditions are met, even when other factors like company_equipment or cross_city_move vary. In the analyzed cases, 'f' was consistently added when either condition was true, aligning with the observed patterns. However, one counterexample exists where both conditions were true but 'f' was rejected, suggesting potential untested exceptions. Despite this, the policy explicitly links 'f' to these two facts, and the majority of cases support this rule. Therefore, 'f' is the required section when either normally_remote or support_requested is true.

## OL01-014

The required section 'x' (Referral award) is added when cross_city_move and support_requested meet specific conditions: if moving (true) and no support requested (false), or staying (false) and support requested (true). This is explicitly stated in the policy, but some examples show contradictions where 'x' was not added despite meeting these conditions, indicating potential policy inconsistencies. Despite this, the primary rule remains that 'x' applies when relocation status and movement conditions align with the policy's criteria, regardless of other attributes like normally_remote or company_equipment.

## OL01-015

The required section ID is 'y' (Anniversary benefit) when either the employee has requested relocation support (support_requested is true) or they are moving from another city (cross_city_move is true). This is based on the observed pattern in multiple cases where 'y' was added in scenarios involving relocation support requests or cross-city moves, regardless of other factors like normally_remote or company_equipment.

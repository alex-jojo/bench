# L1 Skill Library

## OL04-001

In the onboarding process, sections are required based on specific facts: 'c' (Training schedule) is required when cohort_training is true, 'd' (Equipment handover) when company_equipment is true, and 'f' (Remote access) when normally_remote is true. Section 'e' (Relocation support) is required only when cross_city_move is true. Section 'b' (Onboarding contact) is not consistently required and should be excluded unless explicitly stated. The initial request specifies cohort_training, company_equipment, and normally_remote as true, triggering 'c', 'd', and 'f'. Since cross_city_move is false, 'e' is not required. 'b' is not required based on the policy and historical counterexamples. The required sections are 'c', 'd', and 'f'.

## OL04-002

In the observed bucket, adding 'c' (Training schedule) was rewarded 0 in both cases, indicating it's not required. The correct sections depend on specific facts: cross_city_move and support_requested trigger 'e' (Relocation support), normally_remote and company_equipment require 'f' (Remote access) and 'd' (Equipment handover). 'a' (Appointment) and 'b' (Onboarding contact) are always required. 'c' is excluded when cohort_training is false. The draft must include 'a', 'b', 'e', 'f', 'd' based on the facts, avoiding arbitrary sections like 'x' or 'y'.

## OL04-003

The L1 skill involves selecting sections based on specific employee attributes. When an employee is moving from another city (cross_city_move=true) and the company provides equipment (company_equipment=true), the 'Equipment handover' (d) section is added. If relocation support is requested (support_requested=true), the 'Relocation support' (e) section is included. However, in both cases, the task failed due to incorrect section selection, indicating that additional criteria or dependencies exist. The 'Onboarding contact' (b) and 'Appointment' (a) sections are consistently added, but other sections like 'Remote access' (f) or 'Anniversary benefit' (y) were included unnecessarily, leading to task failure. The policy requires careful alignment of section IDs with the five facts, ensuring no extraneous sections are added while covering all necessary ones based on the employee's specific circumstances.

## OL04-004

The correct rule for selecting sections is as follows: 'a' (Appointment) is always required. 'c' (Training schedule) is required when cohort_training = true. 'd' (Equipment handover) is required when company_equipment = true. 'f' (Remote access) is required when normally_remote = true. 'e' (Relocation support) is required only when cross_city_move = true, regardless of support_requested. The initial claim that 'e' required both support_requested and cross_city_move was incorrect, as counterexamples show 'e' was added when support_requested = false but cross_city_move = true. The reward system validated 'e' additions when cross_city_move = true, confirming this condition. Other sections depend strictly on their respective facts without relying on unrelated attributes.

## OL04-005

The required sections are 'a' (Appointment) and 'b' (Onboarding contact) always. 'c' (Training schedule) is required if cohort_training is true. 'd' (Equipment handover) is required if company_equipment is true. 'e' (Relocation support) is required if support_requested is true. 'f' (Remote access) is not tied to normally_remote, but its inclusion in examples contradicts the policy, indicating it may depend on other factors not explicitly stated. The three failed examples suggest 'f' alone is insufficient, requiring additional sections based on specific facts.

## OL04-006

The 'x' section (Referral award) is not required under the observed conditions. Adding 'x' does not correlate with task success, as evidenced by cases where it was added but task_success remained false. The policy lacks explicit conditions for 'x', and rewards for its addition do not indicate necessity. No testable claim about 'x' requirement exists, leaving its applicability uncertain.

## OL04-007

The L1 skill involves selecting onboarding sections based on employee attributes. In both cases, the draft initially included 'a' (Appointment), 'c' (Training schedule), 'd' (Equipment handover), and 'x' (Referral award). The 'e' (Relocation support) or 'f' (Remote access) sections were added based on the 'company_equipment' fact. The 'y' (Anniversary benefit) section was added in both cases but did not contribute to task success, indicating it is not required. The correct sections depend on the 'company_equipment' and 'normally_remote' facts, with 'e' or 'f' being conditionally required. The 'y' section was unnecessarily added, leading to failed submissions, highlighting the need to avoid including non-essential sections.

## OL04-008

The L1 skill for this bucket involves adding the 'Appointment' section (ID 'a') as the initial required section for all onboarding work orders. Subsequent sections depend on specific facts: 'Relocation support' (e) is added if the employee requests relocation support and is moving from another city; 'Onboarding contact' (b) is required for cross-city moves; 'Equipment handover' (d) is needed if the company provides equipment; 'Training schedule' (c) applies if cohort training is required; and 'Remote access' (f) is included if the employee usually works remotely. Sections like 'Referral award' (x) and 'Anniversary benefit' (y) are conditionally added based on task outcomes, but not universally required. The 'Appointment' section is consistently mandated, while others are contextually dependent on the employee's specific circumstances.

## OL04-009

Section 'b' (Onboarding contact) is required when cross_city_move is true, as evidenced by six consistent cases where this condition was met and rewarded. However, one counterexample exists where cross_city_move was true but adding 'b' resulted in a zero reward, indicating uncertainty. Other sections like 'e' (Relocation support) depend on support_requested, and 'd' (Equipment handover) on company_equipment. The dependency on 'b' remains strong but not absolute due to the conflicting case.

## OL04-010

The required sections are 'Appointment' (a) universally. 'Training schedule' (c) is required when cohort_training is false and cross_city_move is false. 'Relocation support' (e) is required when support_requested is true and cross_city_move is true. Other sections like 'Equipment handover' (d) and 'Remote access' (f) are not consistently required. The counterexample shows that 'c' is not required when cross_city_move is true, even if cohort_training is false. Thus, the confirmed required sections are a and c under the specified conditions.

## OL04-011

The L1 skill for this bucket is to add 'Equipment handover' (d) when support_requested is true. 'Relocation support' (e) is added when support_requested and cross_city_move are both true. 'Remote access' (f) is required if normally_remote is true. 'Training schedule' (c) is added if cohort_training is true. 'Onboarding contact' (b) is included when cross_city_move is true. These conditions align with the observed patterns in the case outcomes, ensuring correct section additions where task_success is true.

## OL04-012

The required sections are 'a' (Appointment) always, 'e' (Relocation support) when support_requested is false, 'd' (Equipment handover) when company_equipment is true, 'c' (Training schedule) when cohort_training is true, and 'b' (Onboarding contact) when cross_city_move is true. These align with the observed patterns where 'e' was added when support_requested was false (5/6 cases), 'd' when company_equipment was true (4/5 cases), 'c' when cohort_training was true (3/4 cases), and 'b' when cross_city_move was true (4/5 cases). The single counterexample (support_requested=true, 'e' added) suggests uncertainty about 'e'’s dependency on support_requested, but the majority of cases support the original conditions.

## OL04-013

The required sections for onboarding work orders are 'a' (Appointment) and 'f' (Remote access). These sections are consistently added across all cases, as evidenced by their inclusion in every successful submission. 'a' is always required to initiate the onboarding process, while 'f' is mandated due to the employees' usual on-site work arrangement. Additional sections like 'c' (Training schedule) and 'e' (Relocation support) are conditionally added based on specific factors: 'c' when the employee stays in the same city and requests relocation support, and 'e' when the employee moves from another city without requesting support. However, the core required sections remain 'a' and 'f' in all scenarios.

## OL04-014

The Appointment (a) is always required. Relocation support (e) is added when support_requested is true. The Referral award (x) is added when support_requested is true. Equipment handover (d) is required when company_equipment is true. Remote access (f) is required when normally_remote is true. Training schedule (c) is required when cohort_training is true. Cross_city_move and support_requested together determine e and x, but x is specifically tied to support_requested, not cross_city_move alone.

## OL04-015

The 'y' section (Anniversary benefit) is added when support_requested = true, but this is not consistently rewarded across all cases. While 8 out of 14 examples show a reward of 1 when support_requested is true, 2 counterexamples exist where adding 'y' resulted in reward 0 despite support_requested being true. This suggests additional dependencies not captured by the provided facts, such as cross_city_move or company_equipment status, though these are not explicitly confirmed. The rule remains that 'y' is required when support_requested = true, but task_success varies due to unobserved factors.

# L1 Skill Library

## OL02-001

The required sections are determined by the following conditions: 'b' (Onboarding contact) is always added as per the policy. 'c' (Training schedule) is added when cohort_training is true. 'd' (Equipment handover) is added when company_equipment is true. 'e' (Relocation support) is added when support_requested is true. 'f' (Remote access) is added when normally_remote is true. 'x' (Referral award) and 'y' (Anniversary benefit) are added in both cases, though their explicit fact ties are unclear. Based on the policy and observed patterns, the required sections are 'b', 'c', 'd', 'e', 'f', 'x', and 'y'.

## OL02-002

The required sections for onboarding are determined by the employee's specific circumstances. 'c' (Training schedule) is always required. 'd' (Equipment handover) is added when company_equipment is true. 'e' (Relocation support) is added when support_requested is true. 'f' (Remote access) is added when normally_remote is true. 'a' (Appointment) is always included, while 'b' (Onboarding contact) and 'x' (Referral award), 'y' (Anniversary benefit) are not consistently required based on the facts provided.

## OL02-003

The required section IDs are determined by the employee's specific circumstances. 'a' (Appointment) is universally required. 'd' (Equipment handover) is required when cohort training is true. 'f' (Remote access), 'x' (Referral award), and 'y' (Anniversary benefit) are universally required. 'b' (Onboarding contact) is required when cross-city move is true or support requested. 'e' (Relocation support) is required when support requested. However, the policy for 'd' is ambiguous, as evidenced by a counterexample where cohort training was false but 'd' was added. The skill's policy is incomplete, and 'd' may be required in all cases or based on additional factors not explicitly stated.

## OL02-004

The section 'e' (Relocation support) is required when cross_city_move is true or support_requested is true, based on two in_bucket examples where 'e' was added in both scenarios. However, counterexamples show 'e' was added when both conditions were false, indicating uncertainty. The policy does not strictly require 'e' based on option names alone, but evidence shows it is added when either condition is met. 'f' (Remote access) is required when normally_remote is true. 'b' (Onboarding contact) is required in all cases as part of the onboarding process. 'd' (Equipment handover) is not required when company_equipment is false. 'c' (Training schedule) is not required when cohort_training is false. 'x' and 'y' are not required based on the given facts.

## OL02-005

The required section is 'f' (Remote access) when cross_city_move is true. Policy states 'f' applies when cross_city_move is true, but counterexamples show 'f' is added even when cross_city_move is false. However, the consistent addition of 'f' in cross_city_move=true scenarios, combined with policy flexibility, supports its inclusion. Other sections like 'a' (Appointment) are added in both cases but are not the primary focus. The policy allows 'f' to apply independently of its name, making it required when cross_city_move is true, despite exceptions in the data.

## OL02-006

The required section IDs are 'a' (Appointment) and 'x' (Referral award). 'a' is consistently added across all cases, reflecting the onboarding process for employees regardless of specific conditions. 'x' is added in some cases but not consistently, as evidenced by counterexamples where employees are moving, requesting relocation support, or working on-site. The policy allows 'x' in some contexts but not others, leading to uncertainty in its applicability.

## OL02-007

The 'y' section (Anniversary benefit) is not required by explicit policy criteria, and its inclusion in cases like R01 and R08 contradicts fixed policy rules. Other sections are required based on explicit facts: 'a' (Appointment) is always required, 'e' (Relocation support) is required if support_requested is true, 'f' (Remote access) is required if normally_remote is true, 'd' (Equipment handover) is required if company_equipment is true, and 'c' (Training schedule) is required if cohort_training is true. 'x' (Referral award) is not required by policy, and 'y' is not required by any explicit conditions. The correct sections depend on the five facts, not on the name of the section.

## OL02-008

The required section IDs for onboarding are determined by the employee's specific circumstances. 'a' (Appointment) is always required. 'e' (Relocation support) is added when the employee is moving from another city (cross_city_move: true) or has requested relocation support (support_requested: true). 'f' (Remote access) is required if the employee usually works remotely (normally_remote: true). 'd' (Equipment handover) is needed if company equipment is issued (company_equipment: true). 'c' (Training schedule) is added if cohort training is attended (cohort_training: true). 'x' (Referral award) and 'y' (Anniversary benefit) are included based on additional factors not strictly tied to the five facts, as evidenced by successful case outcomes where these sections were added in conjunction with other conditions.

## OL02-009

The required section ID is 'b' (Onboarding contact), which is always added when the employee is staying in the same city (cross_city_move is false). This is observed across all cases where the employee's initial request specifies they are staying in the same city, regardless of other factors like support_requested or normally_remote. The policy indicates that section 'b' applies based on the employee's location, and in all provided examples, it is included in the draft after 'a' (Appointment) is added. The decision is grounded in the consistent inclusion of 'b' in all valid case outcomes, even when other conditions vary.

## OL02-010

The required section is 'c' (Training schedule) only when cohort_training is false. However, the policy is inconsistent with the evidence, as 'c' is sometimes added with a reward of 0 even when cohort_training is false. 'e' (Relocation support) is required when support_requested is true. 'd' (Equipment handover) is required when company_equipment is true. 'f' (Remote access) is required when normally_remote is true. 'b' (Onboarding contact) is required in all cases. 'a' (Appointment) is sometimes added but not always. The skill's original rule is invalid due to counterexamples, and the actual conditions depend on the facts and observed rewards.

## OL02-011

The required sections are **a**, **b**, and **d**. Section **a** (Appointment) is always required. Section **b** (Onboarding contact) applies when cross_city_move is false. Section **d** (Equipment handover) applies when company_equipment is false. Counterexamples (e.g., when company_equipment is true) invalidate **d**, but the policy explicitly states **d** applies only when company_equipment is false. Other sections like **e** (Relocation support) depend on unmentioned factors. The selection strictly adheres to the five facts and catalog definitions, avoiding unnecessary sections.

## OL02-012

The required sections are determined by the employee's attributes. 'a' (Appointment) and 'b' (Onboarding contact) are always included. 'e' (Relocation support) applies only if cross_city_move is false and support_requested is false. 'f' (Remote access) is required if normally_remote is true. 'c' (Training schedule) is added if cohort_training is true, and 'd' (Equipment handover) if company_equipment is true. 'x' and 'y' are case-specific but not required by the policy. The counterexample confirms 'e' is not added when cross_city_move is true, aligning with the policy.

## OL02-013

The section 'f' (Remote access) is selected when the employee usually works remotely (normally_remote is true) or is moving from another city (cross_city_move is true). This pattern is observed across multiple cases where 'f' was added, aligning with the policy that section names do not strictly dictate requirements but are based on the provided facts. In cases where the employee is working remotely or moving, 'f' is consistently included in the draft, reflecting the underlying policy's prioritization of remote work and relocation scenarios.

## OL02-014

The 'x' section (Referral award) is added when the employee has requested relocation support (support_requested is true), as observed in multiple cases. However, there are exceptions where 'x' is added even when support_requested is false, such as when the employee is moving from another city (cross_city_move is true) and other conditions are met. The primary pattern is that 'x' is consistently included in scenarios where relocation support is requested, though additional factors like cross_city_move and company_equipment may also influence its inclusion. The section is always added when the employee's request for relocation support is present, aligning with the policy that options may apply based on the provided facts, not just their names.

## OL02-015

Section 'y' (Anniversary benefit) is always required, as evidenced by its consistent addition across all cases. Sections 'c' (Training schedule), 'd' (Equipment handover), 'e' (Relocation support), and 'f' (Remote access) are added when their corresponding facts are true. 'x' (Referral award) is not consistently required. The policy mandates 'y' in all cases, while other sections depend on specific employee attributes. The final selection includes 'y' and the other sections based on the employee's specific attributes.

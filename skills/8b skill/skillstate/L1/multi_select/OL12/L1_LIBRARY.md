# L1 Skill Library

## OL12-001

The required sections for onboarding work orders are always a (Appointment), b (Onboarding contact), d (Equipment handover), e (Relocation support), x (Referral award), and y (Anniversary benefit). Additionally, section f (Remote access) is added when the employee is not normally remote (normally_remote is false). Section c (Training schedule) is not required based on the observed cases, even when cohort_training is true. The inclusion of sections depends on the employee's work location (remote/on-site) and equipment issuance, with relocation support (e) consistently added regardless of cross-city movement status.

## OL12-002

The L1 skill for this bucket involves selecting onboarding sections based on specific employee attributes. The 'Appointment' (a) is always required. 'Relocation support' (e) is added when support_requested is true. 'Equipment handover' (d) is required if company_equipment is true. 'Remote access' (f) applies when normally_remote is true. 'Training schedule' (c) is needed if cohort_training is true. 'Onboarding contact' (b) is added for cross_city_move. However, in the observed cases, sections were sometimes added incorrectly (e.g., 'c' was added despite cohort_training being false), leading to task failure. The correct selection depends on matching each fact to its corresponding section, ensuring all required IDs are included exactly once.

## OL12-003

The required sections for the onboarding work order depend on the employee's attributes: **'d' (Equipment handover)** is always required because **company_equipment** is true in all cases. **'a' (Appointment)** and **'b' (Onboarding contact)** are consistently included in drafts. **'e' (Relocation support)** is added when **support_requested** is true (e.g., R09), while **'f' (Remote access)** is required if **normally_remote** is true (e.g., R06). Cross-city moves (**cross_city_move**) do not directly trigger sections but may influence other factors. The policy ensures sections apply based on factual combinations, not names, with **'d'** being mandatory due to company-provided equipment.

## OL12-004

The L1 skill for this bucket involves selecting required onboarding sections based on specific employee attributes. When an employee requests relocation support (support_requested = true), the 'Relocation support' (e) section is always required. The 'Appointment' (a) section is universally mandatory. Additional sections depend on other facts: 'Training schedule' (c) is needed if cohort_training is true, 'Equipment handover' (d) if company_equipment is true, 'Onboarding contact' (b) if cross_city_move is true, and 'Remote access' (f) if normally_remote is true. In the observed cases, 'e' was consistently added for support requests, while other sections varied based on the employee's specific circumstances. The 'Anniversary benefit' (y) and 'Referral award' (x) were added in submissions but not explicitly tied to the policy conditions, indicating potential over-inclusion. The skill emphasizes conditionally adding sections based on the five facts, ensuring no redundant or missing entries.

## OL12-005

In the onboarding task, adding the 'Remote access' section (ID 'f') was attempted in both cases (R07 and R19) but resulted in zero reward, indicating it was not a required section. Case R07 (Project Analyst) included 'f' alongside 'a' (Appointment) and 'c' (Training schedule), while Case R19 (Design Assistant) added 'f' with 'a', 'b' (Onboarding contact), 'c', and 'e' (Relocation support). However, both submissions failed (task_success: false), suggesting 'f' was not a required section in either scenario. The policy indicates sections depend on specific facts, but the evidence shows 'f' was added unnecessarily, leading to incorrect drafts. This highlights that 'f' should only be included when remote access is explicitly required, which was not the case here. The observed patterns show that adding 'f' alone does not satisfy the task, and other sections (like 'e' in R19) may have been incorrectly included instead of the required ones.

## OL12-006

In the onboarding task, sections 'a' (Appointment) and 'b' (Onboarding contact) are consistently added across both cases, while 'c' (Training schedule) and 'd' (Equipment handover) vary based on the employee's usual work setup: 'c' is added when the employee works remotely (R19) and 'd' is added when working on-site (R12). Sections 'e' (Relocation support) and 'f' (Remote access) are always included, reflecting the shared fact of cross-city move and company equipment issuance. Section 'x' (Referral award) is added in step 6 but does not earn a reward, and 'y' (Anniversary benefit) is included in submissions despite task failure, indicating potential policy misalignment. The reward pattern suggests 'x' is unnecessary, while 'a' and 'b' are reliably required, with 'c'/'d' depending on 'normally_remote' status.

## OL12-007

The L1 skill involves selecting onboarding sections based on specific employee attributes. When an employee requests relocation support (support_requested=true) but is not moving cities (cross_city_move=false), the 'Relocation support' section (e) is required. However, in the observed cases, adding 'Anniversary benefit' (y) was unneeded, as it does not align with the task's relocation or training requirements. The correct sections depend on facts like cohort_training (requires 'Training schedule' c), company_equipment (requires 'Equipment handover' d if true), and support_requested (requires 'Relocation support' e if true). The draft should include 'Appointment' (a) as a baseline, with additional sections based on the employee's specific circumstances, excluding 'y' which was mistakenly added in both cases.

## OL12-008

The L1 skill involves selecting the 'Appointment' section (ID 'a') as a mandatory component for all onboarding work orders, as evidenced by its consistent addition in every initial step with a reward. Additional sections are conditionally required based on specific facts: 'Relocation support' (e) is added when support_requested is true, 'Onboarding contact' (b) for cross_city_move, 'Equipment handover' (d) when company_equipment is true, 'Training schedule' (c) if cohort_training applies, and 'Remote access' (f) for normally_remote. Optional sections like 'Referral award' (x) and 'Anniversary benefit' (y) are included in some cases but not universally required. The selection depends on the interplay of these facts, with 'a' always being the foundational section.

## OL12-009

The L1 skill for this bucket involves adding the 'Onboarding contact' section (ID 'b') as a required step for all onboarding work orders, as evidenced by the consistent reward for adding it across all cases. Additional sections are conditionally added based on specific facts: 'Relocation support' (ID 'e') is required when the employee has requested relocation support (support_requested = true), 'Training schedule' (ID 'c') is required if the employee attends cohort training (cohort_training = true), 'Equipment handover' (ID 'd') is needed if the company issues equipment (company_equipment = true), and 'Remote access' (ID 'f') is added if the employee usually works remotely (normally_remote = true). The 'Referral award' (ID 'x') and 'Anniversary benefit' (ID 'y') are included in successful submissions but are not strictly required, as their inclusion varies across cases. The policy emphasizes that sections apply based on one or two facts, with 'b' always being mandatory.

## OL12-010

The required sections for onboarding depend on the employee's circumstances. 'a' (Appointment) and 'c' (Training schedule) are always included. 'e' (Relocation support) is added when the employee is moving from another city (cross_city_move is true), regardless of relocation support request. 'b' (Onboarding contact) and 'x' (Referral award) are inconsistently added, but 'y' (Anniversary benefit) is included in some cases. The policy prioritizes 'a', 'c', and 'e' based on the fixed rules, with other sections added variably based on specific conditions like cross_city_move and equipment issuance.

## OL12-011

The L1 skill involves selecting the 'Equipment handover' (d) section when the company will not issue equipment (company_equipment is false), as evidenced by both cases where this section was added. Additionally, the 'Relocation support' (e) section is added when the employee has requested relocation support (support_requested is true), as seen in Case R15. However, in Case R18, where support_requested is false but cross_city_move is true, 'e' was still included, indicating a potential policy variation. The 'Remote access' (f) and 'Anniversary benefit' (y) sections were added in R18, suggesting dependencies on other factors not explicitly tied to the five facts. The 'Training schedule' (c) and 'Appointment' (a) sections were consistently added initially, reflecting standard onboarding steps. The reward for adding 'd' was consistent across both cases, confirming its necessity under the given conditions.

## OL12-012

The 'Relocation support' section (e) is required when the employee is moving from another city (cross_city_move is true) and has not requested relocation support (support_requested is false). This is evidenced by multiple cases where these conditions were met, and adding 'e' was rewarded, even though other sections were also necessary for task success.

## OL12-013

In the observed bucket, adding section 'f' (Remote access) was consistently triggered when the employee is moving from another city (cross_city_move: true) and has not requested relocation support (support_requested: false), regardless of other factors like company_equipment or cohort_training status. This action was rewarded (reward: 1) in all three cases (R12, R18, R20), but only two cases (R18, R20) achieved task_success upon submission, indicating that while 'f' was correctly added under the specified conditions, additional requirements (e.g., 'y' for Anniversary benefit) were needed for final success. The pattern shows that 'f' is required when cross_city_move is true and support_requested is false, aligning with the policy's dependency on one or two facts.

## OL12-014

The L1 skill involves adding the 'Referral award' section (ID 'x') whenever the employee has requested relocation support, as evidenced by multiple successful rewards across cases. This section is consistently added in scenarios where 'support_requested' is true, regardless of other factors like remote work or equipment issuance. While other sections like 'Appointment' (ID 'a') are always included, 'x' is specifically tied to relocation support requests, aligning with the policy that sections apply based on factual conditions rather than names. The required section ID is 'x' for all cases where relocation support is requested.

## OL12-015

The Relocation support section (ID 'y') is required when the employee has requested relocation support (support_requested = true) or is moving from another city (cross_city_move = true). This pattern is observed across 10 out of 13 cases, where 'y' was added in scenarios involving either condition. However, exceptions exist, such as when both conditions are false (e.g., R06), where 'y' was still added, indicating potential additional factors or policy variations. The skill emphasizes adding 'y' when either support_requested or cross_city_move is true, aligning with the majority of successful onboarding workflows.

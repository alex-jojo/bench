# L1 Skill Library

## OL07-001

In the observed cases, adding section **b** (Onboarding contact) was attempted early in the process, but it yielded no reward (0), suggesting it may not be a required section under the current policy. The draft consistently included multiple sections (e.g., `a`, `d`, `e`, `f`, `x`, `y`) across all three cases, yet task success remained false, indicating potential missing or incorrect selections. The initial requests varied in attributes like `support_requested`, `normally_remote`, `company_equipment`, and `cohort_training`, but no clear pattern linked specific facts to required sections. All cases started with an empty draft, 12 calls left, and an open status, and the addition of `b` reduced calls_left by 1 each time. However, the final submission failed despite including multiple sections, highlighting the need to align section choices more closely with the policy's conditional logic.

## OL07-002

The L1 skill involves identifying required onboarding sections based on employee attributes. Sections 'a' (Appointment) and 'c' (Training schedule) are always added. 'd' (Equipment handover) is added when company_equipment is true, 'e' (Relocation support) when support_requested is true, and 'f' (Remote access) when normally_remote is true. 'b' (Onboarding contact) is added if cross_city_move is true. Sections 'x' (Referral award) and 'y' (Anniversary benefit) appear in all cases but are not fact-dependent. The task requires selecting these sections based on the given conditions, ensuring each required ID is added exactly once. The reward for adding 'c' is always 1, confirming its mandatory inclusion. However, adding 'f' when normally_remote is false contradicts the policy, indicating an error in tool calls. The conditions for 'd', 'e', and 'f' must strictly align with their respective facts to avoid contradictions.

## OL07-003

The L1 skill involves analyzing task-level actions and effects by comparing pre-action states across members using condition_statistics. In this bucket, two members started with identical initial states (empty draft, 12 calls_left, open status) but differed in their initial requests (Design Assistant vs. Office Coordinator). Both had cross_city_move=false, support_requested=true, company_equipment=true, and cohort_training=false, but normally_remote varied (true for R03, false for R20). Adding section `d` (Equipment handover) was rewarded with 1 point in both cases, aligning with company_equipment=true. However, submissions included additional sections (`e`, `f`, `x`, `y`) without achieving task success, suggesting over-inclusion or missing required sections. The skill emphasizes tracking state changes (e.g., draft additions, calls_left decrements) and correlating them with feedback, while avoiding assumptions about causality from single outcomes.

## OL07-004

The L1 skill involves selecting sections based on factual attributes per policy. Section 'e' (Relocation support) is rewarded when support_requested is true, despite conflicting examples where cross_city_move was false. Sections 'a' (Appointment) and 'd' (Equipment handover) are consistently required. Adding 'x' or 'y' without factual linkage may be errors. The policy requires 'e' when support_requested is true, but ambiguity exists regarding cross_city_move's role, as some rewarded cases contradict this. Other sections like 'b' and 'c' are added without clear conditions, suggesting potential policy gaps or over-selection.

## OL07-005

The L1 skill involves analyzing task conditions and policy rules to determine required section IDs for onboarding work orders. This includes comparing pre- and post-action states across cases, identifying patterns in section additions (e.g., adding 'f' (Remote access) without reward in both cases), and recognizing that submissions with extraneous sections (e.g., 'x' and 'y') fail task success. It requires using condition_statistics to track draft contents, calls_left, and status changes, while adhering to the policy that sections depend on specific facts (e.g., 'e' (Relocation support) only applies if support_requested is true). The skill also entails avoiding assumptions based on section names and ensuring all required sections are included without duplicates, as seen in the failed submissions where 'x' and 'y' were added unnecessarily.

## OL07-006

The L1 skill involves selecting the correct section IDs for an onboarding work order based on the employee's attributes. When `cross_city_move: true`, `cohort_training: true`, `normally_remote: true`, and `company_equipment: false`, sections `a` (Appointment), `d` (Equipment handover), and `f` (Remote access) are typically included. If `support_requested: true`, `e` (Relocation support) is added. However, counterexamples show that `x` (Referral award) and `y` (Anniversary benefit) sometimes contribute to task success despite the policy stating they do not, indicating uncertainty in the conditions governing their inclusion. The required sections depend on the interplay of facts, with missing sections like `b` (Onboarding contact) or `c` (Training schedule) leading to failure, highlighting the need for strict alignment with the policy's conditional logic.

## OL07-007

The L1 skill involves analyzing task outcomes to identify required sections based on factual conditions. In the observed cases, sections 'a' (Appointment), 'd' (Equipment handover), 'e' (Relocation support), 'f' (Remote access), and 'x' (Referral award) were consistently included, aligning with facts like support_requested (true), normally_remote (true), and company_equipment (false). Section 'b' (Onboarding contact) appeared only in R04 (cross_city_move: false), suggesting conditional relevance. Adding 'y' (Anniversary benefit) did not contribute to task success. The analysis highlights patterns in section selection based on factual attributes, even when submissions failed, emphasizing adherence to policy-driven dependencies over intuitive assumptions.

## OL07-008

The L1 skill involves selecting the required section IDs for an onboarding work order based on specific employee attributes. The analysis of the provided cases reveals that the 'Appointment' section (a) is always required, as it was rewarded in every initial action. Other sections like 'Equipment handover' (d) are added when company_equipment is true, 'Relocation support' (e) when support_requested is true, and 'Remote access' (f) when normally_remote is true. The presence of 'Training schedule' (c) and 'Onboarding contact' (b) depends on factors such as cohort_training and cross_city_move, though their inclusion was inconsistent across cases. Sections like 'Referral award' (x) and 'Anniversary benefit' (y) were sometimes added but not directly tied to the provided facts, suggesting they may be part of a broader policy or optional additions. The task requires careful alignment of each section with the employee's specific conditions, ensuring no duplicates and submitting the exact required set for task success.

## OL07-009

The L1 skill involves selecting required sections for onboarding based on specific employee attributes. 'Appointment' (a) is always required. 'Onboarding contact' (b) is required only when cross_city_move is true. 'Training schedule' (c) is added if cohort_training is true. 'Equipment handover' (d) applies when company_equipment is true. 'Remote access' (f) is included if normally_remote is true. 'Relocation support' (e) is triggered by support_requested being true. Other sections like 'Referral award' (x) and 'Anniversary benefit' (y) are not directly tied to the given facts. The counterexamples show 'b' is not universally required, only when cross_city_move is true. The task requires adding 'a' and conditionally adding 'b', 'c', 'd', 'f' based on the employee's attributes.

## OL07-010

The L1 skill involves selecting the correct section IDs for onboarding based on the employee's attributes. Sections 'a' (Appointment) and 'x' (Referral award) are consistently required, while 'c' (Training schedule) is added when cohort_training is false. Sections 'd' (Equipment handover), 'e' (Relocation support), and 'f' (Remote access) depend on company_equipment, support_requested, and normally_remote, respectively. However, the policy's nuances, such as conditional dependencies and exceptions, require careful analysis of fact combinations, as seen in cases where adding 'c' was rejected when cohort_training was true, contradicting initial assumptions. Uncertainties remain in cases where the policy does not explicitly define conditions for certain sections.

## OL07-011

The L1 skill involves selecting the correct section IDs for onboarding work orders by analyzing the initial request's facts (e.g., company_equipment, support_requested) and applying the policy to determine required sections. This requires mapping each fact to its corresponding catalog entry (e.g., company_equipment → `d` for Equipment handover, support_requested → `e` for Relocation support) and ensuring sections are added in the correct order, one per turn, while avoiding duplicates or irrelevant entries. Success depends on aligning each section with the task's conditions and submitting the exact required set without extra or missing IDs.

## OL07-012

The L1 skill involves selecting required sections for onboarding based on specific employee attributes. The agent must add 'e' (Relocation support) when support_requested is true, 'f' (Remote access) when normally_remote is true, 'd' (Equipment handover) if company_equipment is true, and 'a' (Appointment) as mandatory. Counterexamples show that adding 'e' when support_requested is true may not always be rewarded, suggesting additional conditions not explicitly stated. However, the policy remains that 'e' is added only if support_requested is true, 'f' if normally_remote is true, and 'd' if company_equipment is true, with 'a' always required. Cases with cross_city_move or cohort_training do not override these conditions, and 'b' or 'c' are not mandatorily added based on the given facts.

## OL07-013

The L1 skill involves selecting required sections based on the employee's facts: 'Appointment' (a) is always required. 'Equipment handover' (d) is added if company_equipment is true. 'Relocation support' (e) is added if support_requested is true. 'Remote access' (f) is added if normally_remote is true. Other sections like 'Training schedule' (c), 'Onboarding contact' (b), 'Referral award' (x), and 'Anniversary benefit' (y) are conditionally added based on additional factors not strictly tied to the listed facts, but their inclusion may vary and not always be required.

## OL07-014

Adding section 'x' (Referral award) is rewarded when the employee has requested relocation support (support_requested: true) or the company is issuing equipment (company_equipment: true). This condition aligns with 13/14 cases where 'x' was rewarded, with exceptions when both factors are false. Task success depends on precise alignment with these conditions, as seen in cases where 'x' was added without these triggers (e.g., ninth example) and failed to reward.

## OL07-015

The L1 skill involves selecting the correct section IDs for onboarding based on employee attributes, using the provided facts and policy. Observations show that adding section 'y' (Anniversary benefit) was rewarded in multiple cases but did not guarantee task success, as other sections like 'a' (Appointment) were consistently included. Task success depended on the complete set of required sections, which varied based on conditions such as relocation support, city movement, and equipment issuance. The analysis highlights the need to map each fact to its corresponding section, ensuring all required IDs are added without duplication, and submitting only when the draft contains each necessary section exactly once, as per the policy.

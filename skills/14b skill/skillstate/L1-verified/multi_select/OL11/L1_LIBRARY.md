# L1 Skill Library

## OL11-001

The L1 skill involves identifying required sections for onboarding based on observed patterns. Sections 'a' (Appointment) and 'b' (Onboarding contact) are consistently added first. Sections 'x' (Referral award) and 'y' (Anniversary benefit) appear in all submissions, but their mandatory status lacks explicit policy confirmation. Section 'e' (Relocation support) is added when support_requested is true, though exceptions exist. Section 'd' (Equipment handover) is added when company_equipment is false. Sections 'c' (Training schedule) and 'f' (Remote access) vary inconsistently, indicating policy dependencies beyond the provided facts. The rule is not fully deterministic due to unobserved factors or exceptions in the data.

## OL11-002

The L1 skill involves identifying required onboarding sections based on employee facts. In the provided cases, section 'c' (Training schedule) was added when cohort_training was true, aligning with policy. Section 'e' (Relocation support) appeared in drafts where support_requested was true, regardless of cross_city_move. However, missing sections like 'd' (Equipment handover) when company_equipment was true and 'f' (Remote access) when normally_remote was true may have contributed to task failure. The inclusion of 'x' (Referral award) and 'y' (Anniversary benefit) lacked direct factual justification, suggesting they were added inappropriately. Correct selection requires mapping each section to its triggering conditions: 'd' for company_equipment, 'f' for normally_remote, and 'e' for support_requested, alongside mandatory sections like 'c' for cohort_training.

## OL11-003

The L1 skill involves analyzing task-specific facts against a fixed policy to determine required section IDs. Members must evaluate each catalog entry independently, checking if it applies based on the five defined facts (e.g., `company_equipment` for section `d`). Even if a section name seems relevant (e.g., `d` for equipment), it is only added when the corresponding fact (e.g., `company_equipment: true`) is explicitly met. The skill requires avoiding assumptions based on section names, as the policy may dictate conditions that are not intuitively tied to the name. For example, in case `R04`, `d` was added because `company_equipment` was true, but in `R13`, adding `d` when `company_equipment` was false earned no reward, demonstrating that section inclusion depends strictly on fact alignment with policy rules, not on name similarity or prior expectations.

## OL11-004

The L1 skill involves selecting onboarding sections based on explicit fact-policy mappings (e.g., 'e' for support_requested=true, 'd' for company_equipment=true). Rewards=1 when sections align with these conditions, but contradictions arise when 'e' is added without support_requested=true (counterexamples). Uncertainty exists for sections like 'a' (Appointment) with no explicit fact linkage. The policy requires strict adherence to fact-driven conditions, but some examples show inconsistent application.

## OL11-005

The L1 skill involves analyzing the onboarding work order's facts to determine required catalog sections based on policy conditions. For instance, 'Training schedule' (c) is added when cohort_training is true, and 'Remote access' (f) when normally_remote is true. Sections like 'Relocation support' (e) are excluded if support_requested is false. The policy does not require 'Appointment' (a) or 'Onboarding contact' (b) unless explicitly stated, so they are not added here. The correct sections for the given facts are c and f, as they align with the policy conditions.

## OL11-006

The L1 skill involves accurately selecting required onboarding sections based on employee-specific facts, avoiding assumptions from section names. Analysis shows that adding sections like 'x' (Referral award) and 'y' (Anniversary benefit) did not contribute to task success in cases where they were included. Correct selection depends on evaluating facts: 'a' (Appointment) and 'b' (Onboarding contact) are likely required for all hires, while 'c' (Training schedule) is needed if cohort_training is true. 'd' (Equipment handover) applies when company_equipment is true, 'e' (Relocation support) only if support_requested is explicitly true (not just cross_city_move), and 'f' (Remote access) when normally_remote is true. Rejecting unnecessary sections and ensuring each required ID is added exactly once is critical for task success.

## OL11-007

The L1 skill involves analyzing each section against the five defined facts (cohort_training, company_equipment, cross_city_move, support_requested, normally_remote) to determine required catalog entries. Members consistently added 'e' (Relocation support) when support_requested was true, but 'y' (Anniversary benefit) was unnecessary despite being added. The policy requires checking each catalog entry independently, even if section names seem to match attributes (e.g., 'f' for remote work). Variations in 'b' (Onboarding contact), 'd' (Equipment handover), and 'f' (Remote access) reflect dependencies on company_equipment and normally_remote. The skill emphasizes strict adherence to the policy, avoiding assumptions about section requirements based on names alone, and ensuring drafts align with factual conditions.

## OL11-008

The L1 skill involves identifying the required onboarding sections based on the employee's attributes. Key patterns include: 'Appointment' (a) is consistently added first. 'Relocation support' (e) is included when the employee requested relocation support, regardless of city move status. 'Remote access' (f) is added if the employee usually works remotely. 'Training schedule' (c) appears when cohort training is required. 'Equipment handover' (d) is included if company equipment is issued, but exceptions exist. 'Anniversary benefit' (y) and 'Referral award' (x) are often added in successful submissions, possibly as standard components. The selection depends on fact combinations, and some sections may be required by policy regardless of specific attributes.

## OL11-009

The L1 skill involves selecting the correct section IDs for onboarding work orders based on the employee's attributes. The analysis shows that 'a' (Appointment) and 'b' (Onboarding contact) are always required. 'y' (Anniversary benefit) is added when support_requested is false, while 'x' (Referral award) is added when support_requested is true. 'c' (Training schedule) is included if cohort_training is true, but exceptions exist. 'd' (Equipment handover) is required if company_equipment is true, and 'e' (Relocation support) is added when support_requested is true. 'f' (Remote access) is included if normally_remote is true. Successful submissions consistently include 'a' and 'b', with additional sections like 'y' or 'x' depending on support_requested, and others based on specific combinations of attributes.

## OL11-010

The L1 skill involves selecting required section IDs for onboarding based on employee attributes and policy rules. Section **c (Training schedule)** is rewarded when **cohort_training = false**, regardless of other factors. Task success requires **e (Relocation support)** if **support_requested = true** and **f (Remote access)** if **normally_remote = true**. A counterexample shows adding **c** earns 0 reward when **cohort_training = true**, confirming the dependency. Sections like **y (Anniversary benefit)** appear in successful submissions but lack direct fact bindings. The skill demands evaluating each catalog entry against the five facts (e.g., **cross_city_move**, **company_equipment**) to ensure mandatory sections are added without duplication or omission, adhering strictly to observed conditions.

## OL11-011

The L1 skill involves recognizing that adding section **d** (Equipment handover) is required when `company_equipment` is false, as evidenced by the reward of 1 in both cases R05 and R15. Despite variations in other conditions (e.g., `cross_city_move`, `support_requested`), the successful addition of **d** occurred consistently when company equipment was not issued. The policy emphasizes that section applicability depends strictly on factual conditions, not intuitive assumptions. For example, in R05, `company_equipment` was false, and **d** was correctly added, contributing to task success. In R15, **d** was also added under `company_equipment` false, but task failure stemmed from other sections (e.g., **e**, **x**). This highlights the need to prioritize fact-based section selection, even when names suggest alternative dependencies.

## OL11-012

The L1 skill involves identifying that section 'e' (Relocation support) is required when the employee has requested relocation support (support_requested is true), regardless of cross_city_move status. Across all cases, 'e' was added when support was requested, even if the employee stayed in the same city. This aligns with the policy that sections depend on specific facts, not just their names. The reward for adding 'e' confirms its necessity in these scenarios, though task success also required other sections like 'a', 'x', or 'y' depending on additional conditions.

## OL11-013

The L1 skill involves recognizing that adding section **f** (Remote access) is required when the employee moves from another city (`cross_city_move: true`) and does not request relocation support (`support_requested: false`), even if they typically work on-site (`normally_remote: false`). This is evidenced by three cases (R04, R05, R16) where adding `f` earned a reward of 1, regardless of variations in `company_equipment` and `cohort_training`. Successful submissions also included section **y** (Anniversary benefit) but excluded **x** (Referral award), indicating that `y` aligns with the task's requirements while `x` is unnecessary. The policy emphasizes that section applicability depends on specific facts, not assumptions, and that `f` is critical here due to the cross-city move, even if remote work is not the norm.

## OL11-014

When an employee has requested relocation support (support_requested is true), the sections 'x' (Referral award) and 'y' (Anniversary benefit) must be added to the draft. This is supported by consistent cases where both sections were included when support_requested was true, leading to task success, and failures where 'y' was omitted despite support_requested being true. Counterexamples confirm that adding 'x' without support_requested being true violates the policy. Other factors like cross_city_move or company_equipment do not affect this requirement.

## OL11-015

The L1 skill involves adding section 'y' (Anniversary benefit) when the employee has requested relocation support (support_requested = true) or is moving from another city (cross_city_move = true), based on observed cases where this action contributed to task success. Despite varying conditions, adding 'y' was rewarded in all instances, though submission success depended on additional section selections and contextual factors not directly tied to the five defined facts.

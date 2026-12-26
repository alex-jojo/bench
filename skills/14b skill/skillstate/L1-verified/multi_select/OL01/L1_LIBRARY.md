# L1 Skill Library

## OL01-001

The L1 skill involves analyzing the five facts (cohort_training, company_equipment, cross_city_move, support_requested, normally_remote) to determine which catalog sections are required for the onboarding work order. The agent must independently evaluate each catalog entry against the facts, applying the company's fixed policy that sections may depend on one or two facts. For example, adding section `b` (Onboarding contact) is rewarded in both cases, but other sections like `c` (Training schedule) depend on `cohort_training`, while `e` (Relocation support) is added when `support_requested` is true. The agent must avoid assuming section relevance based on names alone and ensure the draft contains each required ID exactly once, submitting only when complete. Evidence from case outcomes shows that sections like `x` (Referral award) and `f` (Remote access) are added in both cases, but `d` (Equipment handover) may not be required even when `company_equipment` is true, highlighting the need to strictly follow policy rules rather than intuitive assumptions.

## OL01-002

The L1 skill involves identifying required sections based on the employee's facts. 'a' (Appointment) is always included. 'c' (Training schedule) is rewarded even when cohort_training is false, suggesting it may be required regardless of that fact. 'd' (Equipment handover) depends on company_equipment. 'e' (Relocation support) depends on both support_requested and cross_city_move. 'f' (Remote access) relates to normally_remote. Other sections like 'x' and 'y' are not required unless explicitly mandated. Rewards are given only when required sections are first added, so checking each catalog entry against the five facts is critical, though some dependencies remain uncertain based on the evidence.

## OL01-003

The L1 skill involves identifying the correct section IDs for onboarding based on specific employee facts. Observations show that adding sections like 'a' (Appointment), 'c' (Training schedule), 'd' (Equipment handover), 'f' (Remote access), 'x' (Referral award), and 'y' (Anniversary benefit) did not lead to task success, indicating these may not align with the required conditions. The correct sections depend on facts such as `company_equipment` (requires 'd'), `support_requested` (requires 'e'), `normally_remote` (requires 'f'), `cross_city_move` (may require 'e'), and `cohort_training` (may influence 'c'). The system must evaluate each fact against catalog entries independently, ensuring sections are added only when their conditions are met, as adding irrelevant sections (e.g., 'x' or 'y') leads to failure. Task success requires precise matching of section IDs to the employee's specific attributes, avoiding assumptions based on section names alone.

## OL01-004

The L1 skill involves identifying the correct section IDs for onboarding work orders by analyzing the interplay between employee facts and catalog entries. Based on the cases, section `e` (Relocation support) is added when either `support_requested` is true (employee requested relocation support) or `cross_city_move` is true (employee moving from another city), regardless of other factors. This pattern holds even when the section name might suggest a different dependency. The skill requires cross-referencing condition_statistics and case_outcomes to detect such patterns, ensuring sections are added based on the policy's implicit rules rather than intuitive assumptions. For example, in cases where `cross_city_move` is true (R12, R19) or `support_requested` is true (R12, R16), `e` is added, demonstrating that the policy links `e` to either of these conditions. The skill also involves recognizing that task_success depends on including all required sections, as seen in the failed submissions where other sections (like `d` for equipment handover) were missing despite being implied by `company_equipment` being true.

## OL01-005

The L1 skill involves accurately interpreting policy rules to select required onboarding sections based on factual conditions rather than assumptions. When adding a section, the agent must evaluate whether the action aligns with the company's fixed policy, using the five defined facts (e.g., `normally_remote`, `cross_city_move`) and catalog entries. For example, adding section `f` (Remote access) was allowed in cases where the employee worked remotely (`normally_remote: true`), but it did not trigger a reward, indicating it was not a required section under the policy. The agent must avoid assuming section requirements based on names (e.g., `remote` in `f`'s name) and instead verify policy dependencies. Observations show that even valid additions (like `f`) may not be rewarded if they are not mandated by the policy, emphasizing the need to cross-reference each catalog entry with the task's factual conditions and policy rules independently.

## OL01-006

The L1 skill involves recognizing that adding the 'Referral award' section (ID: x) does not contribute to task success based on observed outcomes. In two distinct cases, adding 'x' was attempted when the employee requested relocation support (support_requested: true), stayed in the same city (cross_city_move: false), and received company equipment (company_equipment: true). However, in both scenarios, the task submission failed (task_success: false), indicating that 'x' is not a required section under these conditions. The draft was modified by adding 'x' in both cases, but this action earned no reward (reward: 0) and did not lead to completion. The presence of other sections like 'Appointment' (a), 'Training schedule' (c), 'Equipment handover' (d), 'Remote access' (f), and 'Anniversary benefit' (y) in the final draft suggests that the required sections vary depending on other factors not captured by the observed conditions.

## OL01-007

The action of adding section 'y' (Anniversary benefit) did not earn a reward (reward: 0) in either case, indicating it is not a required section for task success. Both cases added 'y' to their drafts but failed task_success upon submission, suggesting 'y' was unnecessary. Pre-action drafts varied: one included 'b' and 'x', the other lacked 'b' but had 'x'. The addition of 'y' did not alter the task's outcome, as evidenced by the unchanged reward and failed submissions. This highlights that 'y' is not part of the required section set, and its inclusion does not contribute to completing the onboarding work order.

## OL01-008

The L1 skill involves identifying and applying section dependencies based on employee attributes. Section 'a' (Appointment) is always required. Sections 'c' (Training schedule) and 'd' (Equipment handover) are added when cohort_training and company_equipment are true, respectively. Section 'e' (Relocation support) is included if support_requested is true, while 'f' (Remote access) is added for normally_remote employees. Sections 'b' (Onboarding contact), 'x' (Referral award), and 'y' (Anniversary benefit) appear in some cases but are not strictly tied to single conditions, suggesting broader contextual factors. Success depends on accurately mapping each section to its triggering condition without over- or under-inclusion.

## OL01-009

The L1 skill involves selecting the correct section IDs for onboarding based on the employee's attributes. Each section corresponds to specific conditions: 'b' (Onboarding contact) is always required, 'c' (Training schedule) when cohort_training is true, 'd' (Equipment handover) if company_equipment is true, 'e' (Relocation support) when support_requested is true, and 'f' (Remote access) if normally_remote is true. 'x' and 'y' (Referral award, Anniversary benefit) are standard additions. The task requires checking each fact against the policy to determine which sections to include, ensuring no duplicates or missing required IDs. Success depends on aligning each section with its conditional triggers, as evidenced by cases where incorrect inclusions (e.g., 'e' without support_requested) led to task failure.

## OL01-010

The L1 skill involves identifying the required sections for onboarding based on the employee's attributes. The 'Appointment' (a) and 'Training schedule' (c) sections are consistently required, as evidenced by their addition in all cases with a reward of 1. Other sections like 'Relocation support' (e), 'Remote access' (f), 'Equipment handover' (d), 'Referral award' (x), and 'Anniversary benefit' (y) are added conditionally based on factors such as relocation support requests, remote work status, equipment issuance, and other contextual factors. The analysis shows that 'a' and 'c' are foundational, while additional sections depend on specific conditions like support_requested, normally_remote, and company_equipment, as observed in the case outcomes and condition statistics.

## OL01-011

The L1 skill involves recognizing that adding section **d (Equipment handover)** is consistently rewarded when **company_equipment** is false, as observed across all three cases (R04, R08, R14). Section **a (Appointment)** is always included in the draft, regardless of other conditions. Other sections like **c (Training schedule)** and **e (Relocation support)** show variability, but their inclusion does not strictly align with the facts provided (e.g., **cohort_training** or **support_requested**). The policy dictates that **d** is required when equipment is not issued, and **a** is universally mandatory, while other sections depend on less predictable rules or additional factors not directly tied to the given facts.

## OL01-012

The L1 skill involves selecting the correct section IDs based on the provided facts and policy, even when section names may not directly indicate their required conditions. The agent must analyze the five facts (cohort_training, company_equipment, cross_city_move, support_requested, normally_remote) and apply the policy to determine which sections are required. For example, adding section 'e' (Relocation support) was rewarded in both cases where company_equipment was true, regardless of support_requested. Similarly, sections like 'f' (Remote access) may depend on normally_remote being true. The agent must avoid assumptions based on section names and strictly follow the policy, checking each catalog entry independently against the facts. The task requires appending required IDs one at a time, ensuring no duplicates or missing sections, and submitting only when the draft contains all required IDs exactly once.

## OL01-013

The L1 skill involves adding section 'f' (Remote access) when company_equipment is true, as observed in most rewarded cases. However, two counterexamples show that 'f' is not always required when normally_remote is true without company_equipment, indicating uncertainty. The rule remains partially uncertain due to these contradictions.

## OL01-014

The L1 skill involves adding 'a' (Appointment) universally, 'c' (Training schedule) for cohort_training, 'd' (Equipment handover) for company_equipment, 'e' (Relocation support) for support_requested, and 'f' (Remote access) for normally_remote. 'x' (Referral award) is added only when cross_city_move is true, as counterexamples show it is incorrectly added when cross_city_move is false. 'y' (Anniversary benefit) is not consistently triggered by available evidence. Success requires including all fact-dependent sections without adding 'x' when cross_city_move is false, as seen in cases like R02 (a, c, x) and R03 (a, b, f, x, y).

## OL01-015

When the employee has requested relocation support (support_requested is true), the 'y' (Anniversary benefit) section is required. This is evidenced by multiple successful cases where 'y' was added when support_requested was true, indicating a direct correlation between the request for relocation support and the inclusion of the Anniversary benefit section in the onboarding process.

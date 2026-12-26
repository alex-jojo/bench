# Onboarding Section Selection

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Onboarding-configuration: Select required sections for new employee onboarding based on five defined facts and company policy.

## Possible Strategies
Use the five facts to evaluate each catalog section independently against the company's policy, which may not align with intuitive assumptions about section requirements.

## Retrieved Lessons
- multi-select-ol12-r17: Emphasizes strict adherence to policy over intuitive assumptions about section requirements
- multi-select-ol12-r09: Highlights the importance of evaluating each section independently
- multi-select-ol12-r03: Focuses on section selection based on explicit factual triggers

## Execution Checklist
1. Parse the five facts from the work order:
   - cohort_training = false
   - company_equipment = false
   - cross_city_move = true
   - support_requested = true
   - normally_remote = false

2. Evaluate each catalog section:
   - **a (Appointment)**: Always required for new hires (based on r04 and r17)
   - **e (Relocation support)**: Required when support_requested is true (based on r09 and r03)
   - **x (Referral award)** and **y (Anniversary benefit)**: Required when cross_city_move and support_requested are both true (based on r17)

3. Add required sections one at a time using `add_section(section)`.

4. Submit when all required sections are selected using `submit()`.

## Cautions
- Do not assume sections are required based on name matching alone; always verify against the policy.
- Avoid adding sections not explicitly triggered by the facts.
- Ensure no duplicate sections are added.

Current observations and environment feedback always override this skill.
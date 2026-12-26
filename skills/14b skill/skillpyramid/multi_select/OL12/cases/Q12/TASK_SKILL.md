# Onboarding Section Selector

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Multi-select decision-making for onboarding work orders based on employee facts and company policy

## Possible Strategies
Map each fact to catalog entries using explicit policy rules, checking dependencies between facts and section requirements

## Retrieved Lessons
- From multi-select-ol12-r09: Relocation support (e) is required when support_requested is true, regardless of cross_city_move
- From multi-select-ol12-r17: Appointment (a) is required for new roles, and cross_city_move + support_requested can trigger non-obvious sections
- From multi-select-ol12-r03: Training schedule (c) and equipment handover (d) are required when their corresponding facts are true
- From multi-select-ol12-r20: Cross_city_move alone can trigger relocation support (e), and company_equipment can trigger remote access (f)

## Execution Checklist
1. Check if support_requested is true → add section e (Relocation support)
2. Check if normally_remote is true → add section f (Remote access)
3. Check if cohort_training is true → add section c (Training schedule)
4. Check if company_equipment is true → add section d (Equipment handover)
5. Check if new role (implied by task) → add section a (Appointment)
6. Exclude sections not directly tied to facts (b, x, y)

## Cautions
- Do not assume section requirements based solely on name similarity
- Verify each section against the five facts and reference material
- Some sections (like a) may be required by policy even if not explicitly tied to a fact
- Avoid adding sections like x (Referral award) or y (Anniversary benefit) without explicit fact support

Current observations and environment feedback always override this skill.
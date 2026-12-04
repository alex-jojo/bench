# Onboarding Section Inclusion

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Document-generation for onboarding letters, ensuring required sections are included based on employee profile attributes.

## Possible Strategies
1. Evaluate each catalog section against the five flags (cohort_training, company_equipment, cross_city_move, support_requested, normally_remote) using the company's fixed inclusion policy.
2. Write sections with correct fields from work_order.reference.
3. Submit when all required sections are correctly included.

## Retrieved Lessons
- Sections **a** (position/start date) and **b** (contact details) are **always required** (multi-select-ol09-r14).
- Section **d** (handover method/date) is required **only when** `company_equipment` is **true** (multi-select-ol09-r14).
- Section **c** (training details) is required **only when** `cohort_training` is **true** (multi-select-ol09-r08).
- `support_requested: true` does **not** trigger relocation sections when `cross_city_move: false` (multi-select-ol09-r15).

## Execution Checklist
1. **Always include** sections **a** and **b** with fields from `work_order.reference.position`, `work_order.reference.start_date`, `work_order.reference.contact_name`, and `work_order.reference.contact_email`.
2. **Include section d** only if `company_equipment: true` (not required here).
3. **Include section c** only if `cohort_training: true` (not required here).
4. **Exclude** sections related to relocation support (`relocation_contact`, `relocation_deadline`) when `cross_city_move: false` (even if `support_requested: true`).
5. **Do not include** sections for referral codes (`referral_code`) when `support_requested: true` and `cross_city_move: false` (per multi-select-ol09-r02).
6. **Verify** all field values are copied directly from `work_order.reference`.

## Cautions
- Incorrect field values invalidate sections even if the right ID is used.
- A single example cannot confirm universal rules; always verify against the current work_order.flags.
- Avoid adding sections tied to unmet conditions (e.g., `cross_city_move: false` excludes relocation-related fields).

Current observations and environment feedback always override this skill.
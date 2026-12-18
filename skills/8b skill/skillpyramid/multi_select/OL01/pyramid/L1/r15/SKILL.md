---
name: multi-select-ol01-r15
description: |
  Cross-City Move Triggers Specific Sections
---

# Cross-City Move Triggers Specific Sections

## Purpose
Identifies and adds required sections for employees moving across cities during onboarding.

## When to Use
When "cross_city_move = true" in the work order, ensuring appropriate sections are included for cross-city onboarding.

## Inputs / Expected Context
- Employee attributes: cross_city_move, support_requested, company_equipment
- Work order requiring onboarding sections

## Workflow
1. [reuse skill: appointment-scheduling | when: onboarding workflow | provides: Appointment (a)]
2. Check if `cross_city_move = true` to trigger section 'f' (Remote Access)
3. Automatically include sections 'x' (Referral Award) and 'y' (Anniversary Benefit) for all onboarding workflows
4. Exclude section 'e' (Relocation Support) if `support_requested = false`

## Verification
- Confirm section "a" is added via appointment-scheduling
- Validate sections 'f', 'x', and 'y' are included when `cross_city_move = true`
- Ensure section 'e' is omitted when `support_requested = false`

## Constraints / Guardrails
- Must include 'x' and 'y' in all onboarding workflows
- Cannot include 'e' unless `support_requested = true`
- Requires valid employee attributes for section triggering

## Output
- Work order draft containing sections "a", "f", "x", and "y" when `cross_city_move = true`
- Excludes section "e" when `support_requested = false`

---
name: multi-select-ol06-r03
description: |
  Skill for preparing onboarding letters with conditional sections based on employee attributes, reusing core employee details
---

# Multi-Select Onboarding Letter Preparation

## Purpose
Generates onboarding letters with conditional sections based on employee attributes while reusing foundational sections for core employee details.

## When to Use
When preparing an onboarding letter for an employee with attributes that determine conditional sections (e.g., relocation support, remote work status).

## Inputs / Expected Context
- Employee's position and start date (handled by reused skill)
- Employee's contact name and email address (handled by reused skill)
- Boolean attributes: normally_remote, support_requested, company_equipment, cross_city_move

## Workflow
1. [reuse skill: core-employee-details | when: position/start date and contact info | provides: sections a and b]
2. If support_requested is true, include section e (relocation details)
3. If normally_remote is true, include section f (access slot)
4. If company_equipment is true, include section g (equipment details)
5. If cross_city_move is true, include section h (move coordination)

## Verification
Confirm all required sections are present exactly once. Validate conditional sections match attribute values. Ensure no duplicate sections from reused skill.

## Constraints / Guardrails
- Cannot duplicate sections from reused skill
- Must follow exact field naming and values from referenced skill
- Conditional sections must align with attribute states
- No modifications to foundational sections a and b

## Output
A complete onboarding letter with essential sections and conditional sections based on employee attributes

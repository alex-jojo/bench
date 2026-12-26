---
name: multi-select-ol06-r18
description: |
  Provisional Skill: Onboarding Letter Section Inclusion Rules with Reuse
---

# Provisional Skill: Onboarding Letter Section Inclusion Rules  

## Purpose
Includes mandatory sections containing core employee details and conditional sections based on employee attributes, using a reusable foundation for essential sections.

## When to Use
When preparing an onboarding letter for any employee, leveraging foundational sections from a shared skill for consistency.

## Inputs / Expected Context
- Employee's position and start date
- Employee's contact name and email address
- Attribute values for conditional section inclusion

## Workflow
1. [reuse skill: core-employee-details | when: foundational details required | provides: position, start date, contact name, email]
2. Include **section d (Handover Method & Date)** if `company_equipment` is true
3. Include **section e (Relocation Contact & Deadline)** if `support_requested` is true
4. Ensure no duplicates of any sections in the draft

## Verification
Confirm all required sections are present with correct field values. Duplicates invalidate the draft.

## Constraints / Guardrails
- Sections must be included exactly once
- Conditional sections only add when attribute criteria are met
- Must not omit foundational sections under any circumstances

## Output
A complete onboarding letter containing essential and conditional sections with accurate employee information

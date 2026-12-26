---
name: onboarding-section-selection-policy
description: |
  Select onboarding sections based on employee facts using a structured evaluation process
---

# Onboarding Section Selection Policy

## Purpose
Determine required onboarding sections (a-y) by systematically evaluating five factual conditions about the employee.

## When to Use
During onboarding work order creation when selecting required sections from the catalog.

## Inputs / Expected Context
- cohort_training (bool)
- company_equipment (bool)
- cross_city_move (bool)
- support_requested (bool)
- normally_remote (bool)

## Workflow
1. Evaluate each of the five factual conditions
2. Check each catalog entry against the policy rules
3. Include sections that match the policy requirements for the observed facts
4. Exclude sections that contradict the facts or lack policy justification
5. Verify selections against the catalog and policy to ensure completeness

## Verification
Confirm that all required sections are included based on explicit fact-policy mappings and no sections are included without policy justification.

## Constraints / Guardrails
- Never assume section requirements based on section names alone
- Always verify against explicit policy rules for each section
- Exclude sections not directly tied to the five factual conditions
- Maintain strict separation between fact evaluation and section inclusion logic

## Output
A complete and valid set of required section IDs (a-y) that satisfy the policy based on the employee's factual conditions.

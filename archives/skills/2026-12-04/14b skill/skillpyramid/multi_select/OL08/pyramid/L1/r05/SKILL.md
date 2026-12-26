---
name: multi-select-ol08-r05
description: |
  Provisional Skill: Section Inclusion Based on Flags (Delegates to Shared Logic)
---

# Section Inclusion Based on Flags

## Purpose
Determine required onboarding letter sections by delegating flag evaluation to shared logic, then apply context-specific workflows for section population.

## When to Use
During onboarding letter generation when evaluating which sections to include based on the employee's work order attributes.

## Inputs / Expected Context
- Work order with attribute flags (cross_city_move, support_requested, normally_remote, cohort_training, company_equipment)
- Section inclusion policy rules mapping flags to required sections

## Workflow
[reuse skill: evaluate-flags-for-section-inclusion | when: flag evaluation needed | provides: list of required sections]
1. Delegate flag evaluation to shared logic to determine required sections (a, b, c, d, e, f)
2. Apply context-specific population rules for each section from work order data
3. Validate no duplicate sections are added
4. Compile final draft with required sections

## Verification
Confirm all required sections are included without duplicates by cross-referencing flag states with policy rules and checking draft for completeness. Verify reuse reference output matches expected section inclusion logic.

## Constraints / Guardrails
- Sections must be determined strictly by policy rules and flag states
- No duplicate sections allowed in final draft
- Always-required sections (a, b) must be included regardless of flags
- Section inclusion depends on at most two attributes per section

## Output
List of required section IDs (a, b, c, d, e, f) with their corresponding fields populated from the work order, based on evaluated flag states and inclusion rules.

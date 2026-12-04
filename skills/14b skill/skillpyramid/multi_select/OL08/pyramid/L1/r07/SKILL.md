---
name: multi-select-ol08-r07
description: |
  Onboarding Section Inclusion Rules (Delegates to Shared Evaluation Logic)
---

# Onboarding Section Inclusion Rules

## Purpose
Determine required sections for onboarding letters by delegating flag evaluation to shared logic, with context-specific applicability constraints.

## When to Use
When processing work orders where support_requested and normally_remote flags are explicitly set, and other flags (cohort_training, company_equipment) do not trigger section inclusion.

## Inputs / Expected Context
- Work order with attribute flags (support_requested, normally_remote, cross_city_move, cohort_training, company_equipment)
- Section inclusion policy rules mapping flags to required sections

## Workflow
1. [reuse skill: evaluate-flags-for-section-inclusion | when: flag evaluation needed | provides: section inclusion list]
2. Apply contextual constraints: 
   - Only consider support_requested and normally_remote flags for section inclusion
   - Exclude cohort_training and company_equipment flags from triggering sections
3. Validate output against applicability rules (only applies when support_requested/normally_remote are set)

## Verification
Confirm output matches trajectory R07 inclusions (sections a, b, e, f) when support_requested=true and normally_remote=true, with exclusions for other flags.

## Constraints / Guardrails
- Only applies to work orders with explicitly set support_requested/normally_remote flags
- Explicitly excludes cohort_training and company_equipment from triggering sections
- Must not include sections c (training) or d (equipment) under any conditions

## Output
List of required section IDs (a, b, e, f) determined through shared evaluation logic, filtered by contextual constraints.

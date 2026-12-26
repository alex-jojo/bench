---
name: onboarding-section-policy-logic
description: |
  Determine required onboarding sections (a–y) by evaluating employee attributes against explicit policy rules, combining abstract schema design and concrete selection workflow
---

# Onboarding Section Policy Logic

## Purpose  
Select onboarding sections based on five employee attributes (cohort_training, company_equipment, cross_city_move, support_requested, normally_remote) using explicit policy rules, combining both abstract schema design and concrete implementation logic while preserving lower-level skill independence.

## When to Use  
When creating a unified policy framework that encapsulates both the abstract schema for section selection and the concrete workflow for applying policy rules to employee attributes.

## Inputs / Expected Context  
- Five defined employee attributes:  
  - `cohort_training` (bool)  
  - `company_equipment` (bool)  
  - `cross_city_move` (bool)  
  - `support_requested` (bool)  
  - `normally_remote` (bool)  
- Catalog of sections (a–y) with names and descriptions  
- Policy constraints: sections are determined by facts, not names; avoid assumptions based on section names  

## Workflow  
1. **Define abstract schema** for section selection by identifying attribute dependencies (e.g., `support_requested` triggers "Relocation support" (e)) and decomposing policy rules into conditional logic.  
2. **Implement concrete selection** by evaluating each attribute against policy rules, applying conditional logic to determine required sections (e.g., include "Relocation support" (e) if `support_requested` is true).  
3. **Exclude sections** not mandated by the facts (e.g., avoid "Referral award" (x) unless explicitly justified).  
4. **Handle policy exceptions** where sections may be included by default or based on unstated rules (e.g., "Appointment" (a) may be universally required).  
5. **Preserve lower-level skills** as standalone implementations of this abstract-concrete framework, ensuring they remain valid and non-conflicting.  
6. **Submit the draft** containing only the required sections, ensuring no duplicates or omissions.  

## Verification  
- Confirm the merged skill aligns with both abstract schema design and concrete selection logic from original skills.  
- Ensure no lower-level skills are merged or replaced, maintaining their individual validity.  
- Validate that the policy rules correctly determine required sections (e.g., "Remote access" (f) is conditionally required based on `normally_remote`).  
- Verify that sections are determined by facts, not names (e.g., "Anniversary benefit" (y) is not included unless explicitly tied to a fact).  

## Constraints / Guardrails  
- **Do not merge** lower-level skills into a single canonical rule.  
- **Avoid assuming** section relevance based on names (e.g., "Anniversary benefit" (y) is not inherently tied to `cross_city_move`).  
- **Maintain policy fidelity** (e.g., "Training schedule" (c) may be excluded when `cohort_training` is false, even if it seems intuitive to include it).  
- **Preserve both abstract and concrete logic** in the merged skill without replacing original implementations.  

## Output  
A unified policy framework that encapsulates both the abstract schema for section selection and the concrete workflow for applying policy rules, enabling consistent application across all provisional skills while preserving their individual implementations.

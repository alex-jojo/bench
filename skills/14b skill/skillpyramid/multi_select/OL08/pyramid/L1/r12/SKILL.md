---
name: multi-select-ol08-r12
description: |
  Provisional Skill: Section Inclusion Based on Attributes (Delegates to Shared Evaluation Logic)
---

### Provisional Skill: Section Inclusion Based on Attributes

**Observed Inclusion Rules (Confirmed by Trajectory R12):**
- **Section a (Position & Start Date):** Always required, regardless of attributes.
- **Section b (Contact Info):** Always required, regardless of attributes.
- **Section c (Training Details):** Required when `cohort_training` is **true**.
- **Section e (Relocation Info):** Required when `cross_city_move` is **true**.
- **Section f (Access Slot):** Required when `normally_remote` is **false** (as in this case, `normally_remote` is false, and the section was included).

**Unresolved Alternatives:**
- **Section d (Company Equipment):** Not included in R12, though `company_equipment` is **true**. This suggests either:
  - The section is **not conditionally required** (e.g., always optional), or
  - The section's inclusion depends on **other attributes** (e.g., `support_requested` or `relocation_deadline`), which were not tested here.

**Evidence-Ruled-Out Possibilities:**
- **Section f (Access Slot) is not required when `normally_remote` is true.** This is supported by the inclusion of section f in R12 when `normally_remote` is false. However, this does **not** confirm that section f is **always** required when `normally_remote` is false (only that it was included in this case).

**Untested Possibilities:**
- Whether sections like **d (Company Equipment)** are required when `company_equipment` is true. The absence of section d in R12 (despite `company_equipment` being true) leaves this unresolved. No evidence confirms or denies its inclusion in such cases.

**Key Constraint:**
- A single example (R12) cannot establish **always/never** rules. For instance, while section c was included when `cohort_training` was true, this does not confirm it is **always** required in such cases. Alternative explanations (e.g., conditional on other attributes) remain possible.

# Section Inclusion Based on Attributes

## Purpose
Determine which onboarding letter sections are required based on attribute flags (cross_city_move, support_requested, normally_remote, etc.) and predefined inclusion policies, leveraging a shared evaluation logic.

## When to Use
During onboarding letter generation when evaluating which sections to include based on the employee's work order attributes.

## Inputs / Expected Context
- Work order with attribute flags (cross_city_move, support_requested, normally_remote, cohort_training, company_equipment)
- Section inclusion policy rules mapping flags to required sections

## Workflow
[reuse skill: evaluate-flags-for-section-inclusion | when: evaluating work order flags against section inclusion rules | provides: list of required section IDs]
7. Validate no duplicate sections are added
8. Compile final list of required sections

## Verification
Confirm all required sections are included without duplicates by cross-referencing flag states with policy rules and checking draft for completeness.

## Constraints / Guardrails
- Sections must be determined strictly by policy rules and flag states
- No duplicate sections allowed in final draft
- Always-required sections (a, b) must be included regardless of flags
- Section inclusion depends on at most two attributes per section

## Output
List of required section IDs (a, b, c, d, e, f) with their corresponding fields populated from the work order, based on evaluated flag states and inclusion rules.

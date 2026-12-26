# Onboarding Section Inclusion Policy

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Document-generation-policy for onboarding letters, evaluating catalog sections against work order flags using conditional rules derived from provisional multi-select skills, prioritizing sections triggered by support_requested=true.

## Possible Strategies
1. Parse work order flags and reference data
2. Apply section inclusion rules based on attribute combinations
3. Validate field values against reference data
4. Assemble draft with required sections

## Retrieved Lessons
- **multi-select-ol06-r20** confirms sections a and b are always required. Section e is included when `support_requested: true`, and section f when `normally_remote: false`.
- **multi-select-ol06-r14** clarifies section e should be excluded if `cross_city_move: false` (which is the case here) but contradicts with r20's rule. Task success in r20 indicates section e is included when `support_requested: true` regardless of `cross_city_move`.
- **onboarding-section-inclusion-policy** provides framework for attribute-based section evaluation, emphasizing strict adherence to conditional rules from narrower skills.

## Execution Checklist
- Always include sections a (position/start date) and b (contact details) as they are unconditionally required.
- Include section e (relocation info) if `support_requested: true` (current profile: true).
- Include section f (access slot) if `normally_remote: false` (current profile: false).
- Exclude section d (equipment info) as `company_equipment: false` and no explicit rule links handover fields to section inclusion.
- Verify all included sections have required fields from reference data (e.g., position, contact name, relocation contact, access slot).

## Cautions
- Must avoid duplicate sections (invalidates letter).
- Ensure field-value consistency with reference data (e.g., use `handover_method` and `handover_date` only if explicitly required).
- Respect the 12-call episode limit by writing sections in one pass without edits.
- Do not assume flag-based exclusions without explicit policy confirmation (e.g., `cross_city_move` does not override `support_requested` for section e).

Current observations and environment feedback always override this skill.
# Onboarding Section Inclusion Policy

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Guides the inclusion of onboarding letter sections based on employee attributes (cohort_training, company_equipment, cross_city_move, support_requested, normally_remote) and work order flags, ensuring sections are added only when required by policy or explicit attributes.

## Possible Strategies
1. **Always-required sections**: Include position/start date (section a) and contact info (section b) regardless of attributes.
2. **Attribute-specific sections**: 
   - Include training session (section c) if cohort_training is true.
   - Include access slot (section f) if normally_remote is true.
3. **Conditional inclusion**: 
   - Include handover method (section d) if support_requested is true.
   - Include relocation details (section e) if cross_city_move is true or support_requested is true.
4. **Policy prioritization**: Sections are included only when explicitly required by attributes or policy rules.

## Retrieved Lessons
- **attribute-based-onboarding-section-inclusion-policy**: Maps attributes to sections (e.g., cohort_training → section c, normally_remote → section f).
- **multi-select-ol09-r18**: Prioritizes work order flags (e.g., cohort_training → section c, normally_remote → section f).
- **multi-select-ol09-r15**: Defines rules for section inclusion (e.g., support_requested → section d, cross_city_move → section e).

## Execution Checklist
1. **Check always-required sections**:
   - Include section a (position/start date) with fields from reference data.
   - Include section b (contact info) with fields from reference data.
2. **Check attribute-specific sections**:
   - If cohort_training is true → include section c (training session/date).
   - If normally_remote is true → include section f (access slot).
3. **Check conditional sections**:
   - If support_requested is true → include section d (handover method/date).
   - If cross_city_move is true → include section e (relocation contact/deadline).
4. **Exclude sections not required by attributes or policy**:
   - Do not include section e if cross_city_move and support_requested are false.
   - Do not include section x (referral code) unless explicitly required by policy.

## Cautions
- **Field accuracy**: Ensure all section fields match the reference data.
- **No duplicates**: Include each section exactly once.
- **Policy alignment**: Only include sections mandated by attributes or policy rules.
- **Unresolved cases**: If an attribute (e.g., company_equipment) does not explicitly require a section, exclude it unless the reference data explicitly mandates it.

Current observations and environment feedback always override this skill.
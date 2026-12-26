# Onboarding Section Inclusion Logic

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Document-generation for onboarding letters, selecting required sections based on employee attributes and reference data

## Possible Strategies
Evaluate each catalog section against predefined rules tied to employee attributes (normally_remote, cross_city_move, etc.) using evidence from historical attempts.

## Retrieved Lessons
- **multi-select-ol03-r02** confirms sections a (position/start date) and b (contact info) are always required, while section f (access slot) is required when `normally_remote` is true.
- **multi-select-ol03-r15** validates that sections a and b are universal requirements, and section e (relocation) requires both `cross_city_move` and `support_requested` to be true.
- **multi-select-ol03-r12** indicates section f (access slot) is triggered by `normally_remote` status.

## Execution Checklist
1. Parse employee attributes from work_order.flags
2. Include **section a** (position, start_date) using reference data
3. Include **section b** (contact_name, contact_email) using reference data
4. Include **section f** (access_slot) if `normally_remote` is true
5. Exclude sections d (handover), e (relocation), and x (referral code) as their conditions are not met
6. Call `write_section` for each required section with exact field values from reference
7. Submit when all required sections are correctly included

## Cautions
- Strictly follow the company's fixed policy for section inclusion to avoid extra/duplicate sections
- Verify field values directly from reference data to ensure accuracy
- Do not include untested sections (e.g., benefit details) unless their inclusion rules are explicitly confirmed
- If `normally_remote` is false, section f must be excluded

Current observations and environment feedback always override this skill.
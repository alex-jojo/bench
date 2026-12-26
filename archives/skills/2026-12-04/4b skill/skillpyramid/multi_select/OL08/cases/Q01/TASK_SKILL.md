# Onboarding Letter Section Selection

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine which onboarding letter sections to include based on employee attributes and work order flags, ensuring correct field values are used.

## Possible Strategies
1. Identify always-required sections (e.g., position/start date, contact info).
2. Map flags to section requirements using policy guidelines.
3. Validate field values against reference data.

## Retrieved Lessons
- **Always-required sections**: Position/start date (section a), contact info (section b) are always included regardless of flags.
- **Flag-based requirements**: Sections like handover (d), relocation (e), and access slot (f) are required based on specific flags (company_equipment, support_requested, normally_remote).
- **Policy constraints**: Sections are required only if tied to attributes or explicitly mandated.

## Execution Checklist
1. **Section a (Position/Start Date)**: Always required. Use "Project Analyst" and "2027-01-11".
2. **Section b (Contact Info)**: Always required. Use "Sam Dale" and "sam.dale@example.org".
3. **Section d (Handover)**: Required if `company_equipment` is true. In this case, `company_equipment` is false, so skip.
4. **Section e (Relocation)**: Required if `support_requested` is true. Here, `support_requested` is false, so skip.
5. **Section f (Access Slot)**: Required if `normally_remote` is true. Since `normally_remote` is false, skip.
6. **Section c (Training)**: Required if `cohort_training` is true. Here, `cohort_training` is false, so skip.
7. **Section g (Benefit)**: Not required unless tied to flags. No flag directly links to this section.

## Cautions
- Ensure no duplicate sections.
- Verify field values match reference data.
- Follow policy rules for required sections.
- Do not include sections not explicitly required by flags or always-required rules.
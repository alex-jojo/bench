# Onboarding Section Selection

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Select required onboarding sections based on employee attributes and work order flags, ensuring compliance with company policy.

## Possible Strategies
1. Check the `support_requested` flag to determine if relocation support is needed
2. Verify equipment issuance status through `company_equipment` flag
3. Evaluate remote work status via `normally_remote` flag
4. Consider cross-city moves using `cross_city_move` flag
5. Prioritize sections directly tied to explicit facts

## Retrieved Lessons
- When `support_requested` is true, section 'e' (Relocation support) is required
- Section 'd' (Equipment handover) depends on `company_equipment` being true
- Section 'f' (Remote access) depends on `normally_remote` being true
- Section 'a' (Appointment) may be required by default but lacks explicit policy linkage
- Sections 'x' and 'y' should be excluded unless explicitly mandated by policy

## Execution Checklist
1. Check if `support_requested` is true → Add section 'e'
2. Verify `company_equipment` status → Add section 'd' if true
3. Confirm `normally_remote` status → Add section 'f' if true
4. Ensure no duplicate sections are added
5. Submit when all required sections are included exactly once

## Cautions
- Do not assume name-based requirements
- Verify fact dependencies for each catalog entry
- Avoid adding sections not directly tied to explicit facts
- The policy may require additional sections not covered by current facts

Current observations and environment feedback always override this skill.
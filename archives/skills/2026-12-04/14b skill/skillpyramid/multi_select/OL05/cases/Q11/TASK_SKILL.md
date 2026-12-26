# Onboarding Letter Section Inclusion

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Conditional document composition for employee onboarding letters based on attribute-driven section inclusion rules

## Possible Strategies
1. Evaluate each catalog section against the employee's attributes using the company's inclusion policy
2. When sections are required, extract field values from work_order.reference
3. Append sections to draft using write_section() with exact field mappings
4. Submit when all required sections are correctly included

## Retrieved Lessons
- Section inclusion rules often involve combinations of cross_city_move, company_equipment, and normally_remote attributes
- When cross_city_move is true, relocation support sections are typically required if support_requested is also true
- Company_equipment being true usually requires equipment issuance sections (but not always explicitly tested)
- Normally_remote employees often require remote work arrangement sections

## Execution Checklist
1. **Always include** sections a (position/start date) and b (contact info) as they are required regardless of attributes
2. **Include section d** (handover method/date) when:
   - `normally_remote` is true (currently true)
   - OR `company_equipment` is true (currently true)
3. **Include section f** (access slot) when `training_date` is specified in reference (currently "2027-03-23")
4. **Exclude section e** (relocation support) when `support_requested` is false (currently false) even if `cross_city_move` is true
5. **Do not include** sections for equipment issuance or training details unless explicitly required by attribute combinations (not triggered here)
6. Use write_section() with exact field mappings from work_order.reference for each required section
7. Call submit() only when all required sections are correctly included with no duplicates

## Cautions
- Always validate field values against work_order.reference to avoid errors
- Never include sections that are not required by the inclusion policy
- Duplicate sections will result in zero credit
- Ensure all required sections are included based on attribute combinations
- The absence of `support_requested: true` explicitly excludes relocation support sections even with `cross_city_move: true`

Current observations and environment feedback always override this skill.
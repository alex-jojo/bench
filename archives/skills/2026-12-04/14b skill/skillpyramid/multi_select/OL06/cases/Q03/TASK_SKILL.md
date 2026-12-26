# Onboarding Section Inclusion Policy

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Document-generation-policy for onboarding letters, determining which sections to include based on work order flags and reference data fields

## Possible Strategies
1. Always include sections a (position/start date) and b (contact info) as per multi-select-ol06-r20
2. Include section d (handover method/date) when company_equipment is true (per multi-select-ol06-r01)
3. Exclude sections e (relocation info) and f (access slot) as their triggering flags (support_requested and normally_remote) are false
4. Verify all included sections have required fields from work_order.reference

## Retrieved Lessons
- **onboarding-section-inclusion-policy**: Core logic for section inclusion decisions
- **multi-select-ol06-r20**: Rules for equipment-related sections (section d inclusion when company_equipment is true)
- **multi-select-ol06-r14**: Confirms sections a and b are always required regardless of flags

## Execution Checklist
1. Parse work_order.flags: 
   - company_equipment: true (triggers section d)
   - support_requested: false (excludes section e)
   - normally_remote: false (excludes section f)
2. Write required sections with correct fields:
   - Section a: position="Office Coordinator", start_date="2027-01-25"
   - Section b: contact_name="Robin Hale", contact_email="robin.hale@example.org"
   - Section d: handover_method="courier delivery", handover_date="2027-01-22"
3. Verify no duplicate sections are added
4. Call submit() when all required sections are correctly included

## Cautions
- Must strictly follow field-value mapping from reference data
- Duplicate sections or missing fields result in failure
- Do not include sections e or f as their triggering flags are false
- Ensure section d is only included when company_equipment is true

Current observations and environment feedback always override this skill.
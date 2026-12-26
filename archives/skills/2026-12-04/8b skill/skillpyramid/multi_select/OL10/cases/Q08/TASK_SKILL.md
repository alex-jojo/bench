# Onboarding Letter Preparation for OL10

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Prepare an onboarding letter by selecting required sections based on employee attributes and including correct fields from the reference material.

## Possible Strategies
1. Identify required sections using attribute-based rules
2. Extract correct field values from reference material
3. Ensure all required sections are included with accurate data
4. Submit the completed letter

## Retrieved Lessons
- **Always Required Sections**: 
  - Section a (Position, Start Date) and section b (Contact Name, Email) are always included regardless of flags.
  - *Evidence:* Trajectory R16 and R03 show these sections are consistently included in successful attempts.

- **Conditional on `support_requested = true`**:
  - Section d (Handover Method, Date) is required when `support_requested` is true, even if `cross_city_move` is false.
  - *Evidence:* Trajectory R03 includes section d when `support_requested` is true and `cross_city_move` is false.

- **Excluded Sections**:
  - Section e (Relocation Contact, Deadline) is only required when `cross_city_move` is true. Since it's false here, this section is excluded.
  - Section c (Training Session, Date) and section f (Benefit Name) are not required under current flags.

## Execution Checklist
1. **Write Section a** with fields: 
   - Position: "Design Assistant"
   - Start Date: "2027-03-01"
2. **Write Section b** with fields: 
   - Contact Name: "Casey Moss"
   - Contact Email: "casey.moss@example.org"
3. **Write Section d** with fields: 
   - Handover Method: "desk pickup"
   - Handover Date: "2027-02-27"
4. **Submit** the draft after all required sections are included with correct fields

## Cautions
- Ensure no duplicates of sections a, b, or d
- Verify all fields match the reference data exactly
- Do not include sections c, e, or f as they are not required under current flags
- Reserve one call to submit the final letter

Current observations and environment feedback always override this skill.
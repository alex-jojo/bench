# Onboarding Section Inclusion Policy

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Document-generation-policy for onboarding letters, determining required sections based on work order flags and reference data fields using conditional rules derived from historical observations.

## Possible Strategies
1. **Always include sections a and b** (position/start date, contact info) as per multi-select-ol06-r20 and multi-select-ol06-r14.
2. **Include section f (access slot)** when `normally_remote` is **true**, based on multi-select-ol06-r08 and multi-select-ol06-r14.
3. **Exclude section e (relocation info)** when `support_requested` is **false**, as confirmed in multi-select-ol06-r10 and multi-select-ol06-r14.
4. **Exclude conditional sections** (c, d, g, x) when their triggering flags are **false** and no corresponding fields exist in reference data.

## Retrieved Lessons
- **multi-select-ol06-r20** confirms sections a and b are always required.
- **multi-select-ol06-r08** establishes that section f is included when `normally_remote` is true.
- **multi-select-ol06-r10** shows section e is excluded when `support_requested` is false.
- **multi-select-ol06-r14** validates that section f is required for normally remote employees.

## Execution Checklist
1. **Check work_order.flags** for `normally_remote`, `support_requested`, and other attributes.
2. **Write section a** with fields: position, start_date.
3. **Write section b** with fields: contact_name, contact_email.
4. **Write section f** if `normally_remote` is true, using access_slot from reference.
5. **Exclude sections e, c, d, g, x** as their conditions are not met.
6. **Call submit()** when all required sections are correctly appended.

## Cautions
- **Do not include sections not required by policy** (e.g., referral code, benefit info) unless explicitly mandated.
- **Verify field values exactly match reference data** to avoid reward loss.
- **Avoid duplicate sections**, as they invalidate the letter.
- **Confirm conditional rules** (e.g., `normally_remote` → section f) are applied correctly based on retrieved skills.

Current observations and environment feedback always override this skill.
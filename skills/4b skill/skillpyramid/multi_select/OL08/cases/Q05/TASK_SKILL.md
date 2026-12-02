# Onboarding Letter Section Selection

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine which onboarding letter sections are required based on employee attributes (cohort_training, normally_remote) and work order flags (company_equipment, cross_city_move, support_requested).

## Possible Strategies
1. **Cohort Training (true):** Include section `c` (training_session, training_date)
2. **Normally Remote (true):** Include section `f` (access_slot)
3. **Position and Start Date (always required):** Include section `a` (position, start_date)
4. **Contact Information (always required):** Include section `b` (contact_name, contact_email)
5. **Company Equipment (false):** Exclude section `d` (handover_method, handover_date)
6. **Cross-City Move (false) + Support Requested (false):** Exclude section `e` (relocation_contact, relocation_deadline)
7. **Referral Code (section `x`):** Not required as no attribute directly ties to it
8. **Benefit Name (section `g`):** Not required as no attribute directly ties to it

## Retrieved Lessons
- **multi-select-ol08-r06:** Normally_remote requires sections `a`, `b`, `d`, and `f`. However, company_equipment is false, so `d` is excluded.
- **multi-select-ol08-r20:** Cohort_training requires section `c`, and normally_remote requires section `f`.
- **multi-select-ol08-r02:** Cross_city_move and support_requested determine section `d` and `x`, but both are false here.

## Execution Checklist
1. **Check cohort_training:** True → Include section `c`
2. **Check normally_remote:** True → Include sections `a`, `b`, `f`
3. **Check company_equipment:** False → Exclude section `d`
4. **Check cross_city_move and support_requested:** Both false → Exclude sections `e` and `x`
5. **Verify all required sections (a, b, c, f) have correct fields from work order**

## Cautions
- Ensure no section is included for incorrect attributes
- Verify field values match work order data exactly
- Section `d` is excluded despite reference data because company_equipment is false
- Section `e` is excluded despite reference data because cross_city_move and support_requested are false
- Section `x` is excluded as no attribute directly ties to it
- Section `g` is excluded as no attribute directly ties to it

Current observations and environment feedback always override this skill.
# Onboarding Section Selection

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Select the required onboarding sections based on employee profile attributes and company policy.

## Possible Strategies
1. Check each catalog entry against the five provided facts to determine applicability.
2. Use the policy to determine if a section is required based on the facts, even if the name suggests otherwise.
3. Prioritize sections that are explicitly required by the facts and policy.

## Retrieved Lessons
- **Equipment handover (d)** is required because company_equipment = true.
- **Appointment (a)** and **Onboarding contact (b)** are required for onboarding processes.
- **Relocation support (e)** is required because cross_city_move = true, even if support_requested = false.
- **Remote access (f)** is required because normally_remote = true.

## Execution Checklist
- **add_section("a")**: Required for onboarding contact.
- **add_section("b")**: Required for onboarding contact.
- **add_section("d")**: Required because company_equipment is true.
- **add_section("e")**: Required because cross_city_move is true, regardless of support_requested.
- **add_section("f")**: Required because normally_remote is true.

## Cautions
- Policy may vary from surface-level expectations; always verify against fixed rules.
- Ensure that sections are only added if they are explicitly required by the facts and policy.
- Avoid including sections that are not required based on the provided facts.
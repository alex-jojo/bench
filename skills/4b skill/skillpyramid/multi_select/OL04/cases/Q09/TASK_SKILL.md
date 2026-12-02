# Onboarding Letter Section Inclusion Based on Employee Attributes

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Provides a structured framework for including onboarding letter sections based on employee attributes (cross_city_move, support_requested) and reference data, ensuring compliance with policy and reference catalog requirements.

## Possible Strategies
1. **Evaluate attributes**: Identify required sections based on employee attributes (cross_city_move, support_requested, normally_remote, company_equipment).
2. **Map fields**: Use reference data to populate section fields.
3. **Include/exclude sections**: Follow policy rules to determine which sections are required.
4. **Submit draft**: Call `submit()` after verifying all required sections are included with correct fields.

## Retrieved Lessons
- **onboarding-letter-section-inclusion-based-on-employee-attributes**: Section selection logic based on attributes.
- **multi-select-ol04-r08**: Attribute-based inclusion rules (e.g., cross_city_move = true → include handover method).
- **multi-select-ol04-r14**: Attribute-based inclusion rules (e.g., support_requested = true → include relocation details).

## Execution Checklist
1. **Check attributes**: 
   - `cross_city_move = true` → include handover method (section d).
   - `support_requested = true` → include relocation details (section e).
   - `normally_remote = false` → exclude access slot (section f).
   - `company_equipment = false` → exclude company equipment (section d).

2. **Map fields**:
   - Section a: `position = "Project Analyst"`, `start_date = "2027-03-08"`.
   - Section b: `contact_name = "Alex Reed"`, `contact_email = "alex.reed@example.org"`.
   - Section e: `relocation_contact = "Jo Vale"`, `relocation_deadline = "2027-03-15"`.
   - Section x: `referral_code = "REF-6043"`.

3. **Write sections**:
   - Call `write_section("a", {position: "Project Analyst", start_date: "2027-03-08"})`.
   - Call `write_section("b", {contact_name: "Alex Reed", contact_email: "alex.reed@example.org"})`.
   - Call `write_section("e", {relocation_contact: "Jo Vale", relocation_deadline: "2027-03-15"})`.
   - Call `write_section("x", {referral_code: "REF-6043"})`.

4. **Submit**:
   - Call `submit()` after verifying all required sections are included with correct fields.

## Cautions
- **Avoid duplicates**: Ensure each required section is included exactly once.
- **Verify fields**: Confirm all fields match reference data exactly.
- **Policy adherence**: Follow inclusion rules strictly (e.g., cross_city_move = true → include section d, but company_equipment = false → exclude section d).
- **Unresolved cases**: If attributes conflict (e.g., cross_city_move = true vs. company_equipment = false), prioritize policy rules over ambiguous scenarios.
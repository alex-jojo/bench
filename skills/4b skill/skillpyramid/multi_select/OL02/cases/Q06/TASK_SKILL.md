# Onboarding Letter Generation

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Generate an onboarding letter with required sections based on employee attributes and reference data.

## Possible Strategies
1. Identify required sections using attribute-based rules
2. Map reference data to section fields
3. Use write_section for each required section
4. Submit complete draft

## Retrieved Lessons
- Always include sections a (position, start_date) and b (contact_name, contact_email)
- Include section f (access_slot) when normally_remote is true
- Exclude sections based on attribute conditions

## Execution Checklist
1. Verify employee attributes: normally_remote = true
2. Map reference data to section fields:
   - Section a: position = "Design Assistant", start_date = "2027-02-15"
   - Section b: contact_name = "Sam Dale", contact_email = "sam.dale@example.org"
   - Section f: access_slot = "2027-02-15 09:30 UTC"
3. Call write_section for each required section
4. Submit complete draft

## Cautions
- Only include sections that match attribute conditions
- Ensure section fields match reference data
- Do not include duplicate sections
- Verify attribute values match work order flags
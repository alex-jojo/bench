# Onboarding Letter Preparation Skill

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Generate an onboarding letter with required sections based on employee attributes and reference data.

## Possible Strategies
1. Identify required sections using attribute-based policy
2. Extract field values from reference data
3. Write sections using write_section tool
4. Submit the completed letter

## Retrieved Lessons
- Always include sections a (position/start date) and b (contact details)
- Include section f (access slot) when normally_remote is true
- Exclude sections not triggered by attribute combinations
- Ensure no duplicate sections in the draft

## Execution Checklist
1. **Check normally_remote flag** - True in current observation
2. **Write section a** - Position: "Design Assistant", Start Date: "2027-02-15"
3. **Write section b** - Contact Name: "Sam Dale", Email: "sam.dale@example.org"
4. **Write section f** - Access Slot: "2027-02-15 09:30 UTC"
5. **Submit** - Final draft contains exactly three required sections with correct fields

## Cautions
- Do not include sections c, d, e, g, or h as they are not triggered by current attributes
- Verify all field values match reference data
- Ensure no duplicate sections are written
- Reserve one call for submission

Current observations and environment feedback always override this skill.
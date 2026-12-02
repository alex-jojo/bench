# Onboarding Letter Generation Skill

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Generate an onboarding letter with required sections based on employee attributes and reference data.

## Possible Strategies
1. Identify required sections using cross_city_move flag and other attributes
2. Map reference data fields to section requirements
3. Validate field values against reference data
4. Submit the letter with exactly one copy of each required section

## Retrieved Lessons
- When `cross_city_move` is true, sections a (position/start date), b (contact info), d (handover), and e (relocation) are required
- Always include sections a and b regardless of attributes
- Use exact reference values for all fields (e.g., "Chris Lane" for relocation_contact)
- Omit sections not required by attribute combinations (e.g., section f when normally_remote is false)

## Execution Checklist
1. Write section a with position "Project Analyst" and start date "2027-02-22"
2. Write section b with contact name "Robin Hale" and email "robin.hale@example.org"
3. Write section d with handover method "desk pickup" and date "2027-02-19"
4. Write section e with relocation contact "Chris Lane" and deadline "2027-03-01"
5. Submit the draft after all required sections are written

## Cautions
- Verify all fields match reference data exactly
- Avoid including sections not required by attribute combinations
- Prevent duplicate sections through strict validation
- Reserve submit call for final verification after all sections are correctly written

Current observations and environment feedback always override this skill.
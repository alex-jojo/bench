# Onboarding Section Selection

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Select exactly the sections required by policy based on the employee's attributes: company equipment, cross city move, and normally remote.

## Possible Strategies
1. Check if company will issue equipment (company_equipment = true) → require section **d** (Equipment handover)
2. Check if employee usually works remotely (normally_remote = true) → require section **f** (Remote access)
3. Verify no other sections are required based on the given facts

## Retrieved Lessons
- relocation-support-requirements: Section **e** (Relocation support) only applies when support_requested = true, which is not the case here

## Execution Checklist
- Check if company_equipment is true → Add section **d**
- Check if normally_remote is true → Add section **f**
- Confirm no other sections are required based on the facts
- Submit when all required sections are added

## Cautions
- Do not add section **e** (Relocation support) as support_requested is false
- Ensure no duplicates are added
- Submit only when all required sections are included

Current observations and environment feedback always override this skill.
# Onboarding Section Selector

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Policy-based multi-select for onboarding work orders based on employee facts

## Possible Strategies
Evaluate each catalog entry against the five defined facts using company policy rules, adding sections that meet criteria without assuming name-based requirements

## Retrieved Lessons
- multi-select-ol04-r15: Keywords "normally", "remote", "onboarding" suggest focus on remote work implications
- multi-select-ol04-r01-r05: Repeated emphasis on "normally" and "remote" indicates pattern recognition for remote-related sections

## Execution Checklist
1. Check if "Appointment" (a) is required: Always include for onboarding tasks
2. Check if "Onboarding contact" (b) is required: Always include for onboarding
3. Check if "Remote access" (f) is required: Include when normally_remote is true
4. Exclude "Equipment handover" (d): When company_equipment is false
5. Exclude "Relocation support" (e): When support_requested is false and cross_city_move is false
6. Exclude "Referral award" (x) and "Anniversary benefit" (y): No relevant facts

## Cautions
- Do not assume sections are required based solely on name matches
- Must strictly follow policy rules even if they contradict intuitive expectations
- Must evaluate each catalog entry independently

Current observations and environment feedback always override this skill.
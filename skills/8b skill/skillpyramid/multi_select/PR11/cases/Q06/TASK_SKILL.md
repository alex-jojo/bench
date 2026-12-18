# Supplier Application Review Process

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Review supplier applications by determining applicable checks based on public attributes, inspecting required checks, and submitting a report with findings and decision.

## Possible Strategies
1. Determine applicable checks using attribute-based rules
2. Inspect all applicable checks to gather findings and evidence
3. Submit a report with findings and decision (approve/request_changes)

## Retrieved Lessons
- Always inspect checks A (Entity Identity) and B (Account Ownership) regardless of attribute values
- Inspect check D (Platform Payment Authorization) when settlement_channel is platform
- Skip checks C, E, and F based on current attribute values (data_access: none, settlement_channel: platform, onsite_service: false)

## Execution Checklist
1. Inspect check A (Entity Identity) using `inspect("P1", "A")`
2. Inspect check B (Account Ownership) using `inspect("P1", "B")`
3. Inspect check D (Platform Payment Authorization) using `inspect("P1", "D")`
4. Submit report with findings and decision after completing all inspections

## Cautions
- Always complete all applicable checks even if defects are found
- Do not assume attribute relationships beyond explicitly stated rules
- Verify findings match inspection results before submission
- Reserve one call for final submission

Current observations and environment feedback always override this skill.
# Supplier Application Check Applicability Rules

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine applicable checks for supplier application review based on profile attributes (settlement_region, settlement_channel, data_access, onsite_service, supplier_tier) and submit findings.

## Possible Strategies
1. Identify checks that depend on the supplier's profile attributes
2. Execute applicable checks via inspect() function
3. Aggregate findings and evidence from inspections
4. Submit report with approve or request_changes decision

## Retrieved Lessons
- Check D (Platform payment authorization) applies when settlement_channel is platform
- Check E (Data processing terms) applies when data_access is personal or anonymous
- Check C (Direct settlement documents) only applies when settlement_channel is direct
- Check F (Onsite staff credentials) only applies when onsite_service is true
- Checks A and B may require further validation but are not explicitly tied to current attributes

## Execution Checklist
1. Use inspect() for check D (Platform payment authorization) since settlement_channel is platform
2. Use inspect() for check E (Data processing terms) since data_access is personal
3. Do not execute checks A, B, C, F as they are not applicable based on current profile attributes
4. Collect findings and evidence_id from each inspection
5. Submit report with applicable checks and decision based on findings

## Cautions
- Never assume check applicability without evaluating attributes
- Must use inspect() for each check to get findings
- Must reserve one call for final submission
- Must not execute checks for which attributes do not meet applicability conditions

Current observations and environment feedback always override this skill.
# Supplier Application Review Framework

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Review supplier applications by determining applicable checks based on attribute combinations, inspecting required documentation, and submitting a compliant report for premium-tier applications with personal data access and platform settlement.

## Possible Strategies
1. Use attribute-based rules to identify applicable checks
2. Inspect all always-required checks (A, B) first
3. Inspect conditional checks based on attribute values (D, E, F)
4. Complete all applicable checks regardless of findings
5. Submit findings with evidence IDs from successful inspections

## Retrieved Lessons
- Always inspect checks A (Entity Identity) and B (Account Ownership) first
- Platform settlement channel requires check D (Platform Payment Authorization)
- Personal data access requires check E (Data Processing Terms)
- Onsite service requires check F (Onsite Staff Credentials)
- Check C (Direct Settlement Documents) is mutually exclusive with D

## Execution Checklist
1. **Check A (Entity Identity)**: Call `inspect("P1","A")` to verify applicant name matches credential
2. **Check B (Account Ownership)**: Call `inspect("P1","B")` to compare entity IDs
3. **Check D (Platform Payment Authorization)**: Call `inspect("P1","D")` for platform settlement
4. **Check E (Data Processing Terms)**: Call `inspect("P1","E")` for personal data access
5. **Check F (Onsite Staff Credentials)**: Call `inspect("P1","F")` for onsite service
6. **Submit Report**: After all inspections, call `submit_report("P1",{checks:[...],decision:...})`

## Cautions
- Ensure checks C and D are not both applied (mutually exclusive)
- Complete all applicable checks even after defects (per policy)
- Use `request_changes` if any findings are defective
- Reserve one call for submission (12th call may submit)

Current observations and environment feedback always override this skill.
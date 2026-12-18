# Supplier Application Review Skill

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Systematically inspect checks A-F, determine applicability using attribute combinations, compile findings, and submit report with decision based on material review.

## Possible Strategies
1. Always execute Check A (Entity identity) first as mandatory prerequisite
2. Apply conditional checks based on attribute values:
   - Check C (Direct settlement documents) if settlement_channel = direct
   - Check F (Onsite staff credentials) if onsite_service = true
   - Check E (Data processing terms) if data_access ≠ none
   - Check B (Account ownership) if settlement_region = overseas
3. Collect findings and evidence IDs from all applicable checks
4. Submit report with findings and decision (approve/request_changes)

## Retrieved Lessons
- Check A is always required unconditionally (from multi-select-pr03-r17)
- Conditional checks depend on specific attribute values (from multi-select-pr03-r07)
- Must inspect all applicable checks before submitting report (from multi-select-pr03-r19)
- Evidence IDs must match inspection results (from multi-select-pr03-r12)

## Execution Checklist
1. Inspect Check A: Entity identity verification
   - Use `inspect("P1", "A")` to verify applicant name matches credential
   - Required for all applications

2. Inspect Check C: Direct settlement documents
   - Use `inspect("P1", "C")` since settlement_channel = direct
   - Verify document number, issuer verification, and validity

3. Inspect Check F: Onsite staff credentials
   - Use `inspect("P1", "F")` since onsite_service = true
   - Verify staff employer and credential validity

4. Check other conditional checks:
   - Skip Check B (Account ownership) - settlement_region = domestic
   - Skip Check D (Platform authorization) - settlement_channel = direct
   - Skip Check E (Data terms) - data_access = none

5. Submit report with findings:
   - Use `submit_report("P1", {checks: [...], decision: "approve"})`
   - Use "request_changes" if any check has defective finding

## Cautions
- Always execute Check A first before other checks
- Do not skip Check A or override its mandatory execution
- Conditional checks must follow specified attribute-based rules
- Current observations and environment feedback always override this skill
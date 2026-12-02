# Supplier Application Review Skill

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Review supplier applications by determining applicable checks based on attribute combinations, inspecting material facts, and submitting a compliant report with findings and decision.

## Possible Strategies
1. Identify applicable checks using attribute-based rules
2. Inspect all applicable checks to gather findings and evidence
3. Submit a report with findings and decision based on inspection results

## Retrieved Lessons
- Always inspect checks A (Entity identity) and B (Account ownership)
- Check D (Platform payment authorization) applies when settlement_channel is platform
- Check F (Onsite staff credentials) applies when onsite_service is true
- Check C (Direct settlement documents) is not required for platform settlements
- Check E (Data processing terms) is not required for data_access none

## Execution Checklist
1. **Inspect Check A** (Entity identity) - Always required
   - Use: `inspect("P1", "A")`
   - Expected finding: consistent (no identity mismatch)

2. **Inspect Check B** (Account ownership) - Always required
   - Use: `inspect("P1", "B")`
   - Expected finding: consistent (no ownership mismatch)

3. **Inspect Check D** (Platform payment authorization) - Required for platform settlements
   - Use: `inspect("P1", "D")`
   - Expected finding: consistent (valid authorization)

4. **Inspect Check F** (Onsite staff credentials) - Required for onsite service
   - Use: `inspect("P1", "F")`
   - Expected finding: consistent (valid credentials)

5. **Submit Report** - After inspecting all applicable checks
   - Use: `submit_report("P1", {checks: [...], decision: "approve"})`

## Cautions
- Always complete all applicable checks before submission
- Reserve one call for submit_report
- Check findings for defects (e.g., mismatches) that require request_changes
- No evidence links settlement_region or supplier_tier to check applicability

Current observations and environment feedback always override this skill.
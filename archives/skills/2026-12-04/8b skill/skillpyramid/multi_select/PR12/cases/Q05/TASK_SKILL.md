# Supplier Application Review Skill

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Review supplier applications by determining applicable checks based on attributes, inspecting required checks, and submitting a comprehensive report with findings and decision.

## Possible Strategies
1. Identify applicable checks using attribute combinations
2. Inspect each applicable check to obtain findings and evidence
3. Submit a report with all applicable checks and decision

## Retrieved Lessons
- Always inspect checks A and B (entity identity and account ownership)
- Inspect check C (direct settlement documents) when settlement_channel is direct
- Inspect check F (onsite staff credentials) when onsite_service is true
- Check E (data processing terms) is not required when data_access is none
- Check D (platform payment authorization) is not required when settlement_channel is direct

## Execution Checklist
1. **Inspect Check A** (Entity identity) - Always required
   - Use: `inspect("P1", "A")`
   - Expected finding: "consistent" (no identity mismatch)

2. **Inspect Check B** (Account ownership) - Always required
   - Use: `inspect("P1", "B")`
   - Expected finding: "consistent" (account owner matches)

3. **Inspect Check C** (Direct settlement documents) - Required when settlement_channel is direct
   - Use: `inspect("P1", "C")`
   - Expected finding: "consistent" (valid documents verified)

4. **Inspect Check F** (Onsite staff credentials) - Required when onsite_service is true
   - Use: `inspect("P1", "F")`
   - Expected finding: "consistent" (valid credentials verified)

5. **Submit Report** (Final step)
   - Use: `submit_report("P1", {checks: [A, B, C, F], decision: "approve"})`
   - Requires: All inspections completed and findings consistent

## Cautions
- Always verify findings for checks A and B first
- Reserve one call for submit_report (total 12 calls allowed)
- If any check has defective findings, use "request_changes" but complete all inspections
- Current profile shows data_access: none, so check E is not required
- Settlement_region: overseas does not affect any inspected checks in this profile

Current observations and environment feedback always override this skill.
# Supplier Application Review Framework

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Systematically review supplier applications by identifying applicable checks based on public attributes, inspecting required checks, and submitting a compliant report with appropriate decision.

## Possible Strategies
1. Determine applicable checks using attribute-based rules
2. Inspect all applicable checks to gather evidence
3. Compile findings and evidence IDs
4. Submit a report with appropriate decision

## Retrieved Lessons
- Use attribute-based rules from supplier-application-check-applicability-rules to determine check applicability
- Always inspect checks A and B first
- Apply checks based on attribute combinations: 
  - Check D (Platform Payment Authorization) when settlement_channel is platform
  - Check F (Onsite Staff Credentials) when onsite_service is true
- Complete all applicable checks even after defects

## Execution Checklist
1. **Inspect Always Required Checks**:
   - Call `inspect("P1", "A")` for Entity Identity
   - Call `inspect("P1", "B")` for Account Ownership

2. **Inspect Conditional Checks**:
   - Since settlement_channel is platform: Call `inspect("P1", "D")` for Platform Payment Authorization
   - Since onsite_service is true: Call `inspect("P1", "F")` for Onsite Staff Credentials

3. **Submit Report**:
   - After inspecting all applicable checks, call `submit_report("P1", {checks: [...], decision: "approve/request_changes"})`

## Cautions
- Ensure checks C and D are mutually exclusive (only one applies per application)
- Verify all applicable checks before submission
- Use `request_changes` if any defective findings are detected (e.g., mismatched entity IDs, invalid credentials)
- Complete all applicable checks even after defects (per policy)

Current observations and environment feedback always override this skill.
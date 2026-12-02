# Supplier Application Review Framework

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Evaluate supplier applications by determining applicable checks based on attribute combinations, inspecting required checks, and submitting compliant reports.

## Possible Strategies
1. Determine applicable checks using attribute relationships (settlement_channel, supplier_tier, data_access, onsite_service)
2. Inspect all applicable checks to gather evidence
3. Compile findings into a structured report
4. Submit report with appropriate decision (approve/request_changes)

## Retrieved Lessons
- **Check D (Platform Payment Authorization)**: Required when settlement_channel is "platform" (current value)
- **Check E (Data Processing Terms)**: Not required since data_access is "none"
- **Check A/B (Entity/Account Checks)**: Not required for standard tier
- **Check F (Onsite Staff)**: Not required since onsite_service is false

## Execution Checklist
1. **Inspect Check D** (Platform Payment Authorization):
   - Call: `inspect("P1", "D")`
   - Verify authorizing entity and signature verification record
   - Expected finding: "platform_authorization_invalid" or "consistent"

2. **Submit Report**:
   - After inspecting all applicable checks, call `submit_report("P1", report)`
   - Use "approve" if all findings are consistent, otherwise "request_changes"

## Cautions
- Settlement_channel "platform" directly affects check D applicability
- Data_access "none" excludes check E requirements
- Standard tier classification may affect applicability of checks A/B
- Always verify findings from inspect calls before submission

Current observations and environment feedback always override this skill.
# Supplier Application Review Framework

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Evaluate supplier applications by determining applicable checks based on attribute combinations, inspect materials, and submit findings according to policy rules.

## Possible Strategies
1. **Determine Applicable Checks**: Use attribute relationships to identify which checks (A-F) apply based on the policy rules.
2. **Inspect Materials**: For each applicable check, call `inspect` with the check ID and material handle.
3. **Submit Report**: After inspecting all applicable checks, call `submit_report` with findings and evidence IDs. Use `approve` if all findings are consistent; otherwise, use `request_changes`.

## Retrieved Lessons
- **Check Applicability Rules**:
  - **Check D (Platform Payment Authorization)**: Required when `settlement_channel` is "platform".
  - **Check E (Data Processing Terms)**: Required when `data_access` is not "none" (e.g., "anonymous").
  - **Check F (Onsite Staff Credentials)**: Required when `onsite_service` is true.
  - **Checks A/B**: Not applicable for "standard" tier (no evidence for "premium" tier in this context).

## Execution Checklist
1. **Check D (Platform Payment Authorization)**:
   - **Action**: `inspect("P1", "D")`
   - **Material Handle**: "M4"
   - **Condition**: `settlement_channel == "platform"`

2. **Check E (Data Processing Terms)**:
   - **Action**: `inspect("P1", "E")`
   - **Material Handle**: "M5"
   - **Condition**: `data_access != "none"`

3. **Check F (Onsite Staff Credentials)**:
   - **Action**: `inspect("P1", "F")`
   - **Material Handle**: "M6"
   - **Condition**: `onsite_service == true`

4. **Submit Report**:
   - **Action**: `submit_report("P1", {checks: [...], decision: "approve/request_changes"})`
   - **Condition**: All applicable checks inspected and findings validated

## Cautions
- **Standard Tier Limitation**: No rules established for "standard" tier in checks A/B.
- **Data Access Ambiguity**: "Anonymous" data access may require additional verification.
- **Platform Channel Dependency**: Check D is critical for "platform" settlement_channel.
- **Onsite Service Requirement**: Check F is mandatory when `onsite_service` is true.

Current observations and environment feedback always override this skill.
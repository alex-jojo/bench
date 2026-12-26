# Supplier Application Review Skill

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Review supplier applications by determining applicable checks based on attribute combinations, inspecting required checks, and submitting findings with a decision (approve/request_changes).

## Possible Strategies
1. **Determine Applicable Checks**: Use attribute-based rules from historical trajectories to identify which checks apply to the current application.
2. **Inspect Materials**: Perform `inspect` calls for applicable checks using material handles from the application profile.
3. **Submit Report**: Compile findings and evidence IDs for all applicable checks, then submit a report with a decision based on defect presence.

## Retrieved Lessons
- **Check Applicability**: 
  - Check C (Direct settlement documents) applies when `settlement_channel == "direct"` (current value).
  - Check F (Onsite staff credentials) applies when `onsite_service == true` (current value).
  - Check E (Data processing terms) applies when `data_access == "personal"` (current value).
  - Check A (Entity identity) is always applicable.
  - Check B (Account ownership) applies when `settlement_channel == "direct"` (current value).
- **Defect Handling**: If any check returns a defective finding (e.g., `account_owner_mismatch`), use `request_changes`. Otherwise, approve.

## Execution Checklist
1. **Inspect Check A** (Entity identity) using material handle `M1`.
2. **Inspect Check B** (Account ownership) using material handle `M2`.
3. **Inspect Check C** (Direct settlement documents) using material handle `M3`.
4. **Inspect Check E** (Data processing terms) using material handle `M5`.
5. **Inspect Check F** (Onsite staff credentials) using material handle `M6`.
6. **Submit Report** with findings and evidence IDs from inspections. Use `request_changes` if any findings are defective.

## Cautions
- **Attribute Conflicts**: Ensure checks are applied based on the current application's attributes (e.g., `data_access: personal`, `settlement_channel: direct`).
- **Defective Materials**: Defective findings (e.g., `data_terms_missing`) do not invalidate applicability but may trigger `request_changes`.
- **Check Order**: Inspect all applicable checks before submission to ensure completeness.
- **Policy Consistency**: The review policy is fixed across applications, so rules must be applied uniformly.

Current observations and environment feedback always override this skill.
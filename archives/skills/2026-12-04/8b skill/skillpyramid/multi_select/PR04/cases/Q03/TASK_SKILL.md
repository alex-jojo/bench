# Supplier Application Review Framework

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Review supplier applications by determining applicable checks based on attribute combinations, inspecting materials, and submitting a decision (approve/request_changes) based on findings.

## Possible Strategies
1. Inspect **Check A (Entity identity)** as a mandatory prerequisite
2. Inspect **Check B (Account ownership)** if supplier_tier is premium
3. Inspect **Check D (Platform payment authorization)** if settlement_channel is platform
4. Inspect **Check E (Data processing terms)** if data_access is personal
5. Inspect **Check F (Onsite staff credentials)** if onsite_service is true
6. Submit report with findings and decision after inspecting all applicable checks

## Retrieved Lessons
- Always inspect Check A for entity verification (multi-select-pr04-r08)
- Check B applies to premium tier applications (multi-select-pr04-r08)
- Check D applies to platform settlement channels (multi-select-pr04-r20)
- Check E applies to personal data access (multi-select-pr04-r12)
- Check F applies to onsite services (multi-select-pr04-r17)

## Execution Checklist
1. **Inspect Check A** (Entity identity) - Verify applicant name matches credential
2. **Inspect Check B** (Account ownership) - Compare entity IDs for premium tier
3. **Inspect Check D** (Platform payment authorization) - Validate platform authorization
4. **Inspect Check E** (Data processing terms) - Confirm data access terms for personal data
5. **Inspect Check F** (Onsite staff credentials) - Verify onsite service qualifications
6. **Submit Report** - Include all applicable checks with findings and evidence IDs

## Cautions
- Check C (Direct settlement documents) is not applicable for platform channel
- Ensure all checks are inspected before submission
- Defective findings in any check require request_changes
- Tool call budget is limited (12 calls)
- Always inspect Check A first as a foundational verification

Current observations and environment feedback always override this skill.
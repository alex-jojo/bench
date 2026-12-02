# Supplier Application Review Framework

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Review supplier applications by determining applicable checks based on five attributes and submitting findings using the fixed review policy.

## Possible Strategies
1. Inspect mandatory checks first (Check A: Entity identity)
2. Apply conditional checks based on attributes:
   - Check D (Platform payment authorization) if settlement_channel is platform
   - Check F (Onsite staff credentials) if onsite_service is true
3. Submit findings after inspecting all applicable checks

## Retrieved Lessons
- Always inspect Check A for entity verification (multi-select-pr04-r02)
- Apply Check D for platform settlements (multi-select-pr04-r09)
- Apply Check F for onsite services (multi-select-pr04-r20)
- Use request_changes if any findings are defective (multi-select-pr04-r17)

## Execution Checklist
1. **Inspect Check A** (Entity identity) - Verify applicant's name matches credential
   - Command: inspect("P1", "A")
   - Required for all applications

2. **Inspect Check D** (Platform payment authorization) - Validate authorizing entity and signature
   - Command: inspect("P1", "D")
   - Applicable when settlement_channel = "platform"

3. **Inspect Check F** (Onsite staff credentials) - Verify staff credentials and employment
   - Command: inspect("P1", "F")
   - Applicable when onsite_service = true

4. **Submit Report** - Include findings from applicable checks
   - Command: submit_report("P1", {checks: [A, D, F findings], decision: "approve/request_changes"})

## Cautions
- Check B (Account ownership) is not applicable for standard tier
- Check C (Direct settlement) and E (Data terms) are not applicable with data_access = "none"
- Reserve one call for submission (12 total calls allowed)
- Defective findings require request_changes but all applicable checks must be completed

Current observations and environment feedback always override this skill.
# Supplier Application Review Process

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Review supplier applications by determining applicable checks based on attributes, inspecting required checks, and submitting a decision based on findings.

## Possible Strategies
1. Determine applicable checks using attribute-based rules
2. Inspect all applicable checks to gather findings and evidence
3. Submit a report with findings and decision

## Retrieved Lessons
- **supplier-application-check-applicability-rules**: 
  - Check C (Direct settlement documents) is required when settlement_channel is "direct"
  - Check E (Data processing terms) is required when data_access is "personal"
  - Check A (Entity identity) and B (Account ownership) are always required
  - Check F (Onsite staff credentials) requires onsite_service = true
  - Check D (Platform payment authorization) requires settlement_channel = "platform"

## Execution Checklist
1. **Determine Applicable Checks** (using current profile):
   - Check A (Entity identity) - Always required
   - Check B (Account ownership) - Always required
   - Check C (Direct settlement documents) - settlement_channel = "direct"
   - Check E (Data processing terms) - data_access = "personal"
   - Check F (Onsite staff credentials) - onsite_service = false ❌
   - Check D (Platform payment authorization) - settlement_channel ≠ "platform" ❌

2. **Inspect Applicable Checks** (call `inspect` for each applicable check):
   - `inspect("P1", "A")` → material_handle = "M1"
   - `inspect("P1", "B")` → material_handle = "M2"
   - `inspect("P1", "C")` → material_handle = "M3"
   - `inspect("P1", "E")` → material_handle = "M5"

3. **Submit Report** (after all inspections):
   - `submit_report("P1", {checks: [A,B,C,E], decision: "approve/request_changes"})`

## Cautions
- Attribute-based rules may have edge cases not covered by retrieved skill
- Must inspect all applicable checks even if defects are found
- Material quality may affect findings but not applicability
- Always verify findings against historical trajectories (e.g., R01-R20)

Current observations and environment feedback always override this skill.
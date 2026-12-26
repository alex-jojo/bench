# Supplier Application Review Framework

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Evaluate supplier applications using attribute-driven check applicability and submit findings based on policy rules.

## Possible Strategies
1. Identify applicable checks using attribute combinations
2. Inspect all applicable checks to gather findings and evidence
3. Compile findings into a report with appropriate decision

## Retrieved Lessons
- **supplier-application-review-rules**: Attribute-based check applicability for premium-tier applications
- **multi-select-pr08-r10**: Settlement channel-specific check delegation (platform → Check D)
- **multi-select-pr08-r06**: Data access and tier-based check applicability (personal → Check E)

## Execution Checklist
1. **Check Applicability**:
   - **Check A (Entity Identity)**: Always required for premium-tier applications
   - **Check B (Account Ownership)**: Always required for premium-tier applications
   - **Check D (Platform Payment Authorization)**: Required when settlement_channel is platform
   - **Check E (Data Processing Terms)**: Required when data_access is personal

2. **Inspect Materials**:
   - Call `inspect("P1", "A")` with material handle M1
   - Call `inspect("P1", "B")` with material handle M2
   - Call `inspect("P1", "D")` with material handle M4
   - Call `inspect("P1", "E")` with material handle M5

3. **Submit Report**:
   - After inspecting all applicable checks, call `submit_report("P1", {checks: [...], decision: "approve/request_changes"})`
   - Use `request_changes` if any check has defective findings

## Cautions
- Ensure correct attribute combinations are used for check applicability
- Handle defective materials during inspections by inspecting them again
- Maintain check order independence as they are read-only and independent

Current observations and environment feedback always override this skill.
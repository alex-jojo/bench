# Supplier Application Review with Attribute-Based Checks

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Review supplier applications by evaluating checks based on attribute combinations and submit a decision (approve/request_changes) based on compliance status.

## Possible Strategies
1. Identify applicable checks using attribute combinations
2. Inspect required materials for each applicable check
3. Document findings and evidence IDs
4. Submit a final decision based on compliance status

## Retrieved Lessons
- **Check A (Entity identity)** applies when `data_access == "anonymous"` (observed in trajectory R19)
- **Check C (Direct settlement documents)** applies when `settlement_channel == "direct"` (policy requirement)
- **Check E (Data processing terms)** applies when `data_access == "anonymous"` or `supplier_tier == "standard"` (observed in trajectory R11)

## Execution Checklist
1. **Check A**: 
   - Inspect using `inspect("P1", "A")`
   - Expected finding: "consistent" (material handle M1)
   - Required for anonymous data access

2. **Check C**: 
   - Inspect using `inspect("P1", "C")`
   - Expected finding: "consistent" (material handle M3)
   - Required for direct settlement channel

3. **Check E**: 
   - Inspect using `inspect("P1", "E")`
   - Expected finding: "consistent" (material handle M5)
   - Required for anonymous data access or standard tier

4. **Submit Report**: 
   - Include findings from A, C, and E
   - Decision: "approve" if all findings are consistent
   - Reserve one call for submission

## Cautions
- Attribute combinations may affect check applicability
- Ensure all checks are inspected before submission
- Handle material inconsistencies promptly
- Do not inspect irrelevant checks (e.g., D, F) unless attributes change

Current observations and environment feedback always override this skill.
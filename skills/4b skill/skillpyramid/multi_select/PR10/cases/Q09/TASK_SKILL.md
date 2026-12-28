# Supplier Application Review

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Review the supplier application and submit a report based on the provided attributes and check conditions.

## Possible Strategies
1. Identify applicable checks based on the five public attributes.
2. Inspect each applicable check using the `inspect` tool.
3. Evaluate findings and evidence from each check.
4. Submit a report with findings and a decision (approve or request_changes).

## Retrieved Lessons
- **Check D (Platform Payment Authorization)** is required when `settlement_channel` is "platform".
- **Check E (Data Processing Terms)** is required when `data_access` is "personal".
- **Check A, B, C, F** are not required in this case due to attribute mismatches.

## Execution Checklist
1. **Check D**: 
   - Condition: `settlement_channel == "platform"` (applies)
   - Inspect using `inspect("D")`
   - Use evidence ID `M4`

2. **Check E**: 
   - Condition: `data_access == "personal"` (applies)
   - Inspect using `inspect("E")`
   - Use evidence ID `M5`

3. **Submit Report**:
   - Include checks D and E with their findings and evidence IDs.
   - Decision: `approve` if all findings are consistent; `request_changes` if any defect is found.

## Cautions
- Only checks relevant to two attributes should be applied.
- Ensure all applicable checks are inspected even if defects are found.
- Current observations and environment feedback always override this skill.
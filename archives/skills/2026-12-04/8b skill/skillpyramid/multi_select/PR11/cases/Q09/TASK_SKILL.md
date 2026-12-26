# Supplier Application Review Checks

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Apply review rules to determine applicable checks for supplier applications using shared applicability logic and submit findings based on attribute combinations.

## Possible Strategies
1. Use attribute pair relationships to determine check applicability
2. Inspect required checks in any order
3. Submit a comprehensive report with findings and decision

## Retrieved Lessons
- Check A (Entity Identity) is always applicable
- Check D (Platform Payment Authorization) applies when settlement_channel is platform
- Check E (Data Processing Terms) applies when data_access is personal
- Check B, C, F have conditional applicability based on other attributes

## Execution Checklist
1. **Identify Applicable Checks**:
   - Check A (Entity Identity) - Always applicable
   - Check D (Platform Payment Authorization) - settlement_channel is platform
   - Check E (Data Processing Terms) - data_access is personal

2. **Inspect Checks**:
   - Call `inspect("P1", "A")` to verify entity identity match
   - Call `inspect("P1", "D")` to check platform authorization
   - Call `inspect("P1", "E")` to verify data processing terms

3. **Submit Report**:
   - Use findings from inspections
   - If any finding is defective, use `request_changes`
   - Otherwise, use `approve`

## Cautions
- Attribute values may change between episodes
- Some checks may require material inspection beyond basic attribute analysis
- Policy conditions must be evaluated independently for each application

Current observations and environment feedback always override this skill.
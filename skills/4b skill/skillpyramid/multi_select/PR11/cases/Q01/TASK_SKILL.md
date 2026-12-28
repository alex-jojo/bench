# Supplier Application Review Checks

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Review a supplier application and submit a report with findings and evidence, determining whether to approve or request changes based on applicable checks.

## Possible Strategies
1. Identify applicable checks using the fixed review policy and public attributes.
2. Inspect each applicable check using the `inspect` tool.
3. Compile findings and evidence from inspections.
4. Submit a report with findings and decision.

## Retrieved Lessons
- Always apply Check A (Entity identity) regardless of attributes.
- Apply Check B (Account ownership) when supplier_tier is standard.
- Apply Check D (Platform payment authorization) when settlement_channel is platform.
- Apply Check E (Data processing terms) when data_access is not none.
- Apply Check F (Onsite staff credentials) when onsite_service is true.

## Execution Checklist
1. **Check A**: Inspect entity identity using `inspect("P1", "A")`.
2. **Check B**: Inspect account ownership using `inspect("P1", "B")`.
3. **Check D**: Inspect platform payment authorization using `inspect("P1", "D")`.
4. **Check E**: Inspect data processing terms using `inspect("P1", "E")`.
5. **Check F**: Inspect onsite staff credentials using `inspect("P1", "F")`.

## Cautions
- Only apply checks based on the fixed review policy and public attributes.
- Inspect all applicable checks even if defects are found.
- Use `submit_report` to compile findings and evidence.
- If any check finds a defect, use `request_changes`; otherwise, use `approve`.
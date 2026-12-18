# Supplier Application Review Framework

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Evaluate supplier applications by inspecting checks based on attribute-driven applicability rules and submit a compliant review report.

## Possible Strategies
1. Determine applicable checks using attribute-based rules from shared skill
2. Inspect all applicable checks in the order: A → B → D → E
3. Collect findings and evidence IDs from inspections
4. Submit report with findings and decision based on inspection results

## Retrieved Lessons
- check-applicability-attribute-rules: Attribute-based check determination logic
- multi-select-pr04-r16: Attribute-based applicability checks for supplier reviews
- multi-select-pr04-r20: Review rules with attribute-based applicability

## Execution Checklist
1. **Determine Applicable Checks**:
   - Check A (Entity identity): Always applicable
   - Check B (Account ownership): Applicable if supplier_tier == "premium"
   - Check D (Platform payment authorization): Applicable if settlement_channel == "platform"
   - Check E (Data processing terms): Applicable if data_access == "personal"

2. **Inspect Checks**:
   - Call `inspect("P1", "A")` for Entity identity verification
   - Call `inspect("P1", "B")` for Account ownership check (if applicable)
   - Call `inspect("P1", "D")` for Platform authorization (if applicable)
   - Call `inspect("P1", "E")` for Data processing terms (if applicable)

3. **Submit Report**:
   - Include findings and evidence IDs from all applicable checks
   - Use `request_changes` if any check has a defective finding (e.g., data_terms_missing)
   - Use `approve` if all applicable checks are consistent

## Cautions
- Ensure checks are only inspected once
- Verify attribute values match defined conditions
- Handle defective findings immediately
- Use correct application ID ("P1") for all calls
- Follow fixed review policy across all checks

Current observations and environment feedback always override this skill.
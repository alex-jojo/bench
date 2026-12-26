# Supplier Application Review Skill

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Apply conditional checks to supplier applications based on attribute combinations, starting with mandatory entity identity verification, and submit a report with findings and decision.

## Possible Strategies
1. Inspect Check A (Entity identity) as a mandatory prerequisite
2. Evaluate conditional checks based on application attributes:
   - Check B (Account ownership) if supplier_tier is premium
   - Check D (Platform payment authorization) if settlement_channel is platform
   - Check E (Data processing terms) if data_access is personal
3. Collect findings from all applicable checks
4. Submit report with findings and decision (approve/request_changes)

## Retrieved Lessons
- Always prioritize Check A for entity verification
- Check B depends on supplier_tier being premium
- Check D applies to platform settlement_channel
- Check E is required for personal data_access
- Onsite_service false excludes Check F

## Execution Checklist
1. **Inspect Check A** (Entity identity) using `inspect("P1", "A")`
2. **Inspect Check B** (Account ownership) using `inspect("P1", "B")` (supplier_tier is premium)
3. **Inspect Check D** (Platform payment authorization) using `inspect("P1", "D")` (settlement_channel is platform)
4. **Inspect Check E** (Data processing terms) using `inspect("P1", "E")` (data_access is personal)
5. **Submit report** with findings and decision:
   - Use `submit_report("P1", {checks: [...], decision: "approve/request_changes"})`

## Cautions
- Verify Check A results before proceeding with other checks
- Ensure all applicable checks are inspected before submission
- Defective findings in any check require request_changes
- Avoid inspecting non-applicable checks to conserve budget
- Current settlement_channel is platform, not direct (Check C not applicable)

Current observations and environment feedback always override this skill.
# Supplier Application Review Checks

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Evaluate supplier applications by identifying applicable checks (A-F) based on attributes and submit findings for review.

## Possible Strategies
1. Map checks to attributes using the supplier-check-applicability-rules.
2. Inspect applicable checks using the `inspect` tool.
3. Submit findings and evidence via `submit_report`.

## Retrieved Lessons
- Check A (Entity identity) is always required.
- Check B (Account ownership) is required for standard tier.
- Check C (Direct settlement) is required for direct channel.
- Check E (Data processing terms) is required for personal data access.
- Check F (Onsite staff) is required only for onsite service.

## Execution Checklist
1. **Check A**: Inspect entity identity using `inspect("P1", "A")`.
2. **Check B**: Inspect account ownership using `inspect("P1", "B")`.
3. **Check C**: Inspect direct settlement documents using `inspect("P1", "C")`.
4. **Check E**: Inspect data processing terms using `inspect("P1", "E")`.

5. After collecting findings:
   - Use `submit_report("P1", {checks: [...], decision: "approve" or "request_changes"})`.

## Cautions
- Only inspect checks explicitly required by attributes.
- Verify findings through `inspect` results before finalizing decision.
- Ensure all applicable checks are included even if defects are found.
- Use `submit_report` only after completing all inspections.
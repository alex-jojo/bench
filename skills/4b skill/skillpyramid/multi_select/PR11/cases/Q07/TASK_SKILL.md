# Supplier Check Review Skill

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Evaluate supplier applications by inspecting applicable checks based on attribute combinations and submit findings for decision-making.

## Possible Strategies
1. Map checks to attributes using the supplier-check-applicability-rules.
2. Inspect applicable checks in any order.
3. Aggregate findings and determine the decision based on consistency.

## Retrieved Lessons
- Check A (Entity Identity) is always required.
- Check B (Account Ownership) is required when supplier_tier is standard.
- Check C (Direct Settlement) is required when settlement_channel is direct.
- Check F (Onsite Staff) is required when onsite_service is true.
- Other checks (D, E) are not required based on current attributes.

## Execution Checklist
1. **Check A**: Inspect entity identity using `inspect("P1", "A")`.
2. **Check B**: Inspect account ownership using `inspect("P1", "B")`.
3. **Check C**: Inspect direct settlement documents using `inspect("P1", "C")`.
4. **Check F**: Inspect onsite staff credentials using `inspect("P1", "F")`.

5. After collecting findings:
   - If any check returns a defective finding, set decision to `request_changes`.
   - Otherwise, set decision to `approve`.

6. Submit report using `submit_report("P1", {checks: [...], decision: ...})`.

## Cautions
- Only inspect checks explicitly required by attributes.
- Ensure all applicable checks are inspected even if defects are found.
- Use the provided action space commands (`inspect`, `submit_report`).
- Current observations override skill logic.
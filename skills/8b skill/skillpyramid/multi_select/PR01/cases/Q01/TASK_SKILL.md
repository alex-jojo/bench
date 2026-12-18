# Supplier Application Review Framework

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Evaluate check applicability using attribute combinations, inspect required checks, and submit findings based on policy rules for supplier applications.

## Possible Strategies
1. Determine applicable checks using attribute combinations from the profile
2. Inspect each applicable check to gather evidence
3. Compile findings and submit report with decision

## Retrieved Lessons
- Check A (Entity Identity) is always required
- Check B (Account Ownership) applies when supplier tier is standard or data access is anonymous
- Check D (Platform Payment Authorization) applies for platform settlement channel
- Check F (Onsite Staff Credentials) applies when onsite service is true

## Execution Checklist
1. Inspect check A (Entity Identity) using `inspect("P1", "A")`
2. Inspect check B (Account Ownership) using `inspect("P1", "B")`
3. Inspect check D (Platform Payment Authorization) using `inspect("P1", "D")`
4. Inspect check F (Onsite Staff Credentials) using `inspect("P1", "F")`
5. Collect findings and evidence IDs from successful inspections
6. Submit report with all applicable checks and findings using `submit_report("P1", {checks: [...], decision: "approve/request_changes"})`

## Cautions
- Ensure all applicable checks are completed before submission
- Verify findings match inspection results
- Use `request_changes` if any findings are defective
- The policy rules may require additional attribute combinations not fully tested

Current observations and environment feedback always override this skill.
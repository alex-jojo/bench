# Supplier Application Review Checklist

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Systematically determine applicable checks (A-F) for supplier applications based on public attributes and execute inspections to submit a final decision.

## Possible Strategies
1. Map checks to attributes using the fixed policy
2. Inspect all applicable checks in parallel
3. Compile findings and submit report with decision

## Retrieved Lessons
- Check A (Entity Identity) is always required
- Check B (Account Ownership) required for premium tier and overseas settlements
- Check C (Direct Settlement Documents) required for direct payments
- Check E (Data Processing Terms) required for premium tier
- Check F (Onsite Staff Credentials) required for onsite services
- Check D (Platform Authorization) is not applicable for direct settlements

## Execution Checklist
1. **Inspect Check A** - Use `inspect("P1", "A")` with material handle M1
2. **Inspect Check B** - Use `inspect("P1", "B")` with material handle M2
3. **Inspect Check C** - Use `inspect("P1", "C")` with material handle M3
4. **Inspect Check E** - Use `inspect("P1", "E")` with material handle M5
5. **Inspect Check F** - Use `inspect("P1", "F")` with material handle M6
6. **Submit Report** - After all inspections, use `submit_report("P1", {checks: [...], decision: "approve/request_changes"})`

## Cautions
- Always verify material quality even for applicable checks
- Premium tier applications require additional validation
- Overseas settlements need account ownership verification
- Onsite services require staff credential checks
- Direct settlements require document verification

Current observations and environment feedback always override this skill.
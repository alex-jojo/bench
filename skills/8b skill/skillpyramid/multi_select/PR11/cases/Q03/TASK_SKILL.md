# Supplier Application Review Skill

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine which checks (A-F) apply to supplier applications based on public attributes and fixed policy rules, then inspect and submit findings.

## Possible Strategies
1. Evaluate check applicability using attribute combinations
2. Inspect each applicable check to obtain findings and evidence
3. Submit a complete report with findings and decision

## Retrieved Lessons
- Use public attributes to determine check applicability according to fixed policy
- Always inspect required checks even if material defects are found
- Policy rules may override intuitive expectations

## Execution Checklist
1. **Check A (Entity Identity)**: Always required. Inspect using `inspect("P1","A")`
2. **Check B (Account Ownership)**: Required due to premium tier. Inspect using `inspect("P1","B")`
3. **Check D (Platform Payment Authorization)**: Required due to platform channel. Inspect using `inspect("P1","D")`
4. **Check E (Data Processing Terms)**: Required due to personal data access and premium tier. Inspect using `inspect("P1","E")`
5. **Check F (Onsite Staff Credentials)**: Required due to onsite service. Inspect using `inspect("P1","F")`

After inspecting all applicable checks:
6. **Submit Report**: Use `submit_report("P1",{checks:[...],decision:"approve/request_changes"})`

## Cautions
- Attribute combinations may vary across applications
- Tool_call_budget limitations require efficient check selection
- Policy rules may override intuitive expectations
- Always complete all applicable checks before submitting

Current observations and environment feedback always override this skill.
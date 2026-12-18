# Supplier Application Review Skill

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Review supplier applications by determining applicable checks (A-F) based on attributes like settlement_channel, data_access, and supplier_tier. Submit findings and a decision (approve/request_changes) after inspecting all applicable checks.

## Possible Strategies
1. Inspect mandatory checks A (Entity identity) and B (Account ownership) first
2. Evaluate conditional checks based on:
   - Settlement_channel (direct/platform)
   - Data_access (none/anonymous/personal)
   - Onsite_service (true/false)
   - Supplier_tier (standard/premium)
3. Submit findings and decision after inspecting all applicable checks

## Retrieved Lessons
- Always inspect checks A and B for entity identity and account ownership verification
- Check C (Direct settlement documents) applies when settlement_channel is direct
- Check E (Data processing terms) applies when data_access is anonymous or personal
- Check F (Onsite staff credentials) applies when onsite_service is true

## Execution Checklist
1. Inspect **Check A** (Entity identity) using `inspect("P1", "A")`
2. Inspect **Check B** (Account ownership) using `inspect("P1", "B")`
3. Inspect **Check C** (Direct settlement documents) using `inspect("P1", "C")` (settlement_channel is direct)
4. Inspect **Check E** (Data processing terms) using `inspect("P1", "E")` (data_access is anonymous)
5. After successful inspections, submit report with findings and decision

## Cautions
- Mandatory checks A and B must always be inspected regardless of other attributes
- Conditional checks depend on specific attribute combinations
- Defective findings in mandatory checks require request_changes
- Ensure no attribute dependencies override mandatory check requirements

Current observations and environment feedback always override this skill.
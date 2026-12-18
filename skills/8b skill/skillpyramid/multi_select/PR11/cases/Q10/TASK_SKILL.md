# Supplier Application Review Skill

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Review supplier applications by determining applicable checks (A-F) based on public attributes and submit a decision with findings and evidence.

## Possible Strategies
1. Identify applicable checks using attribute combinations from the retrieved rules
2. Execute inspections in any order while conserving tool calls
3. Collect findings and evidence IDs from successful inspections
4. Submit report with approval or change request based on findings

## Retrieved Lessons
- Check A (Entity Identity) is always required
- Check B (Account Ownership) applies if supplier_tier is premium or settlement_region is overseas
- Check C (Direct Settlement Documents) applies when settlement_channel is direct
- Check E (Data Processing Terms) applies when data_access is personal (non-none)
- Check F (Onsite Staff Credentials) applies when onsite_service is true
- Check D (Platform Payment Authorization) applies when settlement_channel is platform

## Execution Checklist
1. **Check A** - Always required. Use `inspect("P1","A")` to verify entity identity
2. **Check C** - Settlement channel is direct. Use `inspect("P1","C")` for direct settlement documents
3. **Check E** - Data access is personal. Use `inspect("P1","E")` to verify data processing terms
4. **Check F** - Onsite service is true. Use `inspect("P1","F")` for staff credentials
5. After inspecting all applicable checks:
   - Use `submit_report("P1",{checks:[...],decision:"approve"})` if all findings are consistent
   - Use `submit_report("P1",{checks:[...],decision:"request_changes"})` if any findings are defective

## Cautions
- Always verify check applicability against exact attribute combinations
- Do not assume check requirements based on names alone
- Complete all applicable checks before submitting report
- Conserve tool calls by prioritizing checks with definite attribute dependencies

Current observations and environment feedback always override this skill.
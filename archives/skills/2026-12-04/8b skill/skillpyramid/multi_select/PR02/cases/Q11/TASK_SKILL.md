# Supplier Application Review Framework

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine applicable checks for a supplier application based on attribute pairs, inspect required materials, and submit a compliant review report.

## Possible Strategies
1. Identify applicable checks using attribute combinations
2. Inspect all applicable checks in any order
3. Collect findings and evidence IDs
4. Submit comprehensive report with decision

## Retrieved Lessons
- Check C (Direct Settlement Documents) applies when settlement_channel is direct
- Check E (Data Processing Terms) applies when data_access is not none
- Check A (Entity Identity) is always required
- Check B (Account Ownership) applies when supplier_tier is premium
- Check F (Onsite Staff Credentials) applies when onsite_service is true
- Check D (Platform Payment Authorization) applies when settlement_channel is platform

## Execution Checklist
1. **Check Applicability**:
   - Check A: Always required
   - Check C: settlement_channel == "direct"
   - Check E: data_access != "none"
   - Check B: supplier_tier == "premium"
   - Check F: onsite_service == true
   - Check D: settlement_channel == "platform"

2. **Inspect Applicable Checks**:
   - Use `inspect(application_id, check_id)` for each applicable check
   - Collect findings and evidence IDs from successful inspections

3. **Submit Report**:
   - Include all applicable checks with findings and evidence IDs
   - Use `submit_report` with `decision: approve` if all findings are consistent; otherwise, `request_changes`

## Cautions
- Attribute values may change between inspections
- Some checks require specific material handles
- Defective findings require continuing inspections
- Budget constraints limit check quantity

Current observations and environment feedback always override this skill.
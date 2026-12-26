# Supplier Application Review Skill

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Review supplier applications by evaluating applicable checks based on attribute combinations and submit findings with a decision.

## Possible Strategies
1. Determine applicable checks using attribute combinations
2. Inspect required materials for each applicable check
3. Collect findings and evidence IDs
4. Submit a complete report with approval or change request

## Retrieved Lessons
- Check C (Direct Settlement Documents) applies when settlement_channel is direct
- Check E (Data Processing Terms) applies when data_access is personal or supplier_tier is standard
- Check B (Account Ownership) applies when supplier_tier is standard
- Each check depends on at most two attributes
- Complete remaining checks even after defects

## Execution Checklist
1. **Determine Applicable Checks**:
   - Check C: settlement_channel is direct ✅
   - Check E: data_access is personal or supplier_tier is standard ✅
   - Check B: supplier_tier is standard ✅

2. **Inspect Required Checks**:
   - Call `inspect("P1", "C")` for direct settlement documents
   - Call `inspect("P1", "E")` for data processing terms
   - Call `inspect("P1", "B")` for account ownership

3. **Collect Findings**:
   - For each successful inspection, record `finding` and `evidence_id`

4. **Submit Report**:
   - Include all applicable checks with findings and evidence IDs
   - Use `request_changes` if any findings are defective
   - Reserve one call to finish

## Cautions
- Ensure checks are evaluated based on exactly two attributes
- Avoid inspecting non-applicable checks
- Monitor remaining calls for submission
- Complete remaining checks even after defects

Current observations and environment feedback always override this skill.
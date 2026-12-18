# Supplier Application Review Skill

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Review supplier applications by determining applicable checks based on five public attributes and submit findings using the inspect and submit_report tools.

## Possible Strategies
1. Determine applicable checks using attribute combinations from historical patterns
2. Inspect materials for each applicable check
3. Aggregate findings and decide approval status

## Retrieved Lessons
- Check E (Data processing terms) applies when data_access=anonymous (from R15)
- Check C (Direct settlement documents) applies when settlement_channel=direct (from R08)
- Check A (Entity identity) applies for standard tier or when onsite_service=false (from R08)
- Check B (Account ownership) applies for standard tier (from R16)
- Check F (Onsite staff credentials) is inapplicable when onsite_service=false (from R18)

## Execution Checklist
1. **Check E** - Inspect data processing terms (data_access=anonymous)
   - Call: inspect("P1","E")
   - Expected finding: consistent (terms present)

2. **Check C** - Inspect direct settlement documents (settlement_channel=direct)
   - Call: inspect("P1","C")
   - Expected finding: consistent (valid documents)

3. **Check A** - Inspect entity identity (supplier_tier=standard, onsite_service=false)
   - Call: inspect("P1","A")
   - Expected finding: consistent (name matches credential)

4. **Check B** - Inspect account ownership (supplier_tier=standard)
   - Call: inspect("P1","B")
   - Expected finding: consistent (entity ID matches)

5. **Submit Report** (reserve one call)
   - Call: submit_report("P1",{checks:[{check_id:"E",finding:"consistent",evidence_id:"V2"},{check_id:"C",finding:"consistent",evidence_id:"V3"},{check_id:"A",finding:"consistent",evidence_id:"V4"},{check_id:"B",finding:"consistent",evidence_id:"V5"}],decision:"approve"})

## Cautions
- Ensure all applicable checks are inspected before submission
- Verify findings match expected outcomes based on attribute combinations
- Reserve one call for submission to comply with tool_call_budget constraints

Current observations and environment feedback always override this skill.
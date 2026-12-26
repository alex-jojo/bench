# Supplier Application Review Check Planner

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Supplier application review based on profile attributes (settlement_channel, data_access, supplier_tier) to determine applicable checks and submit findings.

## Possible Strategies
1. Identify checks based on attribute dependencies from historical data
2. Inspect each applicable check using the inspect function
3. Compile findings and submit report with appropriate decision

## Retrieved Lessons
- Check C (Direct settlement documents) applies when settlement_channel = "direct" (multi-select-pr05-r02, r14)
- Check E applies when data_access = "personal" (r02, r14)
- Check F applies when onsite_service = true (r19)
- Check A applies when data_access is anonymous or personal (r15)
- Check B may depend on supplier_tier (r15, r19)

## Execution Checklist
1. Identify current application attributes:
   - settlement_channel = direct
   - data_access = anonymous
   - supplier_tier = premium
   - onsite_service = false

2. Determine applicable checks:
   - Check A (Entity identity): data_access = anonymous → applicable
   - Check C (Direct settlement documents): settlement_channel = direct → applicable
   - Other checks (B, D, E, F): not applicable based on current attributes

3. Execute inspections:
   - Call inspect(application_id, "A")
   - Call inspect(application_id, "C")

4. Submit report:
   - Include findings from checks A and C
   - If any finding is defective, set decision to "request_changes"
   - Otherwise, set decision to "approve"

## Cautions
- Do not assume check applicability based on check names; strictly use attribute-based logic
- Ensure all applicable checks are inspected even if defects are found
- Current attributes (data_access = anonymous, supplier_tier = premium) may affect check applicability differently than observed in historical trajectories

Current observations and environment feedback always override this skill.
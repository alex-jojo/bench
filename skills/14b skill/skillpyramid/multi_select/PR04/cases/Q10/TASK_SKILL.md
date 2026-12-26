# Supplier Application Review Skill

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Supplier application review based on attribute-driven check applicability and material inspection

## Possible Strategies
1. Map checks to attributes using observed patterns from historical trajectories
2. Execute inspections for applicable checks based on current application profile
3. Compile findings into a decision report using submit_report

## Retrieved Lessons
- Check A (Entity identity) appears to be always required based on R20 observations
- Check E (Data processing terms) applies when data_access is not "none" (R20, R17)
- Check F (Onsite staff credentials) applies when onsite_service is true (R20, R17)
- Check B applies only when supplier_tier is premium (R20)
- Check C applies only when settlement_channel is direct AND settlement_region is overseas (R20)
- Check D applies only when settlement_channel is platform (R02)

## Execution Checklist
1. **Inspect Check A** using `inspect("P1", "A")` - Always required per R20 observations
2. **Inspect Check E** using `inspect("P1", "E")` - Applicable due to data_access="personal"
3. **Inspect Check F** using `inspect("P1", "F")` - Applicable due to onsite_service=true
4. **Collect findings** from inspections
5. **Submit report** using `submit_report("P1", {checks: [...], decision: "approve" or "request_changes"})`

## Cautions
- Do not assume check applicability based solely on check name (per policy)
- Always complete all applicable checks even if material defects are found
- Respect the 12-call budget limit including submission
- Check A's applicability is based on historical patterns, not explicit attribute dependencies

Current observations and environment feedback always override this skill.
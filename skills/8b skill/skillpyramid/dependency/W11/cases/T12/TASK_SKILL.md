# Product Orion Production Skill

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Produce a qualified product-orion by leveraging pre-existing starting stock outputs and executing required processing steps in optimal order.

## Possible Strategies
1. Confirm all required inputs are present in starting stock
2. Execute sequential processing steps: tune_unit → package_unit
3. Submit final product using finish_work_order

## Retrieved Lessons
- Use direct-processing-with-prerequisite for steps with available starting stock inputs
- Follow dependency-w11-r09's workflow for product delivery
- Adhere to dependency-w11-r13's assembly-station output dependency rules

## Execution Checklist
1. **Verify Starting Stock**: Confirm formed_core, shaped_joint, calibrated_fixture, activated_joint, treated_core, and assembly_station outputs are present
2. **Run tune_unit**: 
   - Requires calibrated_fixture (already in starting stock)
   - Produces tuning_station output
3. **Run package_unit**: 
   - Requires all prior outputs (confirmed via inspection)
   - Produces packaging_station output
4. **Submit Product**: 
   - Use finish_work_order to submit product-orion
   - Ensure all acceptance rules are met (inspect available_outputs)

## Cautions
- Do not reprocess outputs already in starting_stock
- Monitor remaining work_units (24 available) - tune_unit (1) + package_unit (1) = 2 units used
- Ensure all required outputs are present before submission
- Verify no missing prerequisites through inspection
- Use finish_work_order, not deliver, for product submission

Current observations and environment feedback always override this skill.
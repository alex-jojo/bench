# Product Delivery Execution Skill

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Manufacturing-delivery workflow when partial processing outputs are preloaded, requiring minimal assembly steps to meet delivery requirements

## Possible Strategies
1. Leverage preloaded treated core, tuning-station output, and calibrated fixture as base components
2. Execute assembly and packaging steps to complete product requirements
3. Verify all required outputs are available before submission

## Retrieved Lessons
- From dependency-w03-r18: Core and joint processing must be followed by assembly steps to meet product acceptance criteria
- From dependency-w03-r19: Calibration validation confirms preloaded fixtures are usable without additional processing
- From dependency-w03-r07: Direct use of preloaded components avoids redundant processing

## Execution Checklist
1. Verify starting_stock contains treated core, tuning-station output, and calibrated fixture
2. Execute assemble_unit to produce output:assemble_unit if not already present
3. Execute package_unit to produce output:package_unit if not already present
4. Use inspect to confirm all required outputs are available
5. Submit product using deliver tool when all acceptance criteria are met

## Cautions
- Avoid redundant processing of already available outputs (e.g., do not re-run treat_core or calibrate_bench)
- Verify work_units and remaining_calls before executing new processing steps
- Ensure delivery submission only occurs when all required outputs are confirmed through inspection
- If inspect reveals missing outputs, prioritize completing those steps before submission

Current observations and environment feedback always override this skill.
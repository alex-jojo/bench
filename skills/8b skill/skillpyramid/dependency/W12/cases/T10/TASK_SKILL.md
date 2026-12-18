# Produce and Deliver Product

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Produce a qualified product using the pre-existing treated core from starting stock, execute required processing steps, and deliver the final product using the deliver tool.

## Possible Strategies
1. Leverage the pre-existing treated core from starting_stock
2. Sequentially apply required processing steps using direct tool application
3. Verify each output is available before proceeding to next step
4. Finalize delivery using the deliver tool when all requirements are met

## Retrieved Lessons
- Use direct-tool-application for steps with available inputs (assemble_unit, tune_unit, package_unit)
- Follow sequential processing order from dependency-w12-r08 for delivery workflow
- Validate outputs with inspect before final submission

## Execution Checklist
1. Confirm treated_core is available in starting_stock
2. Execute assemble_unit to produce assembly-station output
3. Execute tune_unit to produce tuning-station output
4. Execute package_unit to produce packaging-station output
5. Inspect available_outputs to verify all required outputs are present
6. Submit product for delivery acceptance using deliver tool

## Cautions
- Ensure all processing steps are completed before delivery
- Monitor work_units (24 available) and remaining_calls (32)
- Verify each output is available in available_outputs before proceeding
- Do not skip steps in the sequential processing workflow
- Confirm deliver tool is the correct submission method for product delivery

Current observations and environment feedback always override this skill.
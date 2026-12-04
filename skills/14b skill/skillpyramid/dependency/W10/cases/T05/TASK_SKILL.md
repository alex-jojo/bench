# Product Delivery Workflow

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Execute product delivery workflows for "Produce and deliver one qualified product" when foundational core and assembly outputs are already available in starting stock

## Possible Strategies
Leverage existing starting stock (treated core, formed core, activated joint) and execute remaining required steps in logical sequence: shape joint → calibrate bench → tune unit → package unit → inspect → deliver

## Retrieved Lessons
- Core formation and assembly prerequisites are already satisfied through starting stock (treated core, formed core, activated joint)
- Product delivery requires intermediate steps: shape_joint, calibrate_bench, tune_unit, package_unit (per dependency-w10-r08)
- Inspection confirms all delivery prerequisites are met before submission (per dependency-w10-r08)

## Execution Checklist
1. Confirm starting stock contains: 
   - output:treat_core (already present)
   - output:form_core (already present)
   - output:activate_joint (already present)

2. Execute missing processing steps in sequence:
   - Run shape_joint tool to produce output:shape_joint
   - Run calibrate_bench tool to produce output:calibrate_bench
   - Run tune_unit tool to produce output:tune_unit
   - Run package_unit tool to produce output:package_unit

3. Run inspect tool to verify:
   - All required delivery outputs are available in available_outputs
   - No work-unit exhaustion has occurred
   - No irreversible failures are reported

4. Submit completed product using deliver tool when all acceptance rules are satisfied

## Cautions
- Processing steps are single-use and cannot be repeated
- Work units are limited (24 available) - prioritize essential steps
- Delivery requires all acceptance rules to be satisfied (inspect before delivering)
- Do not skip or reorder steps that generate required outputs for delivery

Current observations and environment feedback always override this skill.
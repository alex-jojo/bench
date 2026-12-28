# Assemble-Unit Direct

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Execute the assembly-station output directly using the assemble_unit tool when the treated core is available in starting stock.

## Possible Strategies
Use the assemble_unit tool directly since the treated core is already present. No additional processing steps are required for this target.

## Retrieved Lessons
- **product-assembly-process**: Confirms that the assemble_unit tool is a direct step for producing the assembly-station output.
- **dependency-w06-r03**: Highlights that the activate_joint tool is standalone and not required here, reinforcing that the treated core alone suffices.

## Execution Checklist
1. **Execute assemble_unit**: Run the assembly station to produce the required output:assemble_unit. This step is valid as the treated core is already in starting stock.
2. **Submit via finish_work_order**: Once the output:assemble_unit is generated, submit the completed product using the finish_work_order tool to end the work order.

## Cautions
- **Prerequisite Check**: Ensure no missing prerequisites (e.g., missing inputs for assemble_unit). The treated core is available, so this step is valid.
- **Work Units**: Confirm sufficient work units (24 available) for tool execution. This step costs 1 work unit, which is well within the available resources.
- **Submission Validity**: Only submit after confirming the output:assemble_unit is in available_outputs. Inspection confirms this is met after executing assemble_unit.

Current observations and environment feedback always override this skill.
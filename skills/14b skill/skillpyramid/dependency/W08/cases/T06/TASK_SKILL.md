# Assembly-Station Output Production

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Direct processing to produce the assembly-station output (output:assemble_unit) when the treated core is already present in starting stock.

## Possible Strategies
1. Verify the treated core output is available via inspection
2. Execute the assemble_unit tool directly since no other dependencies are indicated
3. Submit via finish_work_order after successful assembly

## Retrieved Lessons
- From dependency-w08-r13: Assemble_unit requires proper input preparation, but in this case, the treated core is already present and may satisfy requirements
- From product-assembly-delivery-workflow: Core treatment (treat_core) is a prerequisite for structural assembly, which aligns with the starting stock condition
- From dependency-w08-r03: Direct execution of target tools can succeed when prerequisites are already satisfied

## Execution Checklist
1. [Inspect] Confirm available_outputs includes output:treat_core from starting stock
2. [Assemble] Execute assemble_unit tool (costs 1 work unit, 1 call)
3. [Verify] Inspect again to confirm output:assemble_unit is available
4. [Submit] Use finish_work_order to complete the work order

## Cautions
- Ensure no missing prerequisites for assemble_unit (tool description doesn't list explicit requirements but previous failures suggest potential dependencies)
- Verify work units are sufficient before execution (current resources: 24 work units available)
- Avoid reprocessing steps that could scrap the workpiece (inspect first to confirm state before executing assemble_unit)

Current observations and environment feedback always override this skill.
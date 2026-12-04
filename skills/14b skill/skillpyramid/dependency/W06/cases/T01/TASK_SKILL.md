# Assembly-Station Output Production

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Direct-output-generation for producing the assembly-station output (output:assemble_unit) when starting_stock indicates no prior processing has been performed.

## Possible Strategies
Directly execute the assemble_unit operation since no prerequisites are indicated in the starting_stock. Verify output availability and submit via finish_work_order.

## Retrieved Lessons
- dependency-w06-r05: Indicates assembly-station output production is a direct target when no prior processing is required.
- dependency-w06-r13: Suggests assembly-station may have prerequisite considerations, but starting_stock explicitly states no prior processing has been performed.
- product-assembly-delivery-workflow: Shows assembly is part of a larger workflow but may be standalone when only the assembly output is required.

## Execution Checklist
1. Confirm starting_stock explicitly states "No listed processing operation has been performed on the supplied stock."
2. Execute `assemble_unit` operation using available work_units (24 available).
3. Verify `output:assemble_unit` appears in available_outputs after execution.
4. Use `finish_work_order` to submit the completed output and end the work order.

## Cautions
- Verify no hidden prerequisites exist despite starting_stock claims of no prior processing (some skills suggest potential dependencies like treat_core/form_core).
- Ensure work_units are sufficient for processing (24 available units should be adequate).
- Confirm `assemble_unit` is the correct tool for the target output (output:assemble_unit).

Current observations and environment feedback always override this skill.
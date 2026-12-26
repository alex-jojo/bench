# Assemble-Unit Production with Prerequisite Check

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Generate `output:assemble_unit` through the assembly station when starting stock contains no prior processing outputs.

## Possible Strategies
Direct execution of `assemble_unit` is sufficient when no prerequisites are indicated in starting_stock, but validate resource availability first.

## Retrieved Lessons
- dependency-w05-r13: Confirms `assemble_unit` can be executed directly if prerequisites are validated (none required here)
- dependency-w05-r19: Emphasizes starting stock validation to avoid unnecessary operations
- dependency-w05-r05: Highlights importance of checking for hidden prerequisites through inspection

## Execution Checklist
1. [Inspect] Confirm starting_stock shows "No listed processing operation has been performed" 
2. [Validate Resources] Ensure work_units ≥ 1 (current: 24)
3. [Execute] Run `assemble_unit` tool to produce `output:assemble_unit`
4. [Inspect] Verify `output:assemble_unit` appears in available_outputs
5. [Submit] Use `finish_work_order` to complete the work order

## Cautions
- Do not attempt any other operations (e.g., `form_core`, `treat_core`) as they would be irrelevant and waste resources
- Never repeat `assemble_unit` - this would permanently scrap the workpiece
- Confirm through inspection that no hidden prerequisites exist in the current environment configuration

Current observations and environment feedback always override this skill.
# Produce Product-Luma

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Assemble a qualified product-luma by sequentially executing core formation, joint activation, unit assembly, and output validation using direct tool execution.

## Possible Strategies
1. **Core Formation**: Use `form_core` to create a formed core from raw materials (assumed available in starting_stock).
2. **Joint Processing**: Execute `shape_joint` and `activate_joint` to prepare joints for assembly.
3. **Unit Assembly**: Assemble the unit using `assemble_unit` with formed core and shaped joint.
4. **Validation**: Inspect available_outputs to confirm all required outputs are present.
5. **Submission**: Finalize with `finish_work_order` when all acceptance criteria are met.

## Retrieved Lessons
- **Core Formation**: Use `form_core` directly when `treat_core` is in starting_stock (dependency-w10-r05).  
- **Joint Activation**: Sequentially execute `shape_joint` and `activate_joint` for assembly readiness (dependency-w10-r09).  
- **Output Validation**: Validate all required outputs before submission (dependency-w10-r19).  

## Execution Checklist
1. **Shape Joint**: Run `shape_joint` to produce `output:shape_joint`.  
2. **Activate Joint**: Run `activate_joint` to produce `output:activate_joint`.  
3. **Form Core**: Run `form_core` to produce `output:form_core` (requires raw core in starting_stock).  
4. **Assemble Unit**: Run `assemble_unit` using `form_core` and `shape_joint` to produce `output:assemble_unit`.  
5. **Inspect**: Use `inspect` to verify `form_core`, `shape_joint`, and `assemble_unit` are in `available_outputs`.  
6. **Submit**: Execute `finish_work_order` to deliver the product-luma upon validation.  

## Cautions
- Ensure `form_core` is executed before `assemble_unit` to avoid missing prerequisites.  
- Validate all outputs via `inspect` before submission to prevent rejection (as seen in dependency-w10-r19).  
- If `treat_core` is not in starting_stock, core formation may fail; confirm material availability.  
- Work units are limited (24 available); prioritize critical steps to avoid resource exhaustion.  

Current observations and environment feedback always override this skill.
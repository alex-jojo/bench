# Product-Luma Assembly Sequence

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Assemble a qualified product-luma by sequentially processing pre-existing core and joint components through required toolchain steps.

## Possible Strategies
1. Use pre-supplied treated core, activated joint, and formed core as inputs.
2. Execute assemble_unit → tune_unit → package_unit in sequence.
3. Submit via finish_work_order after completing all required outputs.

## Retrieved Lessons
- **Sequential-Core-Assembly-Pattern**: Follow core (treat_core → form_core → shape_joint) followed by assembly (assemble_unit → tune_unit → package_unit).
- **Dependency-W02-R08**: Qualified product requires all outputs in acceptance rules (e.g., assemble_unit, tune_unit, package_unit).
- **Dependency-W02-R18**: Missing intermediate steps (e.g., assemble_unit) cause submission failure.

## Execution Checklist
1. **Assemble Unit**: Run `assemble_unit` using formed core and activated joint (pre-supplied).  
   - Input: `form_core`, `activate_joint` (from starting_stock).  
   - Output: `assemble_unit`.  

2. **Tune Unit**: Run `tune_unit` using assembled unit.  
   - Input: `assemble_unit` (from step 1).  
   - Output: `tune_unit`.  

3. **Package Unit**: Run `package_unit` using tuned unit.  
   - Input: `tune_unit` (from step 2).  
   - Output: `package_unit`.  

4. **Submit**: Use `finish_work_order` to submit the completed product-luma.  
   - Ensure all required outputs (`assemble_unit`, `tune_unit`, `package_unit`) are present.  

## Cautions
- **Prerequisite Check**: Verify all inputs are available before executing each step.  
- **No Redundancy**: Avoid repeating completed operations (e.g., `form_core` is already present).  
- **Resource Management**: Track work units (24 available) and calls (32 remaining).  
- **Submission Rule**: Only use `finish_work_order` when all acceptance criteria are met.  

Current observations and environment feedback always override this skill.
# Product-Luma Assembly Sequence

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Produce a qualified product-luma by sequentially executing core formation, joint activation, shaping, unit assembly, tuning, packaging, and final submission.

## Possible Strategies
1. **Core Preparation**: Use `treat_core` (already in starting stock) to directly produce `form_core` via the `form_core` tool.  
2. **Joint Processing**: Execute `shape_joint` followed by `activate_joint` to prepare the joint for assembly.  
3. **Assembly**: Use `assemble_unit` to combine the formed core and activated joint.  
4. **Final Steps**: Apply `tune_unit` to refine the assembly, then package it with `package_unit` before submission.  
5. **Submission**: Use `finish_work_order` to finalize the product-luma deliverable.

## Retrieved Lessons
- **Dependency-w01-r05**: The sequence `form_core → activate_joint → shape_joint → assemble_unit` is critical for product-luma acceptance.  
- **Dependency-w01-r02**: Confirm `treat_core` is present via `inspect` before executing `form_core`.  
- **Dependency-w01-r07**: `assemble_unit` is mandatory, and `tune_unit` must follow it for product-nova-like workflows.  

## Execution Checklist
1. **Inspect**: Verify `treat_core` is available in starting_stock.  
2. **Form Core**: Run `form_core` using `treat_core` as input.  
3. **Shape Joint**: Execute `shape_joint` to prepare the joint.  
4. **Activate Joint**: Run `activate_joint` to activate the shaped joint.  
5. **Assemble Unit**: Combine core and joint with `assemble_unit`.  
6. **Tune Unit**: Apply `tune_unit` to refine the assembled unit.  
7. **Package Unit**: Use `package_unit` to finalize preparation.  
8. **Submit**: Call `finish_work_order` to submit the completed product-luma.  

## Cautions
- **Resource Limits**: Monitor work_units (24 available) to avoid exceeding limits.  
- **Prerequisite Checks**: Ensure all prior steps (e.g., `form_core` before `assemble_unit`) are completed.  
- **No Redundancy**: Avoid repeating operations (e.g., `form_core` again) to prevent workpiece scrap.  
- **Submission Tool**: Use `finish_work_order` exclusively for product-luma, not `deliver`.  

Current observations and environment feedback always override this skill.
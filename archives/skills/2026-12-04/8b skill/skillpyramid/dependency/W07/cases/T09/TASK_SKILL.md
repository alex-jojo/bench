# Product Delivery Workflow

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Produce and deliver a qualified product by sequentially executing core formation, joint shaping/activation, assembly, tuning, and final delivery.

## Possible Strategies
1. Execute core formation (`form_core`) and treatment (`treat_core`) first to establish foundational components.
2. Shape and activate joints (`shape_joint` → `activate_joint`) to prepare connection points.
3. Assemble unit (`assemble_unit`) using processed core and joint outputs.
4. Tune the assembled unit (`tune_unit`) to ensure compliance.
5. Submit the final product for delivery using the `deliver` tool.

## Retrieved Lessons
- **Core Preparation**: `form_core` and `treat_core` are prerequisites (from product-nova-acceptance).
- **Joint Processing**: `shape_joint` and `activate_joint` must precede `assemble_unit` (from dependency-w07-r04).
- **Final Tuning**: `tune_unit` is required before delivery (from product-nova-acceptance).
- **Submission**: Use `deliver` for product delivery (from dependency-w07-r09).

## Execution Checklist
1. **Form Core**: Run `form_core` to produce `output:form_core` (1 work unit).  
   - Verify `form_core` appears in `available_outputs` via `inspect`.

2. **Treat Core**: Run `treat_core` to produce `output:treat_core` (1 work unit).  
   - Confirm `treat_core` is in `available_outputs` after execution.

3. **Shape Joint**: Run `shape_joint` to produce `output:shape_joint` (1 work unit).  
   - Ensure `shape_joint` is available before proceeding.

4. **Activate Joint**: Run `activate_joint` to produce `output:activate_joint` (1 work unit).  
   - Validate `activate_joint` is in `available_outputs`.

5. **Assemble Unit**: Run `assemble_unit` using `form_core`, `treat_core`, `shape_joint`, and `activate_joint` (1 work unit).  
   - Check `assemble_unit` appears in `available_outputs` post-execution.

6. **Tune Unit**: Run `tune_unit` to finalize the product (1 work unit).  
   - Confirm `tune_unit` is added to `available_outputs`.

7. **Deliver Product**: Use `deliver` to submit the completed product for delivery acceptance.  
   - Ensure all required outputs are in `available_outputs` before execution.

## Cautions
- **Resource Limits**: Monitor work units (24 available) and remaining calls (32). Avoid overextending.
- **Prerequisite Checks**: Use `inspect` after each step to verify outputs and resource status.
- **No Redundancy**: Do not repeat completed operations (e.g., `form_core` or `tune_unit`).
- **Submission Tool**: Use `deliver` explicitly for final delivery, not `finish_work_order`.

Current observations and environment feedback always override this skill.
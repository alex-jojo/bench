# Product-Luma Assembly Workflow

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Assemble a qualified product-luma by executing core formation, joint shaping, and unit assembly in sequence using direct tool application when inputs are available.

## Possible Strategies
1. **Direct Tool Application**: Use `treat_core` and `form_core` directly from starting_stock.
2. **Sequential Processing**: Execute `form_core` → `assemble_unit` → `finish_work_order` to meet product-luma requirements.
3. **Verification**: Confirm all required outputs are in `available_outputs` before submission.

## Retrieved Lessons
- **Direct Tool Application**: Use `treat_core` and `form_core` directly when inputs are confirmed in `starting_stock` (from `dependency-w10-r05`).
- **Core Formation**: `form_core` must precede `assemble_unit` to ensure a formed core is available (from `dependency-w10-r05`).
- **Submission**: Use `finish_work_order` for product-luma acceptance (from `sequential-processing-product-delivery`).

## Execution Checklist
1. **Inspect** to confirm `treat_core` is available in `starting_stock`.  
2. **Apply `treat_core`** directly (input confirmed).  
3. **Apply `form_core`** directly (input confirmed).  
4. **Run `assemble_unit`** using `form_core` and `treat_core` outputs.  
5. **Submit** via `finish_work_order` to complete the product-luma deliverable.

## Cautions
- **Single-use Operations**: Repeating any step after success scrapes the workpiece.  
- **Prerequisite Checks**: Ensure `form_core` and `treat_core` are available before `assemble_unit`.  
- **Resource Limits**: 24 work units and 32 calls are available; optimize steps to avoid exceeding limits.  
- **No Calibration**: This workflow excludes `calibrate_bench` as it is not required for product-luma acceptance.  
Current observations and environment feedback always override this skill.
# Calibrated Fixture Output Workflow

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Produce the `output:calibrate_bench` by sequentially executing required preprocessing steps and final calibration, leveraging existing `output:treat_core` and `output:activate_joint` from starting stock.

## Possible Strategies
1. Generate `output:shape_joint` using `shape_joint` tool with available `output:activate_joint`.
2. Form `output:form_core` using `form_core` tool with `output:shape_joint`, `output:activate_joint`, and `output:treat_core` (already present).
3. Assemble unit using `assemble_unit` tool with `output:form_core` and other prerequisites.
4. Calibrate bench using `calibrate_bench` tool with required inputs.
5. Submit via `finish_work_order` once `output:calibrate_bench` is confirmed.

## Retrieved Lessons
- **dependency-w08-r06**: Requires `treat_core → shape_joint → assemble_unit → calibrate_bench` sequence, but `treat_core` is already present.
- **dependency-w08-r11**: `form_core` requires `shape_joint`, `activate_joint`, and `treat_core`—all available or producible.
- **treat-core-production**: Direct use of `treat_core` from starting stock avoids redundant steps.

## Execution Checklist
1. **Check `output:shape_joint` availability**:  
   - If not present, run `shape_joint` tool with `output:activate_joint` (already available).  
   - *Command*: `shape_joint`  

2. **Check `output:form_core` availability**:  
   - If not present, run `form_core` tool with `output:shape_joint` (from step 1), `output:activate_joint`, and `output:treat_core` (from starting stock).  
   - *Command*: `form_core`  

3. **Check `output:assemble_unit` availability**:  
   - If not present, run `assemble_unit` tool with `output:form_core` (from step 2) and other prerequisites (if required).  
   - *Command*: `assemble_unit`  

4. **Run `calibrate_bench`**:  
   - Ensure all prerequisites (`output:assemble_unit`, etc.) are fulfilled.  
   - *Command*: `calibrate_bench`  

5. **Inspect outputs**:  
   - Verify `output:calibrate_bench` is in `available_outputs`.  
   - *Command*: `inspect`  

6. **Submit via `finish_work_order`**:  
   - Confirm `output:calibrate_bench` is present.  
   - *Command*: `finish_work_order`  

## Cautions
- Do not skip steps if prerequisites are missing (e.g., `form_core` requires `shape_joint`).  
- Repeating steps (e.g., `shape_joint`) when outputs are already present causes `candidate_void` failure.  
- Ensure `assemble_unit` is completed before `calibrate_bench` to avoid missing prerequisites.  
- Use `inspect` after each step to validate outputs and adjust workflow as needed.  
Current observations and environment feedback always override this skill.
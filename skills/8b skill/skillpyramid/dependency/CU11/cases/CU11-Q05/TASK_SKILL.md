# Preview and Print Installation Skill

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Install Preview and Print components to meet the target requirement of having both `preview_ready` and `print_ready` outputs available.

## Possible Strategies
1. Verify current available outputs and resource status using `inspect`
2. Install missing components in the required order
3. Submit the completed installation when all prerequisites are met

## Retrieved Lessons
- **Foundation Dependency Pattern**: The `install-runtime-glyph-font-sequence` skill shows that foundational components (runtime, glyph, font) must be installed first for higher-level components. However, these are already present in starting_stock, so no reinstallation is needed.
- **Preview Readiness Sequence**: The `dependency-cu11-cu11-r11` skill demonstrates that preview readiness typically requires a full sequence including layout, PDF, and screen. However, this task only requires `preview_ready` and `print_ready`, so we will focus on directly installing these two components.
- **Resource Management**: From `dependency-cu11-cu11-r17`, we know each installation consumes 1 work unit and 1 call. With 11 work units and 13 calls available, installing two components is feasible.

## Execution Checklist
1. **Initial Inspection**  
   - Use `inspect` to confirm `font_ready`, `glyph_ready`, and `runtime_ready` are present (already in starting_stock)  
   - Verify work units (11 remaining) and calls (13 remaining)  

2. **Install Preview Component**  
   - Execute `install_preview` to produce `preview_ready`  
   - Confirm `preview_ready` appears in `available_outputs`  
   - Work units: 10 remaining | Calls: 12 remaining  

3. **Install Print Component**  
   - Execute `install_print` to produce `print_ready`  
   - Confirm `print_ready` appears in `available_outputs`  
   - Work units: 9 remaining | Calls: 11 remaining  

4. **Final Verification**  
   - Re-inspect to ensure both `preview_ready` and `print_ready` are in `available_outputs`  
   - Confirm no missing prerequisites or image voiding  

5. **Submit Installation**  
   - Execute `submit_installation` to finalize the work order  

## Cautions
- **Prerequisite Awareness**: While foundation components are already present, ensure no hidden dependencies exist for `preview_ready` or `print_ready`  
- **Resource Monitoring**: Track work units and calls to avoid exceeding limits before submission  
- **Order Sensitivity**: Installing components out of sequence (e.g., submitting before both are ready) will void the image  
- **Submission Timing**: Only submit when both `preview_ready` and `print_ready` are confirmed in `available_outputs`  

Current observations and environment feedback always override this skill.
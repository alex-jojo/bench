# Install Print Ready Workstation

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Install the Print component to produce `print_ready` while adhering to dependency rules and resource constraints.

## Possible Strategies
1. Validate prerequisites using `inspect` to confirm `glyph_ready` and `runtime_ready` are available (already in starting_stock)
2. Directly install `print_ready` via `install_print` since it's the explicitly requested output
3. Submit the completed installation once all required outputs are ready

## Retrieved Lessons
- **Prerequisite Validation**: Use `inspect` to confirm dependencies before installation (from dependency-cu09-cu09-r06)
- **Direct Installation**: Install `install_print` directly when prerequisites are confirmed (from dependency-cu09-cu09-r03)
- **Resource Management**: Track work units and remaining calls during installation (from dependency-cu09-cu09-r08)

## Execution Checklist
1. **Check Completion**:  
   - Use `inspect` to verify `print_ready` is not already in `available_outputs`  
   - Confirm `glyph_ready` and `runtime_ready` are present from starting_stock

2. **Install Print Component**:  
   - Execute `install_print` to produce `print_ready`  
   - Consumes 1 work unit (remaining_work_units = 11 → 10)

3. **Submit Installation**:  
   - Use `submit_installation` to finalize the work order  
   - Requires all requested outputs (`print_ready`) to be in `available_outputs`

## Cautions
- Assumes no additional hidden dependencies beyond `glyph_ready` and `runtime_ready`  
- Installation failure could occur if prerequisites are missing (though starting_stock includes required components)  
- Submit only when all requested outputs are confirmed ready in `available_outputs`  
- Monitor remaining calls (13 → 12 → 11) to avoid exceeding limits
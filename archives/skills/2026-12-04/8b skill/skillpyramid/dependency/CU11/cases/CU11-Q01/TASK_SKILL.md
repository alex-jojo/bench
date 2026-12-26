# Install Export and Preview Workstation

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Install the Export and Preview components to meet the workstation's target requirements, leveraging existing runtime and text readiness.

## Possible Strategies
1. Verify runtime readiness (already in starting_stock)
2. Install Export component using `install_export`
3. Install Preview component using `install_preview`
4. Submit installation when both required outputs are ready

## Retrieved Lessons
- **Runtime Prerequisite**: Must confirm `runtime_ready` is available before installing dependent components (from `install-runtime` and `dependency-cu11-cu11-r11`)
- **Parallel Installation**: Independent components like `export_ready` and `preview_ready` can be installed sequentially without dependency conflicts (from `dependency-cu11-cu11-r01`)
- **Resource Management**: Each installation consumes 1 work unit from the available pool (from `dependency-cu11-cu11-r06`)

## Execution Checklist
1. **Verify Runtime Readiness**: 
   - Check `available_outputs` contains `runtime_ready` (already in starting_stock)
   - Use `inspect` to confirm no missing prerequisites

2. **Install Export Component**: 
   - Execute `install_export` 
   - Confirm `export_ready` appears in `available_outputs`

3. **Install Preview Component**: 
   - Execute `install_preview` 
   - Confirm `preview_ready` appears in `available_outputs`

4. **Submit Installation**: 
   - Use `submit_installation` when both `export_ready` and `preview_ready` are in `available_outputs`
   - Ensure remaining work units (11 → 9 after two installations) are sufficient

## Cautions
- **No Overlap**: Do not install redundant components like `font_ready` or `glyph_ready` already in starting_stock
- **Single-Use Constraint**: Installing components when prerequisites are missing voids the image
- **Order Flexibility**: Export and Preview can be installed in any order as they are independent after runtime is confirmed
- **Resource Awareness**: Track work units (11 available) and remaining calls (13) to avoid premature exhaustion

Current observations and environment feedback always override this skill.
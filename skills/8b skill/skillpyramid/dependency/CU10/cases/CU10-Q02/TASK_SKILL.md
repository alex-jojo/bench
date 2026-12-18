# Install Export Component for Workstation

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Install the Export component to produce `export_ready` output, leveraging existing prerequisites from starting_stock.

## Possible Strategies
1. Verify `export_ready` is not already available in `available_outputs`
2. Install Export component via `install_export` tool
3. Submit completed workstation with `export_ready`

## Retrieved Lessons
- **Runtime Prerequisite Check**: Confirm `runtime_ready` is available from starting_stock (already present)
- **Prerequisite Validation**: Ensure no missing dependencies beyond listed starting_stock components
- **Single-Use Constraint**: Avoid installing components with missing prerequisites to prevent image voiding

## Execution Checklist
1. **Inspect Available Outputs**: 
   - Check if `export_ready` is already in `available_outputs`
   - Verify `runtime_ready` is present from starting_stock

2. **Install Export Component**:
   - Execute `install_export` to produce `export_ready`
   - Confirm installation succeeds without missing prerequisites

3. **Submit Installation**:
   - Call `submit_installation` when `export_ready` is confirmed in `available_outputs`
   - Ensure no additional required outputs remain unmet

## Cautions
- **Prerequisite Risk**: If `export_ready` fails, verify if missing dependencies like `layout_ready` or `pdf_ready` are required (not listed in starting_stock)
- **Single-Use Constraint**: Installing with missing prerequisites permanently voids the image
- **Work Unit Management**: Use remaining work_units efficiently (11 available)
- **Submission Timing**: Submit only when `export_ready` is confirmed in `available_outputs`

Current observations and environment feedback always override this skill.
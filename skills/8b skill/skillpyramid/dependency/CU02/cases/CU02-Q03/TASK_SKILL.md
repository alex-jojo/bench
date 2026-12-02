# Install Print Ready Workstation

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Install the Print component to achieve the `print_ready` output and submit the work order when complete.

## Possible Strategies
1. Verify available outputs and resource status using `inspect`
2. Install the Print component directly since it's the target output
3. Submit the installation once `print_ready` is confirmed

## Retrieved Lessons
- **Prerequisite Validation**: Confirm all required components are available before installation (from sequential-dependency-chain)
- **Target Prioritization**: Focus on the required output (`print_ready`) rather than unrelated components (from dependency-cu02-cu02-r03)
- **Installation Safety**: Avoid installing components with missing prerequisites to prevent image voiding (from dependency-cu02-cu02-r16)

## Execution Checklist
1. **Inspect Initial State**: 
   - Use `inspect` to confirm `glyph_ready` and `runtime_ready` are available
   - Verify 11 work units and 13 remaining calls are available

2. **Install Print Component**: 
   - Execute `install_print` to produce `print_ready`
   - This step consumes 1 work unit (remaining calls: 12, work units: 10)

3. **Submit Installation**: 
   - Use `submit_installation` when `print_ready` appears in `available_outputs`
   - Final call consumes 1 remaining call

## Cautions
- Assumes no hidden dependencies for `print_ready` beyond `glyph_ready` and `runtime_ready`
- Requires valid work units and remaining calls for installation
- If `print_ready` fails, verify all prerequisites are met before retrying
- Submission is final and ends the work order

Current observations and environment feedback always override this skill.
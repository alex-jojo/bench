# Install Export, Preview, and Print Components

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Install Preview and Print components to satisfy the target output of having Export, Preview, and Print ready, leveraging existing Export component from starting_stock.

## Possible Strategies
1. Confirm Export is already available from starting_stock
2. Install Preview component using install_preview tool
3. Install Print component using install_print tool
4. Submit installation when all required outputs are available

## Retrieved Lessons
- Use direct installation for components with no missing prerequisites
- Verify available_outputs before submission
- Avoid redundant installations of already available components

## Execution Checklist
- **Check Export Availability**: Confirm `export_ready` is in `available_outputs` (already provided in starting_stock)
- **Install Preview**: Execute `install_preview` to produce `preview_ready` (consumes 1 work unit)
- **Install Print**: Execute `install_print` to produce `print_ready` (consumes 1 work unit)
- **Submit Installation**: Use `submit_installation` when `export_ready`, `preview_ready`, and `print_ready` are all in `available_outputs`

## Cautions
- Do not install `export_ready` as it is already available
- Ensure `preview_ready` and `print_ready` have no missing prerequisites (confirmed by starting_stock)
- Monitor work_units: 11 units available for 2 installation attempts
- Submit only when all required outputs are present in `available_outputs`

Current observations and environment feedback always override this skill.
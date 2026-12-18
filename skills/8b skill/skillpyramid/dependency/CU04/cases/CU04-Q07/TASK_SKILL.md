# Install Export and Print Components

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Install the Export and Print components directly to achieve `export_ready` and `print_ready` outputs when no prerequisites are required.

## Possible Strategies
1. Install `export_ready` using `install_export` tool
2. Install `print_ready` using `install_print` tool
3. Submit installation when both outputs are confirmed

## Retrieved Lessons
- **dependency-cu04-cu04-r01**: Export readiness typically requires runtime/glyph prerequisites, but this task starts with no components so direct installation is valid
- **dependency-cu04-cu04-r07**: Layout readiness requires sequential installation with shared prerequisites, but this task only needs Export and Print
- **install-runtime-glyph**: Provides foundational installation pattern, but not required here since no prerequisites exist

## Execution Checklist
1. **Verify starting state**: Confirm no components are ready (`available_outputs` is empty)
2. **Install Export**: Use `install_export` tool (consumes 1 work unit)
3. **Install Print**: Use `install_print` tool (consumes 1 work unit)
4. **Check resources**: Ensure 9 work units remain (initial 11 - 2 used)
5. **Submit installation**: Use `submit_installation` tool when both `export_ready` and `print_ready` are in `available_outputs`

## Cautions
- Assumes no hidden dependencies between Export/Print and other components
- Verify work_units are available before installation (minimum 2 units required)
- Submission will end the work order immediately after execution
- No intermediate components need installation since starting_stock has no pre-installed elements

Current observations and environment feedback always override this skill.
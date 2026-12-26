# Export Installation Sequence Validation

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Validate and execute the Export component installation when starting_stock includes font, glyph, runtime, and text readiness.

## Possible Strategies
1. Inspect the current available_outputs to confirm no missing prerequisites for Export.
2. Install Export directly if no prerequisites are missing.
3. Submit immediately after achieving export_ready to minimize calls.

## Retrieved Lessons
- **component-installation-dependency-validation-and-ordering**: Provides a framework for validating dependencies and ensuring correct installation order.
- **dependency-cu01-cu01-r01**: Suggests that Export may require prior installation of Runtime, Glyph, Font, Text, Layout, and PDF, but this is inferred from a single trajectory.
- **dependency-cu01-cu01-r02**: Indicates that Export may require Layout as a prerequisite, but this is not explicitly documented in tool definitions.

## Execution Checklist
1. **Inspect** the current available_outputs to confirm no unmet prerequisites for Export. This step ensures that installing Export will not void the work image.
2. **Install Export** using the `install_export` tool if no prerequisites are missing. This action produces `export_ready`.
3. **Submit** using `submit_installation` once `export_ready` is confirmed in available_outputs.

## Cautions
- Installing Export without verifying prerequisites risks voiding the work image. Always inspect first.
- Submission must only occur when `export_ready` is explicitly present in available_outputs.
- The dependency chain for Export is not fully documented. If Layout or other components are required, they must be installed first, but this is not confirmed by the current task context.

Current observations and environment feedback always override this skill.
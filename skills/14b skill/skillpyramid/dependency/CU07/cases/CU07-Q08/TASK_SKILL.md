# Export and Print Installation Sequence

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Install Export and Print components on a workstation with preloaded dependencies (font, glyph, layout, raster, runtime, text) while respecting resource constraints and avoiding image voiding.

## Possible Strategies
1. Use inspect to verify current available outputs and remaining resources
2. Install Export component if not already present
3. Install Print component if not already present
4. Submit when both required outputs are ready

## Retrieved Lessons
- Use sequence management to validate prerequisites before installation (component-installation-sequence-management)
- Print installation requires Glyph, Font, Text, and Layout components to be present (dependency-cu07-cu07-r14)
- Avoid reinstalling components already in available_outputs (dependency-cu07-cu07-r05)

## Execution Checklist
1. [inspect] Verify current available_outputs and remaining work_units
2. If export_ready not in available_outputs:
   - [install_export] Install Export component (consumes 1 work unit)
3. If print_ready not in available_outputs:
   - [install_print] Install Print component (consumes 1 work unit)
4. [submit_installation] Submit when both export_ready and print_ready are in available_outputs

## Cautions
- Do not install components with unmet prerequisites (check available_outputs first)
- Do not reinstall components already present in available_outputs
- Monitor work_units to ensure sufficient resources for installation
- Submit only when both required outputs (export_ready and print_ready) are confirmed

Current observations and environment feedback always override this skill.
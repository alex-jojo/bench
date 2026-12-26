# Targeted Component Installation for Export, Preview, and Print

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Install missing components (Export, Preview, Print) when they are explicitly required and not already present in the starting stock, following resource constraints and submission rules.

## Possible Strategies
1. Verify required outputs (export_ready, preview_ready, print_ready) are not already present in starting_stock
2. Install missing components using corresponding install tools
3. Submit installation when all required outputs are ready

## Retrieved Lessons
- **Component Installation Prerequisite Chain Pattern**: Provides framework for managing installation sequences when dependencies exist, though no explicit dependencies are indicated for this task
- **Component Installation Prerequisite Chain Validation**: Ensures proper validation of installation steps, though no dependencies are indicated for this task
- **Component Installation Prerequisite Chain Management**: Offers pattern for ordered installations, though no dependencies are indicated for this task

## Execution Checklist
1. **Inspect** available_outputs to confirm export_ready, preview_ready, and print_ready are not already present
2. **Install Export** using `install_export` if not already ready
3. **Install Preview** using `install_preview` if not already ready
4. **Install Print** using `install_print` if not already ready
5. **Submit Installation** using `submit_installation` only when all required outputs (export_ready, preview_ready, print_ready) are confirmed ready

## Cautions
- Do not install components that are already present in starting_stock (font_ready, glyph_ready, runtime_ready)
- Ensure work_units are sufficient before attempting installations (11 available, 3 required for installations)
- Submit only when all required outputs are confirmed ready
- Avoid installing components in parallel if dependencies require strict ordering (no dependencies indicated for this task)

Current observations and environment feedback always override this skill.
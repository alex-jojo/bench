# Export, Preview, and Print Installation Workflow

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Install Export, Preview, and Print components on a workstation with dependency checks and submission optimization, ensuring minimal calls and no image voiding.

## Possible Strategies
1. **Inspect** current available outputs and resource status to confirm missing required components.
2. **Install** missing components (Export, Preview, Print) in dependency-compliant order if applicable.
3. **Submit** installation when all required outputs are ready.

## Retrieved Lessons
- **Component Installation with Hierarchical Dependency Workflow** (component-installation-hierarchical-dependency-workflow): Provides framework for sequential dependency verification and installation.
- **Component Installation with Prerequisite Dependencies** (component-installation-prerequisite-dependencies): Emphasizes prerequisite checks before component installation.

## Execution Checklist
1. **Inspect** the current available_outputs and remaining resources to confirm that export_ready, preview_ready, and print_ready are not already present (they are not in starting_stock).
2. **Install Export** using `install_export` if not already ready. This requires runtime_ready (already present in starting_stock).
3. **Install Preview** using `install_preview` if not already ready. This requires runtime_ready (already present in starting_stock).
4. **Install Print** using `install_print` if not already ready. This requires runtime_ready (already present in starting_stock).
5. **Submit** the work order using `submit_installation` only after all three required outputs (export_ready, preview_ready, print_ready) are confirmed in available_outputs.

## Cautions
- Avoid reinstalling components already present in starting_stock (font_ready, glyph_ready, runtime_ready).
- Ensure work_units are sufficient for installation attempts (current work_units = 11).
- Submit only when all required outputs are explicitly ready to avoid unnecessary installations.
- Reordering installations may void the image if dependencies are not respected (though no explicit dependencies are listed for Export, Preview, or Print in this task).

Current observations and environment feedback always override this skill.
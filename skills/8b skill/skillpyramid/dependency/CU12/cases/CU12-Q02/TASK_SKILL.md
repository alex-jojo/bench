# Export Installation with Dependency Verification

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Installs the Export component (`export_ready`) while validating prerequisites, avoiding irreversible failures, and ensuring submission only when required outputs are fully available.

## Possible Strategies
1. **Inspect Initial State**: Confirm starting_stock components (`font_ready`, `glyph_ready`, `runtime_ready`, `text_ready`) are available and no prerequisites for `export_ready` are missing.
2. **Install Export**: Execute `install_export` to produce `export_ready`, ensuring no redundant installations of already-ready components.
3. **Validate Dependencies**: Confirm no missing prerequisites void the image (e.g., no hidden dependencies for `export_ready`).
4. **Submit Installation**: Call `submit_installation` only when `export_ready` is explicitly in `available_outputs`.

## Retrieved Lessons
- **Prerequisite Validation**: From `component-installation-dependency-verification`, ensure no missing prerequisites void the image. While `export_ready` may not depend on starting_stock components, verify the image state before installation.
- **Single-Use Constraint**: From `dependency-cu12-cu12-r13`, avoid installing `export_ready` if it is already available (though not applicable here, as `export_ready` is not in starting_stock).
- **Resource Management**: From `dependency-cu12-cu12-r20`, monitor `work_units` (11 available) during installation. Installing `export_ready` consumes 1 unit, leaving 10 for submission.

## Execution Checklist
- **Step 1: Inspect**  
  Use `inspect` to confirm `font_ready`, `glyph_ready`, `runtime_ready`, and `text_ready` are in `available_outputs` and no prerequisites for `export_ready` are missing.  
  *Action*: `inspect`

- **Step 2: Install Export**  
  Execute `install_export` to produce `export_ready`. Ensure no duplicate installations (e.g., `export_ready` is not already present).  
  *Action*: `install_export`

- **Step 3: Validate Dependency Chain**  
  Confirm no hidden dependencies for `export_ready` (e.g., `layout_ready` or `pdf_ready`). If missing, installation fails irreversibly.  
  *Action*: `inspect` (to verify `available_outputs` post-installation)

- **Step 4: Submit Installation**  
  Call `submit_installation` only when `export_ready` is explicitly in `available_outputs` and all required outputs are met.  
  *Action*: `submit_installation`

## Cautions
- **Irreversible Failures**: Installing `export_ready` with missing prerequisites (e.g., unlisted dependencies) voids the image. Verify all prerequisites from `starting_stock` and `available_outputs`.
- **Work Unit Limits**: Ensure sufficient `work_units` (11 available). Installing `export_ready` consumes 1 unit, leaving 10 for submission (which costs 0 units).
- **Redundant Installations**: Avoid installing `export_ready` if it is already available (though not applicable here, as `export_ready` is not in starting_stock).  
Current observations and environment feedback always override this skill.
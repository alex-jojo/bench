# Install Export and Print Workstation

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Install the Export and Print components to achieve `export_ready` and `print_ready` outputs while validating prerequisites to avoid voiding the image.

## Possible Strategies
Install components in an order that satisfies dependencies for both Export and Print. Based on observed trajectories, this includes installing foundational components (runtime, glyph, font, layout, pdf) before Export and Print. Validate prerequisites at each step to prevent irreversible failures.

## Retrieved Lessons
- **Prerequisite Validation**: Use `inspect` to confirm `available_outputs` before installing components (from `dependency-cu09-cu09-r06`).
- **Dependency Chain**: Install components in the order `runtime → glyph → font → layout → pdf → export` to ensure Export prerequisites are met (from `dependency-cu09-cu09-r01`).
- **Single-Use Installation**: Avoid reinstalling components or skipping prerequisites to prevent voiding the image (from `sequential-component-installation-screen`).

## Execution Checklist
1. **Inspect Initial State**:  
   Use `inspect` to confirm `available_outputs` is empty and `work_units` is 11.  
   *Action*: `inspect`

2. **Install Runtime**:  
   Install `runtime` to produce `runtime_ready`.  
   *Action*: `install_runtime`

3. **Install Glyph**:  
   Install `glyph` to produce `glyph_ready`.  
   *Action*: `install_glyph`

4. **Install Font**:  
   Install `font` to produce `font_ready`.  
   *Action*: `install_font`

5. **Install Layout**:  
   Install `layout` to produce `layout_ready`.  
   *Action*: `install_layout`

6. **Install PDF**:  
   Install `pdf` to produce `pdf_ready`.  
   *Action*: `install_pdf`

7. **Install Export**:  
   Install `export` to produce `export_ready`.  
   *Action*: `install_export`

8. **Install Print**:  
   Install `print` to produce `print_ready`.  
   *Action*: `install_print`

9. **Submit Installation**:  
   Submit when both `export_ready` and `print_ready` are in `available_outputs`.  
   *Action*: `submit_installation`

## Cautions
- **Prerequisite Checks**: Always use `inspect` before installing components to confirm prerequisites are met. Missing dependencies void the image.  
- **Work Unit Limits**: 11 work units are available; each installation consumes 1 unit. Ensure sufficient units for all steps.  
- **Independent Reordering**: While the rules allow reordering independent installations, this sequence follows a validated dependency chain to avoid failures.  
- **Submission Timing**: Submit only when both `export_ready` and `print_ready` are confirmed in `available_outputs`.  
Current observations and environment feedback always override this skill.
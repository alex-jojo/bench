# Install Preview and Print Workstation

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Install Preview and Print components on a workstation with existing foundational dependencies (font_ready, glyph_ready, runtime_ready) and ensure both preview_ready and print_ready outputs are achieved.

## Possible Strategies
1. Install missing core components (text, layout, raster, pdf) required for both Preview and Print
2. Install Preview-specific components (screen, preview)
3. Install Print-specific component (print)
4. Submit installation when both target outputs are confirmed

## Retrieved Lessons
- **Core Dependency Chain**: Requires installing text, layout, raster, and pdf components (dependency-cu08-cu08-r14)
- **Preview Readiness**: Needs screen and preview components after core sequence (dependency-cu08-cu08-r11)
- **Print Readiness**: Requires full core sequence before print installation (dependency-cu08-cu08-r14)
- **Strict Order**: Skipping or reordering steps voids the image (sequential-component-installation)

## Execution Checklist
- **Initial Inspection**: Confirm font_ready, glyph_ready, runtime_ready are present
- **Install text_ready**: Use `install_text` (requires 1 work unit)
- **Install layout_ready**: Use `install_layout` (requires 1 work unit)
- **Install raster_ready**: Use `install_raster` (requires 1 work unit)
- **Install pdf_ready**: Use `install_pdf` (requires 1 work unit)
- **Install screen_ready**: Use `install_screen` (requires 1 work unit)
- **Install preview_ready**: Use `install_preview` (requires 1 work unit)
- **Install print_ready**: Use `install_print` (requires 1 work unit)
- **Final Submission**: Use `submit_installation` only when both preview_ready and print_ready are confirmed in `available_outputs`

## Cautions
- **Prerequisite Enforcement**: Missing any core component (text, layout, raster, pdf) voids the image
- **Work Unit Allocation**: Requires 6 work units for core components + 2 for final steps = 8 total (within 11 available)
- **No Reinstallation**: Cannot reinstall font, glyph, or runtime as they are already present
- **Order Sensitivity**: Must install core components before preview/print-specific steps
- **Single Submission**: Only valid when both target outputs are confirmed

Current observations and environment feedback always override this skill.
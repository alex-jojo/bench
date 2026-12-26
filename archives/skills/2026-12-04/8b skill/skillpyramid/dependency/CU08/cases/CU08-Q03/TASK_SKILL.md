# Print Ready Installation Skill

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Install the Print component (`print_ready`) with required dependencies when starting with `glyph_ready` and `runtime_ready` components already available.

## Possible Strategies
1. Verify and install `text_ready` using the validated `runtime_ready → glyph_ready → font_ready → text_ready` sequence
2. Install `layout_ready` as a prerequisite for `print_ready`
3. Install `print_ready` directly
4. Submit the completed workstation

## Retrieved Lessons
- **Runtime-Glyph-Font-Text Sequence**: Must install `runtime_ready → glyph_ready → font_ready → text_ready` in order (from `runtime-glyph-font-text-installation`)
- **Layout Dependency**: `print_ready` requires `layout_ready` (from `dependency-cu08-cu08-r14`)
- **Prerequisite Validation**: Cannot install `print_ready` without its prerequisites (from `dependency-cu08-cu08-r06`)

## Execution Checklist
1. **Check Initial State**: 
   - Confirm `glyph_ready` and `runtime_ready` are in `available_outputs` (starting_stock)
   - Verify no other components (font_ready, text_ready) are already installed

2. **Install Text Readiness**:
   - Execute: `install_runtime` (already available, but required for sequence)
   - Execute: `install_glyph` (already available, but required for sequence)
   - Execute: `install_font` (not available)
   - Execute: `install_text` (not available)

3. **Verify Text Readiness**:
   - Confirm `text_ready` is in `available_outputs`

4. **Install Layout Component**:
   - Execute: `install_layout` (requires `text_ready` as prerequisite)

5. **Install Print Component**:
   - Execute: `install_print` (requires `layout_ready` as prerequisite)

6. **Submit Installation**:
   - Execute: `submit_installation` when all required outputs (`print_ready`) are ready

## Cautions
- Installing with missing prerequisites (e.g., `layout_ready` before `text_ready`) voids the image
- Work units are limited (11 available). This sequence uses 4 units for text installation, 1 for layout, 1 for print = 6 total
- Always verify `available_outputs` before installation to avoid redundant steps
- If any installation fails, the image is permanently voided and the order ends
- The sequence must be completed before submission
# Export-Preview-Print Installation

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Component installation for a workstation requiring export_ready, preview_ready, and print_ready outputs.

## Possible Strategies
Install only the components explicitly required for the target output, verifying dependencies through inspection. Follow proven installation sequences from retrieved skills while avoiding redundant installations.

## Retrieved Lessons
- **Preview Installation Sequence (r11):** Preview requires sequential installation of runtime → glyph → font → text → raster → screen before preview. This sequence was validated in a case with no pre-installed components.
- **Print Dependency (r06):** Print requires unconfirmed prerequisites not explicitly listed in available outputs. Export may be a prerequisite, as it was present when Print failed in the observation.
- **Raster Installation (r16):** Raster depends on glyph, font, text, and layout. This aligns with the observed sequence in r11.

## Execution Checklist
1. **Inspect** available_outputs to confirm current state (export_ready is already present per starting_stock).
2. **Install Text** if missing (required for Preview per r11).
3. **Install Raster** if missing (required for Preview per r11).
4. **Install Screen** if missing (required for Preview per r11).
5. **Install Preview** after dependencies are satisfied.
6. **Install Print** if prerequisites are met (likely requires export_ready, which is already present).
7. **Submit** when all required outputs (export_ready, preview_ready, print_ready) are ready.

## Cautions
- Installing Preview without Text, Raster, and Screen will void the image (per r11). Always verify dependencies first.
- Print may require unconfirmed prerequisites (e.g., layout_ready or export_ready configurations). Inspect before installing.
- Avoid exceeding work_units (11 available) or remaining_calls (13 allowed). Prioritize minimal necessary installations.

Current observations and environment feedback always override this skill.
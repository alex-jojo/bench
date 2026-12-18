# Print Ready Installation

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Install the Print component to achieve `print_ready` output by ensuring all prerequisite components are installed through a validated sequence, then submit the completed workstation.

## Possible Strategies
1. Inspect available outputs to confirm prerequisite status
2. Install missing components from the sequential prerequisite sequence (glyph → font → text → layout → raster → pdf → export) if needed
3. Install Print component to produce `print_ready`
4. Submit when all required outputs are ready

## Retrieved Lessons
- Use the shared sequential installation pattern from dependency-cu07-cu07-r14 to ensure export_ready is available before installing Print
- Verify runtime readiness as a foundational requirement from dependency-cu07-cu07-r07
- Reuse shared sequences for text-related components from dependency-cu07-cu07-r19

## Execution Checklist
1. **Inspect available outputs** using `inspect` to confirm:
   - `runtime_ready` is present (already in starting stock)
   - `export_ready` is available (not in starting stock, requires installation)
2. **Install missing components** in sequence if needed:
   - If `export_ready` is not available, install `pdf` (install_pdf) and then `export` (install_export)
3. **Install Print** (install_print) to produce `print_ready`
4. **Submit installation** (submit_installation) when all required outputs are ready

## Cautions
- Installing with missing prerequisites (like `export_ready`) voids the image
- Ensure sufficient work units (11 available) for all installation steps
- Verify `print_ready` is available before submission
- Do not reorder components in the sequential installation sequence
Current observations and environment feedback always override this skill.
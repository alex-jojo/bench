# Export, Preview, and Print Installation

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Install Preview and Print components on a workstation where Export is already ready, following validated component installation sequences

## Possible Strategies
1. Verify export_ready is already present in starting_stock
2. Install missing Preview component using install_preview
3. Install missing Print component using install_print
4. Submit when all required outputs are ready

## Retrieved Lessons
- From dependency-cu07-cu07-r11: Preview requires validated sequence including layout_ready
- From dependency-cu07-cu07-r12: Preview installation needs prerequisite validation
- From dependency-cu07-cu07-r07: Layout component validation sequence management ensures proper ordering

## Execution Checklist
1. [inspect] Confirm export_ready is in available_outputs from starting_stock
2. [install_preview] Install Preview component (requires layout_ready which is already present)
3. [install_print] Install Print component (no known prerequisites)
4. [submit_installation] Submit when all required outputs (export_ready, preview_ready, print_ready) are present

## Cautions
- Do not reinstall export_ready which is already marked as ready
- Verify layout_ready is present before installing preview_ready
- Confirm work_units (11 available) are sufficient for installation attempts
- Do not assume Print has no prerequisites - validate if errors occur

Current observations and environment feedback always override this skill.
# Export, Preview, and Print Installation Workflow

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Install Preview and Print components to fulfill the requirement of having Export, Preview, and Print ready, leveraging existing Export and Text readiness from starting_stock.

## Possible Strategies
1. Confirm Export is already available (export_ready in starting_stock)
2. Install Preview (preview_ready) directly since no dependencies are missing
3. Install Print (print_ready) using existing Layout readiness from starting_stock
4. Submit installation when all required outputs are available

## Retrieved Lessons
- **dependency-cu08-cu08-r14**: Print requires Layout readiness, which is already present in starting_stock
- **dependency-cu08-cu08-r09**: Reuse Text readiness from starting_stock for downstream components
- **runtime-glyph-font-text-installation**: Validate dependency sequencing patterns for modularity

## Execution Checklist
- **Confirm export_ready is present** (already in starting_stock)
- **Install preview_ready** using install_preview tool
- **Install print_ready** using install_print tool
- **Submit installation** via submit_installation when all required outputs are available

## Cautions
- Installing components with missing prerequisites (e.g., missing Layout for Print) will void the image
- Work units are limited (11 available); each installation costs 1 call
- Submission requires all three outputs (export_ready, preview_ready, print_ready) to be present
- Do not install unnecessary components (e.g., Font, Glyph) that are already in starting_stock

Current observations and environment feedback always override this skill.
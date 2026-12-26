# Preview and Print Installation

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Install the Preview and Print components on a workstation where the base dependencies (runtime, glyph, font, text) are already satisfied.

## Possible Strategies
Install missing Preview and Print components using direct installation tools, ensuring dependencies are met before installation. Submit when both are ready.

## Retrieved Lessons
- **runtime-glyph-font-text-chain**: Confirms that the base dependencies (runtime, glyph, font, text) are already satisfied in the starting stock.
- **dependency-cu05-cu05-r14**: Print installation requires only the base dependency chain, which is already satisfied.
- **dependency-cu05-cu05-r12**: Preview installation may require Layout as a prerequisite, which is not present in the starting stock.

## Execution Checklist
1. **Inspect** the current state to confirm availability of `preview_ready` and `print_ready`. If missing:
   - **Install Layout** using `install_layout` (only if required for Preview).
   - **Install Preview** using `install_preview`.
   - **Install Print** using `install_print`.
2. **Submit** when both `preview_ready` and `print_ready` are confirmed in `available_outputs`.

## Cautions
- Installing a component that is already ready or installing with a missing prerequisite permanently voids the image and ends the order.
- Always verify dependencies before installation, especially for Preview, which may require Layout (not present in starting stock).
- Use `inspect` to confirm component readiness before installation to avoid irreversible voiding.

Current observations and environment feedback always override this skill.
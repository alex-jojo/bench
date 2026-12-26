# Preview and Print Installation

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Install Preview and Print components to achieve `preview_ready AND print_ready` while managing dependencies and optimizing work unit usage

## Possible Strategies
1. Use prerequisite validation to ensure installation order
2. Install only missing components (Preview and Print)
3. Submit when both required outputs are confirmed

## Retrieved Lessons
- prerequisite-dependency-management: Validate installation order to prevent image voiding
- dependency-cu03-cu03-r17: Check if components are already ready before installation
- dependency-cu03-cu03-r06: Verify glyph installation prerequisites are satisfied

## Execution Checklist
1. [inspect] Confirm starting_stock contains font_ready, glyph_ready, runtime_ready
2. [install_preview] If preview_ready not in available_outputs
3. [install_print] If print_ready not in available_outputs
4. [submit_installation] When both preview_ready and print_ready are confirmed in available_outputs

## Cautions
- Do not install components with missing prerequisites (could void image)
- Avoid redundant installations of already-ready components
- Work units are limited (11 available) - optimize installation sequence

Current observations and environment feedback always override this skill.
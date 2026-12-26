# Preview and Print Installation Sequence

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Install Preview and Print components on a workstation with minimal calls when required_output is preview_ready AND print_ready, leveraging existing ready outputs to avoid redundant operations.

## Possible Strategies
1. Verify starting_stock contains required prerequisites (font, glyph, layout, raster, runtime, screen, text)
2. Install Preview component if not already ready
3. Install Print component if not already ready
4. Submit when both preview_ready and print_ready are achieved

## Retrieved Lessons
- From dependency-cu07-cu07-r12: Preview installation requires validated sequence with runtime → glyph → font → text → layout → screen → preview dependencies, all of which are already satisfied in starting_stock
- From dependency-cu07-cu07-r14: Print installation requires Glyph, Font, Text, and Layout components (all present in starting_stock) plus unspecified system-level prerequisites

## Execution Checklist
1. Use inspect to confirm current available_outputs and remaining work_units
2. If preview_ready not in available_outputs, execute install_preview (costs 1 work unit)
3. If print_ready not in available_outputs, execute install_print (costs 1 work unit)
4. Use submit_installation when both preview_ready and print_ready are confirmed in available_outputs

## Cautions
- Do not reinstall components already present in starting_stock (font, glyph, layout, raster, runtime, screen, text)
- Verify work_units availability before executing installations (minimum 2 units required for both installations)
- Confirm system-level prerequisites for Print installation are satisfied (not explicitly defined in tool descriptions)
- Submit only when both preview_ready and print_ready are confirmed in available_outputs

Current observations and environment feedback always override this skill.
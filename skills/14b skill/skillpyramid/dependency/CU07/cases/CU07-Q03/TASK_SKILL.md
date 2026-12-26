# Print Installation Sequence Management

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Install the Print component with validated sequence management to achieve print_ready while avoiding image voiding

## Possible Strategies
Verify glyph_ready and runtime_ready are present, then install Print component directly since it's the only required output

## Retrieved Lessons
- dependency-cu07-cu07-r13: Install print with prerequisite sequence validation
- component-installation-sequence-management: Manage installation sequences to avoid image voiding
- dependency-cu07-cu07-r14: Print installation requires sequence management

## Execution Checklist
1. Use inspect to confirm available_outputs contains glyph_ready and runtime_ready from starting_stock
2. Verify no missing prerequisites for Print installation (based on task instruction and available_outputs)
3. Execute install_print to achieve print_ready
4. Confirm print_ready is in available_outputs
5. Use submit_installation when all required outputs are ready

## Cautions
- Must avoid installing Print if any prerequisites are missing, which would void the image
- Verify existing components first before installing Print
- Ensure work units are sufficient for installation sequence
- Cannot reinstall components already in available_outputs
- Must submit only when print_ready is confirmed

Current observations and environment feedback always override this skill.
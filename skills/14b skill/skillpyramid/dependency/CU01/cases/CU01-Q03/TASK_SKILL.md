# Print Installation with Prerequisites

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Component installation for print_ready when glyph_ready and runtime_ready are already present in starting_stock

## Possible Strategies
Verify existing prerequisites (glyph_ready, runtime_ready), install Print component directly since no additional dependencies are indicated, then submit when print_ready is achieved

## Retrieved Lessons
- component-installation-with-dependency-chain: High-level pattern for installing components with prerequisite dependencies
- dependency-cu01-cu01-r14: Print Installation Prerequisites (confirms glyph and runtime are foundational)

## Execution Checklist
1. Confirm glyph_ready and runtime_ready are present in starting_stock via inspection
2. Check if print_ready is already available in available_outputs
3. If print_ready is missing, execute install_print (costs 1 work unit)
4. After installation, inspect to confirm print_ready is in available_outputs
5. Execute submit_installation when print_ready is confirmed

## Cautions
- Installing Print when dependencies are missing will void the image
- Work units are limited (11 available) but installation only requires 1 unit
- Must not install components not required for print_ready (e.g., export, layout, pdf)
- Submit only when print_ready is explicitly confirmed in available_outputs

Current observations and environment feedback always override this skill.
# Export Preview Print Installation

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Component installation for a workstation requiring export_ready, preview_ready, and print_ready outputs when font, glyph, and runtime are already available

## Possible Strategies
Install required components in sequence after verifying prerequisites through inspection, then submit when all target outputs are ready. Prioritize dependency validation to avoid image voiding.

## Retrieved Lessons
- Dependency-Aware Installation for Target Output: Always validate prerequisites before installing components to avoid irreversible failures
- Component Installation with Dependency Chain Validation: Use inspection to confirm prerequisites and install components in sequence with verified dependencies
- Screen Installation Sequence: Consider component ordering based on observed successful sequences in similar tasks

## Execution Checklist
1. Use `inspect` to confirm current available outputs and verify no conflicting installations exist
2. Install `export` component if not already present in available outputs
3. Install `preview` component if not already present in available outputs
4. Install `print` component if not already present in available outputs
5. Verify all target outputs (export_ready, preview_ready, print_ready) are present in available_outputs
6. Submit installation using `submit_installation` when all required outputs are ready

## Cautions
- Installing components with missing prerequisites will void the image. Always validate dependencies through inspection first
- Work units are limited to 11. Avoid redundant operations that waste resources
- Submit only when all required outputs are explicitly ready in available_outputs
- Installing a component that is already present in available_outputs will void the image
- The Print component may have untested dependencies beyond the currently available outputs

Current observations and environment feedback always override this skill.
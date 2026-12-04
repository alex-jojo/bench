# Export, Preview, and Print Installation

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Install Export, Preview, and Print components on a workstation where font, glyph, and runtime are already present, minimizing calls and work unit usage.

## Possible Strategies
1. **Sequential Dependency Handling**: Install Export first (as it may be a prerequisite for Preview and Print), then Preview, then Print. This follows the pattern from retrieved skills that emphasize sequential dependency fulfillment.
2. **Immediate Submission**: Submit immediately after achieving all required outputs to avoid unnecessary steps and potential voiding of the image.

## Retrieved Lessons
- **Sequential Prerequisite Fulfillment**: From `sequential-prerequisite-fulfillment-and-immediate-submission-for-component-installation`, ensure prerequisites are met in sequence and submit immediately upon achieving the required output.
- **Print Installation Prerequisites**: From `dependency-cu06-cu06-r14`, be aware that Print may require unlisted dependencies beyond the current starting_stock.
- **Preview Installation Dependency Inference**: From `dependency-cu06-cu06-r08`, infer that Preview may require Export as a prerequisite.

## Execution Checklist
1. **Verify Pre-Existing Components**: Confirm font_ready, glyph_ready, and runtime_ready are already present in available_outputs (as stated in starting_stock).
2. **Install Export Component**: Execute `install_export` to produce export_ready. Ensure this is the first installation to avoid missing prerequisites for Preview and Print.
3. **Install Preview Component**: Execute `install_preview` to produce preview_ready. This step assumes Export is a prerequisite (inferred from previous failures).
4. **Install Print Component**: Execute `install_print` to produce print_ready. Be cautious, as Print may require additional unlisted dependencies (e.g., layout_ready or export_ready in addition to Preview).
5. **Verify All Required Outputs**: Use `inspect` to confirm export_ready, preview_ready, and print_ready are all present in available_outputs.
6. **Submit Installation**: Execute `submit_installation` immediately upon confirming all required outputs are ready.

## Cautions
- **Avoid Redundant Installations**: Do not reinstall components already present in starting_stock (e.g., font, glyph, runtime).
- **Prerequisite Verification**: Before installing any component, ensure its prerequisites are met. For example, Preview may require Export, and Print may require both Export and Preview.
- **Work Unit Optimization**: With only 11 work units available, optimize the installation sequence to minimize calls. Avoid installing non-required components (e.g., raster, layout) unless explicitly needed.
- **Image Voiding Risk**: Installing a component with unmet prerequisites (e.g., Print without required dependencies) will void the image and end the order. Always verify prerequisites via inspection before installation.

Current observations and environment feedback always override this skill.
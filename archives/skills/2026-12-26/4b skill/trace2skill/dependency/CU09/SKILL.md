---
name: component-upgrade
description: Complete work orders using dependencies learned from the current instance's recorded experience.
---

# Component upgrade skill

## Learning objective
Infer reusable processing and acceptance rules from the supplied work-order histories. Follow the public task/tool interface for the current work order.

### Prerequisite Check
Before installing any component, inspect available_outputs to confirm all required prerequisites are met. Do not install components that are already ready.

### Dependency Order
Install components in sequence: Export → Font → Glyph → Layout → PDF → Preview → Print → Raster → Runtime → Screen → Text. Layout must be installed before Export. Print requires Text and Font. Raster depends on Preview and Layout. PDF needs Runtime and Raster.

### Validation Checklist
After each installation, verify the produced output matches required_output. Submit only when all requested outputs are explicitly marked as ready in available_outputs. Always use inspect to validate available_outputs and episode_completed_operations before installation.

### Work Unit Management
Monitor work units to avoid exceeding limits during critical installations. Do not install components unrelated to required_output.

DO NOT install components out of order. DO NOT submit before all required outputs are explicitly listed in available_outputs. Use inspect to track progress and confirm each installation's success before proceeding.

### Workflow
1. Identify exact component needed for target output (e.g., `font_ready` requires `install_font`)
2. Install components in dependency order (e.g., `runtime_ready` → `glyph_ready` → `font_ready`)
3. Submit only when all required outputs are ready

### Validation
- Check available_outputs before installation
- Verify prerequisite components are installed
- Confirm all requested outputs are produced before submission


## Dependency Patterns

## Dependency Patterns
- Print requires Text and Font
- Raster depends on Preview and Layout
- PDF needs Runtime and Raster
- Layout must be installed before Export
- Text is a prerequisite for Print and PDF
---
name: component-upgrade
description: Complete work orders using dependencies learned from the current instance's recorded experience.
---

# Component upgrade skill

## Learning objective
Infer reusable processing and acceptance rules from the supplied work-order histories. Follow the public task/tool interface for the current work order.

Always inspect available_outputs before installation. Verify prerequisites using `inspect` and prioritize components explicitly needed for the target output. Install foundational components (Runtime, Glyph, Font, Text) before target components (Layout, Export, Print). Monitor work units and avoid non-essential installations like `glyph_ready`/`screen_ready`. Failure to validate dependencies or install unnecessary components will void the image. Confirm all requested outputs are ready before submission.


## New Section

## Key Workflow Principles

### Prioritize Required Output Directly
Identify the exact target output from `required_output` and install only those components. Avoid installing unnecessary components to minimize resource usage.

### Verify Prerequisites Before Installation
Check dependency relationships from `starting_stock` and `available_outputs` before installing components. Install foundational components (runtime, glyph, font) first to satisfy prerequisites. Use completed outputs to enable subsequent installations through systematic dependency chaining.

### Optimize Installation Order
Reorder independent installations to avoid redundant steps while maintaining workflow continuity. Install components with direct dependencies first, following the exact sequence from `starting_stock` to `required_output`.

### Validate Before Submitting
Always confirm all requested outputs are present in `available_outputs` before submitting. Use `inspect` to verify completeness. Submit only after complete dependency resolution and output validation.


### Critical Workflow Steps
1. Read `starting_stock` and `required_output`
2. Install only components necessary to achieve required outputs
3. Submit_installation immediately after all requested outputs are ready
4. Never install components not directly required
5. Use `inspect` to track completed operations and missing components
6. Validate dependencies systematically before installation attempts
7. Follow the installation sequence: runtime_ready → glyph_ready → font_ready → text_ready → layout_ready → export_ready → print_ready
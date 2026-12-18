---
name: dependency-cu11-cu11-r11
description: |
  Skill: Sequential Component Installation for Preview Readiness with Shared Foundation
---

### Skill: Sequential Component Installation for Preview Readiness with Shared Foundation  
**Supported Rules:**  
1. **Dependency Chain:** Install components in the order `Shared Foundation → Layout → PDF → Screen → Preview` to ensure all prerequisites for `preview_ready` are met. Each step adds a component that enables subsequent installations or directly contributes to the final output.  
2. **Resource Management:** Each installation consumes one work unit, requiring careful tracking to avoid depletion before submission.  
3. **Submission Timing:** Submit only after all required outputs (including `preview_ready`) are installed and verified.  

**Observations:**  
- The trajectory successfully installs components incrementally, with each step increasing `available_outputs` and reducing work units.  
- The final submission was accepted after `preview_ready` was added, confirming the sequence meets the target.  

**Unresolved Cases:**  
- **Alternative Orders:** Independent installations (e.g., installing `Preview` earlier) might work if dependencies are satisfied, but this case does not test such scenarios.  
- **Prerequisite Conflicts:** The evidence does not clarify if components like `Runtime` or `Screen` are strictly required for `Preview`, though their installation precedes it.  

**Caveats:**  
- This sequence is validated for the given conditions but does not guarantee success in all scenarios. Other valid orders may exist if dependencies are explicitly met.  
- The starting stock’s emptiness necessitates all installations, whereas scenarios with pre-existing components might differ.

## Purpose
Installs the shared foundational sequence for runtime → glyph → font, followed by layout, PDF, screen, and preview components for preview readiness.

## When to Use
- When requiring foundational components for preview workflows
- When starting with empty starting_stock or needing to reset component state

## Inputs / Expected Context
- Available work units (minimum 7 units required)
- No pre-installed components in starting_stock
- Legal installation order constraints must be respected

## Workflow
1. [reuse skill: install-runtime-glyph-font-sequence | when: runtime/glyph/font required | provides: foundational components]
2. [reuse skill: install_layout | when: layout required | provides: layout processing]
3. [reuse skill: install_pdf | when: pdf required | provides: pdf readiness]
4. [reuse skill: install_screen | when: screen required | provides: screen processing]
5. [reuse skill: install_preview | when: preview required | provides: preview_ready]

## Verification
- Confirm runtime_ready, glyph_ready, font_ready, layout_ready, pdf_ready, screen_ready, and preview_ready in available_outputs
- Ensure no image voiding through sequential installation
- Validate work unit consumption (7 units used)

## Constraints / Guardrails
- Must install shared sequence first, followed by layout → pdf → screen → preview
- Missing any component voids the image
- Each installation consumes 1 work unit
- Cannot install components out of sequence
- Requires 7 work units minimum
- The shared sequence must be installed first before proceeding to layout/pdf/screen/preview

## Output
Available_outputs containing runtime_ready, glyph_ready, font_ready, layout_ready, pdf_ready, screen_ready, and preview_ready

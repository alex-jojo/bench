# Complete skill directory

## File SKILL.md

---
name: component-upgrade
description: Complete work orders using dependencies learned from the current instance's recorded experience.
---

# Component upgrade skill

## Learning objective
Infer reusable processing and acceptance rules from the supplied work-order histories. Follow the public task/tool interface for the current work order.


## Dependency Verification Protocol
1. **Pre-Installation Inspection**: Use `inspect` to validate `available_outputs`, `remaining resources`, and `episode_completed_operations` before installation.
2. **Dependency Mapping**: Create dependency chains (e.g., Runtime → Glyph → Font → Layout → PDF → Export) to ensure prerequisites are met.
3. **Order Validation**: Install components in sequence (e.g., `runtime_ready` before `glyph_ready`).
4. **Irreversible Consequence Warning**: Skipping verification voids the image.

## Critical Workflow Steps
1. **Inspect First**: Confirm prerequisites via `inspect`.
2. **Verify Prerequisites**: Cross-reference task instructions and inspection data.
3. **Target Focus**: Install only components required for `required_output`.
4. **Submit When Ready**: Use `submit_installation` only when all outputs are verified.

## Failure Prevention Checklist
- [ ] Use `inspect` to confirm prerequisites
- [ ] Avoid installing components not directly required for the target
- [ ] Submit only when all requested outputs are explicitly verified

## Resource Conservation
- Install only components explicitly required by `required_output`
- Track work units to avoid overinstallation
- Submit immediately when targets are met to prevent waste


## Installation Order Dependencies
Follow target-specific sequences:
- **For export_ready**: Runtime → Glyph → Font → Layout → PDF → Export (see [Dependency Patterns](references/dependency-patterns.md))
- **For raster_ready**: Runtime → Glyph → Font → Text → Raster (see [Dependency Sequences](references/dependency-sequences.md))
- **For screen_ready**: Runtime → Glyph → Font → Layout → PDF → Screen
- **For preview_ready**: Runtime → Glyph → Font → Layout → PDF → Screen → Preview
Install only missing components; reuse existing outputs to avoid voiding the image.


## File references/dependency-patterns.md

---
name: dependency-patterns
description: Component installation sequences and prerequisite validation rules
---

# Dependency Patterns for Component Installation

## Core Installation Sequences

For `export_ready` target:
1. Install Runtime (runtime_ready)
2. Install Glyph (glyph_ready)
3. Install Font (font_ready)
4. Install Layout (layout_ready)
5. Install PDF (pdf_ready)
6. Install Export (export_ready)

For `layout_ready` target:
1. Install Runtime (runtime_ready)
2. Install Glyph (glyph_ready)
3. Install Font (font_ready)
4. Install Layout (layout_ready)

For `pdf_ready` target:
1. Install Runtime (runtime_ready)
2. Install Glyph (glyph_ready)
3. Install Font (font_ready)
4. Install Layout (layout_ready)
5. Install PDF (pdf_ready)

## Validation Rules
- Always check starting_stock for pre-existing components
- Confirm each prerequisite is in available_outputs before installing dependent components
- Submission requires all target outputs to be present in available_outputs

## Edge Cases
- If starting_stock includes runtime_ready, skip step 1
- If a component fails installation, the entire work order is voided

## File references/dependency-sequences.md

---
name: dependency-sequences
description: Example of required installation order for raster_ready
---

# Critical Installation Sequence for Raster Output

**Required Order:**
1. Install Runtime component (produces `runtime_ready`)
2. Install Glyph component (produces `glyph_ready`)
3. Install Font component (produces `font_ready`)
4. Install Text component (produces `text_ready`)
5. Install Raster component (produces `raster_ready`)

**Why This Order?**
- Raster depends on text rendering capabilities (Text)
- Text requires font support (Font)
- Font needs glyph processing (Glyph)
- All require runtime environment (Runtime)

**Validation Steps:**
- After each installation, inspect available_outputs
- Confirm each prerequisite is present before proceeding
- Submit only when `raster_ready` appears in available_outputs


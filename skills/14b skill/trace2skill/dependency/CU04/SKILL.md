# Complete skill directory

## File SKILL.md

---
name: component-upgrade
description: Complete work orders using dependencies learned from the current instance's recorded experience.
---

# Component upgrade skill

## Learning objective
Infer reusable processing and acceptance rules from the supplied work-order histories. Follow the public task/tool interface for the current work order.


## Installation Workflow
1. Use `inspect` to map dependencies for the target component before installation
2. Verify all prerequisites are satisfied in available_outputs
3. Prioritize installing only components required for the final output
4. Avoid installing unrelated components that do not contribute to the target


## Prerequisite Validation
- Always check episode_completed_operations for prior installations
- Confirm no missing_processing_prerequisite errors exist
- Use inspect to validate full dependency chains before committing installations
- Validate prerequisites explicitly: Check required dependencies (e.g., `layout_ready`, `export_ready` for `pdf_ready`) are present in `available_outputs`
- Install in dependency order: Prioritize prerequisites before target components
- Avoid assumptions: Never assume dependencies are satisfied; always verify explicitly


## Submission Protocol
- Submit immediately when required_output is achieved using `submit_installation`
- Do not install additional components after target completion
- Check starting_stock and required_output first to identify only necessary components


## Dependency Installation Sequence
Install components in this verified order: Runtime → Glyph → Font → Text (when text_ready is required) → Layout → PDF → Raster/Export. Only install missing components in this sequence to avoid image voiding. Verify each installation produces the required output (e.g., runtime_ready after install_runtime) and inspect available_outputs after each step to confirm dependencies are satisfied.


## Verification Steps
1. Inspect starting_stock to confirm initial available_outputs match the task's recorded history.
2. Validate required_output against the work_order_id's explicit target (e.g., 'raster_ready') before installing components.
3. Use `inspect` to verify progress after each installation and confirm prerequisites are met.


## Work Unit Management
- Each installation consumes 1 work unit.
- Monitor remaining work units to avoid exhausting resources before completing required installations.
- Submission requires 0 work units but must wait for required_output readiness.


## Critical Warnings
- ❌ Do not install components unrelated to required_output
- ⚠️ Always validate prerequisites with `inspect` before installation
- ⚠️ Focus on runtime_ready as base prerequisite when present


## Installation Dependencies

1. **Runtime prerequisite**: Always install `install_runtime` before attempting `install_font`.
2. **Intermediate steps allowed**: `install_glyph` may be executed between `runtime_ready` and `font_ready` without conflict.
3. **Minimal installation paths**: Only install components necessary to satisfy required_output.
4. **Dependency validation**: Verify prerequisites using `inspect` before installing a component (e.g., Runtime must precede Glyph).


### References
- [Dependency Order Guidelines](references/dependency-order.md): Detailed prerequisite relationships and validation checks for component installations.

- [dependency-patterns](references/dependency-patterns.md)


## File references/dependency-order.md

---
name: dependency-order
description: Component installation prerequisite sequence and validation rules
---

# Dependency Order Guidelines

## Required Installation Sequence
Install components in this order to satisfy prerequisites:
1. Runtime (runtime_ready)
2. Glyph (glyph_ready)
3. Font (font_ready)
4. Text (text_ready)
5. Layout (layout_ready)
6. PDF (pdf_ready)
7. Raster (raster_ready) / Export (export_ready)

## Validation Rules
- Only install a component if all prior dependencies in the sequence are complete
- Confirm each installation's output appears in available_outputs
- Submit only when required_output is present in available_outputs
- Use `inspect` to verify progress after each installation

## File references/dependency-patterns.md

---
name: dependency-patterns
description: Detailed analysis of component relationships and validation checks
---

# Component Dependency Patterns

## Critical Sequences
**Export Dependency Chain** (from CU04-R01 success):
1. `install_runtime` → `runtime_ready`
2. `install_glyph` → `glyph_ready`
3. `install_font` → `font_ready`
4. `install_text` → `text_ready`
5. `install_layout` → `layout_ready`
6. `install_pdf` → `pdf_ready`
7. `install_export` → `export_ready`

**Raster Dependency Chain**:
1. `install_runtime` → `runtime_ready`
2. `install_glyph` → `glyph_ready`
3. `install_font` → `font_ready`
4. `install_text` → `text_ready`
5. `install_layout` → `layout_ready`
6. `install_pdf` → `pdf_ready`
7. `install_raster` → `raster_ready`

## Validation Rules
- Each step consumes 1 work unit
- Submission requires 0 work units but must wait for required_output
- Installing a component with missing prerequisites voids the image
- Use `inspect` to confirm availability before installing next component
- Minimal installation paths: Only install components required for the target output


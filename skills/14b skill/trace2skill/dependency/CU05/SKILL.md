# Complete skill directory

## File SKILL.md

---
name: component-upgrade
description: Complete work orders using dependencies learned from the current instance's recorded experience.
---

# Component upgrade skill

## Learning objective
Infer reusable processing and acceptance rules from the supplied work-order histories. Follow the public task/tool interface for the current work order.


## Prerequisite Verification Workflow
1. Use `inspect` to identify required dependencies for the target output
2. Install only components explicitly required for the target component
3. Verify prerequisites after each installation step
4. Avoid installing components already present in starting_stock
5. Confirm all dependencies are satisfied before final submission


## Installation Sequence Guidelines
Follow this verified dependency chain: Install Runtime → Glyph → Font → Text → Raster → Screen/Print in sequence. Verify prerequisites via `inspect` before installing each component. For Preview, ensure all foundational components are complete before installation.


## Verification Steps
1. Confirm starting_stock matches initial state using `inspect` before installation.
2. Verify no pre-installed outputs exist when starting_stock is explicitly empty.
3. Check `available_outputs` after each installation step using `inspect` to confirm readiness.


## Submission Protocol
Submit only when all required outputs are explicitly present in `available_outputs`. Confirm via `inspect` before executing `submit_installation` to conserve work units. Use `submit_installation` immediately after achieving required output to avoid resource exhaustion.


## Resource Management
- Track work unit consumption: Each installation consumes 1 work unit
- Reserve work units for essential components only
- Avoid installing components not referenced in required_output


## Dependency Mapping Reference
For complex cases, consult [Dependency Verification Checklist](references/dependency-verification.md) which details:
- `preview` requires `layout_ready` and `raster_ready`
- `pdf` requires `layout_ready` and `text_ready`
- `print` requires `layout_ready` and `font_ready`


## File references/dependency-verification.md

---
title: Dependency Verification Checklist
---

# Dependency Verification Checklist

## When to Use This Guide
Use this reference when installing components with potential prerequisites (e.g., `preview`, `pdf`, `print`).

## Key Steps
1. **Inspect first**: Run `inspect` to check `episode_completed_operations` and `available_outputs` before installing any component.
2. **Map dependencies**: 
   - `preview` requires `layout_ready` and `raster_ready`
   - `pdf` requires `layout_ready` and `text_ready`
   - `print` requires `layout_ready` and `font_ready`
3. **Validate before install**: Only proceed if all prerequisites are explicitly listed in `available_outputs`.
4. **Submit immediately**: After achieving the required output (e.g., `layout_ready`), use `submit_installation` without additional installations.


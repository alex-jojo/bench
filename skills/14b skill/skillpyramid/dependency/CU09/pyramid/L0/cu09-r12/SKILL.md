---
name: dependency-cu09-cu09-r12
description: |
  Provisional Skill: Preview Installation Prerequisites
---

### Provisional Skill: Preview Installation Prerequisites

**Supported Rules:**
- **Prerequisite Dependency:** Installing `preview_ready` requires prior installation of `layout_ready`. The failure at step 4 (installing `preview`) occurred because `layout_ready` was not present in `available_outputs` at that stage, triggering a "missing_processing_prerequisite" error.  
- **Resource Conservation:** The trajectory reused `runtime_ready` from `starting_stock` without redundant installation, aligning with the instruction to "install only the missing components needed."

**Applicability:**  
This rule applies when `preview_ready` is a required output. Before installing `preview`, verify that `layout_ready` (or any other inferred prerequisite) is already available or installed first.

**Unresolved Cases:**  
- The exact dependency graph for components is not explicitly documented. While `layout_ready` is a plausible prerequisite for `preview_ready` (based on failure context), this cannot be confirmed as an absolute rule from this single example.  
- Alternative explanations (e.g., missing `raster_ready` or `font_ready`) are not ruled out, though the observed failure directly links to the absence of `layout_ready` in the available outputs at step 4.

**Preserved Inputs/Operations:**  
- Reuse of `runtime_ready` from `starting_stock`.  
- Sequential installation of `glyph`, `font`, and `text` (which did not trigger failures, suggesting they have no direct dependency on `layout`).  

**Goal Scope:**  
Focus on installing `layout_ready` before `preview_ready` to satisfy prerequisites, while avoiding unnecessary installations.

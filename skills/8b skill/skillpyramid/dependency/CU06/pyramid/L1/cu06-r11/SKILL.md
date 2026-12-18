---
name: dependency-cu06-cu06-r11
description: |
  Installs preview component using sequential dependency chain for prerequisite components
---

### Sequential Preview Installation

**Purpose**  
Installs the preview component after completing the full dependency chain of foundational components.

**When to Use**  
When installing `preview` requiring the sequential installation of `runtime`, `glyph`, `font`, `text`, `layout`, `pdf`, `export`, `print`, `raster`, and `screen` as prerequisites.

**Inputs / Expected Context**  
- `starting_stock` contains `runtime_ready`  
- `available_outputs` includes previously installed components  

**Workflow**  
1. [reuse skill: sequential-component-installation | when: sequential_required | provides: full_dependency_chain]  
2. [reuse skill: install_preview | when: preview_required | provides: preview_ready]  

**Verification**  
Confirm `available_outputs` contains all components in the dependency chain and `preview_ready` is added before submission.

**Constraints / Guardrails**  
- Reuse of the full dependency chain ensures prerequisite completeness.  
- Direct installation of `preview` is only valid after all foundational components are installed.  

**Output**  
A fully installed dependency chain (runtime → glyph → font → text → layout → pdf → export → preview → print → raster → screen) with `preview_ready` as the final output.

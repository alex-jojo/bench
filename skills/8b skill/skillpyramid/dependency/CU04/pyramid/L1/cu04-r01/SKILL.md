---
name: dependency-cu04-cu04-r01
description: |
  Provisional Skill: Sequential Component Installation for Export Readiness with Reused Prerequisites
---

### Provisional Skill: Sequential Component Installation for Export Readiness with Reused Prerequisites

**Supported Rules:**  
1. **Prerequisite Chain:** Install components in an order that progressively builds required dependencies (e.g., `runtime`, `glyph`, `font`, `text`, `layout`, `pdf`, then `export`). This sequence ensures all intermediate outputs are available for subsequent installations.  
2. **Independent Reordering:** While the example follows a specific order, the rules allow reordering independent installations. However, the trajectory suggests that installing `export` last is critical to avoid voiding the image.  
3. **Completion Threshold:** Submit only after all required outputs (e.g., `export_ready`) are explicitly produced.  

**Applicability:**  
- Valid for workflows requiring `export_ready` as the final output.  
- Assumes components like `runtime`, `glyph`, and `font` are prerequisites for higher-level components (e.g., `text`, `layout`, `pdf`).  

**Unresolved Cases:**  
- **Dependency Ambiguity:** The trajectory does not explicitly state dependencies between components (e.g., does `layout` require `text`?). Alternative explanations suggest some components may be functionally interdependent, but this is untested.  
- **Redundancy Risk:** Installing non-essential components (e.g., `pdf`) may not be strictly required for `export_ready`, but the example includes them. This could be a valid path or an artifact of the starting state.  

**Evidence Rules Out:**  
- Installing `export` before all prerequisites (e.g., `layout`, `pdf`) would void the image.  
- Submitting prematurely (before `export_ready`) would fail.  

**Alternative Explanations:**  
- The sequence might prioritize resource efficiency (e.g., using `work_units` optimally).  
- Some components (e.g., `raster`, `preview`) could be optional, but the example excludes them.  

**Key Takeaway:**  
The trajectory demonstrates that installing components in a logical sequence (starting with foundational ones like `runtime`) ensures success, but the exact order remains flexible as long as dependencies are met.

### Purpose
Provides a sequential installation workflow for export readiness, leveraging shared atomic operations for prerequisite components.

### When to Use
When installing `export_ready` requires a complete dependency chain including `runtime`, `glyph`, and `font`.

### Inputs / Expected Context
Available outputs must include `runtime_ready`, `glyph_ready`, and `font_ready`, or they must be installable from starting_stock.

### Workflow
1. [reuse skill: install-runtime-glyph | when: font_ready required | provides: runtime and glyph]
2. Install font_ready using install_font tool.
3. Install text_ready using install_text tool.
4. Install layout_ready using install_layout tool.
5. Install pdf_ready using install_pdf tool.
6. Install export_ready using install_export tool.

### Verification
Confirm `export_ready` is present in available_outputs and all intermediate outputs (`runtime_ready`, `glyph_ready`, `font_ready`, `text_ready`, `layout_ready`, `pdf_ready`) are available.

### Constraints / Guardrails
- Must install `runtime_ready` and `glyph_ready` before `font_ready`.
- Installing any component without its prerequisites voids the image.
- Only install `export_ready` after all prerequisites are met.
- Work units must be available for installation steps.

### Output
`export_ready` installed and verified, with all required intermediate components available for subsequent tasks.

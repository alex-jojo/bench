---
name: component-installation-sequence-screen
description: |
  Installs screen-ready components using shared prerequisite validation
---

### Component Installation Sequence for Screen Readiness

**Purpose**  
Installs components in a specific sequence to achieve `screen_ready` output, leveraging shared prerequisite validation.

**When to Use**  
Use this skill when installing components in the order `runtime`, `glyph`, `font`, `raster`, then `screen` to achieve `screen_ready`. It applies to work orders requiring `screen_ready` with empty starting_stock and supplier-locked components.

**Inputs / Expected Context**  
- Empty `starting_stock`  
- Supplier-locked components: `runtime`, `glyph`, `font`, `raster`, `screen`  
- `available_outputs` from prior installations or starting_stock  

**Workflow**  
1. **Install Runtime**:  
   [reuse skill: component-installation-prerequisite-validation | when: install runtime | provides: runtime_ready]  
2. **Install Glyph**:  
   [reuse skill: component-installation-prerequisite-validation | when: install glyph | provides: glyph_ready]  
3. **Install Font**:  
   [reuse skill: component-installation-prerequisite-validation | when: install font | provides: font_ready]  
4. **Install Raster**:  
   [reuse skill: component-installation-prerequisite-validation | when: install raster | provides: raster_ready]  
5. **Install Screen**:  
   [reuse skill: component-installation-prerequisite-validation | when: install screen | provides: screen_ready]  
6. **Submit Installation**:  
   `submit_installation` when `screen_ready` is in `available_outputs`  

**Verification**  
- Confirm `screen_ready` is in `available_outputs` after final installation  
- Ensure all intermediate outputs (`runtime_ready`, `glyph_ready`, etc.) are present  
- Validate no prerequisite violations occurred during sequence  

**Constraints / Guardrails**  
- **Strict Order**: Components must be installed in `runtime` → `glyph` → `font` → `raster` → `screen` sequence  
- **Single-Use Rule**: Any missing prerequisite voids the image  
- **No Redundant Installations**: Only install components explicitly required for `screen_ready`  

**Output**  
- `screen_ready` produced by final `screen` installation  
- Complete `available_outputs` list with no missing_processing_prerequisite errors

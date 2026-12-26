---
name: dependency-cu10-cu10-r17
description: |
  Provisional Skill: Screen Installation Sequence with Prerequisite Verification
---

### Provisional Skill: Screen Installation Sequence with Prerequisite Verification  

**Supported Rules**  
- To achieve `screen_ready`, install components in this order:  
  `install_runtime` → `install_glyph` → `install_font` → `install_layout` → `install_screen`.  
- Each installation step in this sequence was successful in this case, suggesting prerequisites may be met by prior components.  

**Applicability**  
- This sequence worked for the target `screen_ready` when starting from an empty image.  
- Reuse of outputs (e.g., `runtime_ready` from `install_runtime`) is valid if required by later steps.  

**Unresolved Cases**  
- **Untested Possibility**: Some components (e.g., `glyph_ready`, `font_ready`) might not be strictly required for `screen_ready` but were coincidentally installed.  
- **Evidence Rules Out**: Installing `screen_ready` directly without prior steps would void the image (not tested here).  

**Alternative Explanations**  
- Dependencies are not explicitly defined in the toolset; this sequence is inferred from successful execution in this case.  
- Other orders (e.g., `install_layout` before `install_font`) might also work but were not tested.  

**Preserved Inputs**  
- Starting from an empty image (`starting_stock` had no outputs).  
- Submission occurred only after all required outputs were confirmed (`submit_installation` called at step 6).  

## Workflow  
1. [reuse skill: prerequisite-verification-sequence | when: before installing any component | provides: confirmed readiness of prerequisites]  
2. Execute `install_runtime` to produce `runtime_ready`  
3. Execute `install_glyph` to produce `glyph_ready`  
4. Execute `install_font` to produce `font_ready`  
5. Execute `install_layout` to produce `layout_ready`  
6. Execute `install_screen` to produce `screen_ready`  
7. Call `submit_installation` to confirm completion  

## Constraints / Guardrails  
- Never reuse outputs without first inspecting their availability  
- Avoid installing components with unmet prerequisites  
- Do not install components already present in available_outputs  
- Ensure work units are available before attempting installation

---
name: dependency-cu09-cu09-r11
description: |
  Sequential Component Installation for Preview Readiness with Prerequisite Validation
---

### Sequential Component Installation for Preview Readiness  
**Supported Rules**:  
1. **Prerequisite Dependency**: Installing `preview_ready` requires prior installation of `runtime_ready`, `font_ready`, `glyph_ready`, `text_ready`, and `screen_ready`. This sequence aligns with the observed trajectory where these components were installed before `preview_ready`.  
2. **Single-Use Installation**: Installing a component that is already available (e.g., re-installing `runtime_ready`) voids the image, so each component must be installed exactly once.  
3. **Work Unit Management**: Each installation consumes one work unit, reducing the remaining budget (from 11 to 5 in the trajectory).  

**Applicability**:  
- Valid for work orders requiring `preview_ready` as the final output.  
- Assumes dependencies are explicitly listed in the trajectory (e.g., `preview_ready` depends on earlier components).  

**Unresolved Cases**:  
- **Alternative Order**: Could `preview_ready` be installed earlier if dependencies were met? The evidence rules out this possibility because the trajectory shows `preview_ready` is only added after all prior components.  
- **Untested Dependencies**: The trajectory does not confirm whether `preview_ready` depends on all listed components (e.g., `layout_ready` or `pdf_ready` are absent).  

**Caveats**:  
- This sequence is provisional; other valid orders might exist if dependencies are not strictly linear.  
- The success of this trajectory does not guarantee it is the only valid path, but it is a confirmed working example.  

**Observations**:  
- The trajectory demonstrates that installing `runtime`, `glyph`, `font`, `text`, `screen`, and `preview` in sequence, followed by submission, achieves the goal.  
- No irreversible failures occurred, and the submission was accepted.  

**Conclusion**:  
The observed sequence is a valid skill for achieving `preview_ready`, but alternative dependency structures remain possible.

## Workflow
1. [reuse skill: validate-component-prerequisites | when: checking prerequisites | provides: prerequisite validation]  
2. Use `inspect` to confirm `available_outputs` includes all required dependencies.  
3. Install `runtime_ready` via `install_runtime`.  
4. Install `glyph_ready` via `install_glyph`.  
5. Install `font_ready` via `install_font`.  
6. Install `text_ready` via `install_text`.  
7. Install `screen_ready` via `install_screen`.  
8. Install `preview_ready` via `install_preview`.  
9. Submit the installation with `submit_installation`.

## Constraints / Guardrails
- Must include prerequisite validation before any installation.  
- Cannot install components out of dependency order.  
- Work units are consumed per installation action.  
- Reusing `validate-component-prerequisites` ensures consistency across workflows.

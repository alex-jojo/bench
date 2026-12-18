---
name: dependency-cu01-cu01-r12
description: |
  Skill: Preview Installation Prerequisites
---

### Skill: Preview Installation Prerequisites  
**Supported Rules**:  
- **Dependency Chain**: Preview installation requires components not explicitly listed in the trajectory (e.g., `layout_ready`, `export_ready`, or `screen_ready`).  
- **Prerequisite Validation**: Installing `preview_ready` fails if critical dependencies (e.g., layout, export, or screen components) are missing, even if text, font, and glyph are present.  
- **Order Independence**: Independent installations may be reordered, but prerequisites must be fulfilled before attempting `preview_install`.  

**Observations**:  
- The trajectory installs `glyph`, `font`, and `text` successfully, but `preview_install` fails with a `missing_processing_prerequisite` error.  
- The starting stock includes `runtime_ready`, but this alone does not satisfy `preview`'s requirements.  
- The failure rules out the possibility of installing `preview_ready` without additional components (e.g., `layout_ready` or `export_ready`).  

**Unresolved Cases**:  
- **Untested Possibility**: The exact missing prerequisite for `preview_install` could be `layout_ready`, `export_ready`, or another component not installed in the trajectory.  
- **Alternative Explanation**: The failure might stem from an unmet resource constraint (e.g., insufficient work units) rather than a missing component, though the error explicitly cites a prerequisite issue.  

**Applicability**: This skill applies to workflows requiring `preview_ready` where dependencies beyond text, font, and glyph are necessary. Always verify available outputs before attempting `preview_install`.

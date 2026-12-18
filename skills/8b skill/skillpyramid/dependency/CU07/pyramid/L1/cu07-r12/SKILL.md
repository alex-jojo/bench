---
name: dependency-cu07-cu07-r12
description: |
  Skill: Preview Installation Prerequisites
---

### Skill: Preview Installation Prerequisites  
**Supported Rules**:  
1. **Dependency Check**: Installing `preview_ready` requires prerequisite components not explicitly listed in the starting stock or earlier steps.  
2. **Prerequisite Failure**: The attempt to install `preview_ready` failed due to a missing processing prerequisite, indicating a dependency not met (e.g., `layout_ready`, `export_ready`, or another unobserved component).  
3. **Order of Operations**: Independent installations may be reordered, but critical dependencies must be fulfilled before attempting `preview_ready`.  

**Observations**:  
- After installing `glyph_ready`, `font_ready`, and `text_ready`, the system lacked required prerequisites for `preview_ready`.  
- The failure occurred during step 4, with the error `missing_processing_prerequisite`, ruling out the possibility of installing `preview_ready` without additional components.  

**Unresolved Cases**:  
- The specific missing prerequisite(s) for `preview_ready` remain unidentified (e.g., could be `layout_ready`, `export_ready`, or an unlisted component).  
- The starting stock only included `runtime_ready`, but `preview_ready` may depend on other components not inferred from the trajectory.  

**Alternative Explanations**:  
- A missing prerequisite could be a component not installed (e.g., `layout_ready`).  
- The system might require a specific sequence (e.g., `layout` before `preview`).  
- The failure could stem from an unobserved rule (e.g., resource constraints or work unit limits).  

**Applicability**: This skill applies to work orders requiring `preview_ready` where prerequisites are not explicitly listed or verified. Always inspect available outputs before installing `preview_ready`.

### Workflow  
1. [reuse skill: sequential-prerequisite-installation | when: installing preview-ready prerequisites | provides: glyph → font → text → layout → raster → pdf → export sequence]  
2. Install `preview` to produce `preview_ready` after confirming all prerequisites are met.  

**Verification**  
- Confirm that the sequential-prerequisite-installation completes successfully before attempting `preview_ready`.  
- Ensure `preview_ready` is the final output after all dependencies are satisfied.  

**Constraints / Guardrails**  
- The sequential-prerequisite-installation must complete fully before attempting `preview_ready`.  
- Skipping any step or reordering components voids the image and ends the order.  
- Ensure sufficient work units are available for all installation steps.

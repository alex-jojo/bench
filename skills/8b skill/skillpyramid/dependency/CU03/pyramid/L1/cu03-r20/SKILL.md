---
name: dependency-cu03-cu03-r20
description: |
  Skill: Text Installation Dependency with Reused Prerequisites
---

### Skill: Text Installation Dependency with Reused Prerequisites  
**Supported Rules**:  
- **Install Text** requires **Font**, **Glyph**, and **Runtime** components to be installed first.  
- **Runtime** is a prerequisite for the entire installation process (already provided in starting_stock).  
- Installing **Text** produces **text_ready** only if **Font**, **Glyph**, and **Runtime** are present.  
- **Screen** installation (or other components) may fail if prerequisites are unmet, but this does not invalidate prior steps.  

**Applicability**:  
- Valid for work orders requiring **text_ready** as the target output.  
- Assumes **starting_stock** includes **runtime_ready** (as in this case).  

**Unresolved Cases**:  
- The failure during **Screen** installation (step 4) suggests missing prerequisites for that component, but this does not affect the validity of **Text** installation.  
- No evidence confirms whether **Text** requires additional components beyond **Font**, **Glyph**, and **Runtime**.  

**Observations**:  
- **text_ready** was achieved after installing **Font**, **Glyph**, and **Runtime**.  
- **Screen** installation failed due to a voided candidate, indicating a separate dependency issue.  

**Preserved Alternatives**:  
- **Text** might require other components (e.g., **Layout** or **Preview**) in different contexts.  
- The failure during **Screen** installation could stem from resource limits (e.g., work units) rather than missing dependencies.

## Purpose
Installs Text component after reusing foundational runtime and glyph prerequisites.

## When to Use
Use when installing **Text** component with **runtime_ready** and **glyph_ready** already satisfied via a shared foundation.

## Inputs / Expected Context
- Starting stock must include **runtime_ready** (as per observed trajectories)
- No pre-installed **glyph_ready** or **font_ready**
- Available work units for installation

## Workflow
1. [reuse skill: install-runtime-and-glyph | when: runtime_glyph_required | provides: runtime_ready, glyph_ready]
2. [reuse skill: install_font | when: font_required | provides: font_ready]
3. Install Text component using available_outputs: runtime_ready, glyph_ready, font_ready
4. Verify text_ready is produced if all prerequisites are met

## Verification
Confirm **text_ready** is in available_outputs after successful installation of **Font**, **Glyph**, and **Runtime** components.

## Constraints / Guardrails
- Must install runtime_glyph foundation before font installation (observed dependency order)
- Installing any component with missing prerequisites voids the image
- Cannot be used for components that do not require these foundational elements

## Output
Provides **text_ready** as the target output after satisfying all prerequisites through reused foundation and font installation

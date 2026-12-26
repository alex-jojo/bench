---
name: dependency-cu03-cu03-r10
description: |
  Skill: PDF Installation Prerequisite Dependency with Runtime/Glyph Foundation
---

### Skill: PDF Installation Prerequisite Dependency  
**Supported Rules**:  
- **Install PDF requires prior installation of foundational components** (e.g., `runtime_ready`, `glyph_ready`, `layout_ready`, `export_ready`, or others not explicitly listed).  
- **Missing prerequisites void the installation attempt** (as evidenced by the `candidate_void` failure in the trajectory).  
- **Independent installations may be reordered**, but dependencies must be resolved before final steps.  

**Applicability**:  
This rule applies when the target output (`pdf_ready`) fails due to a prerequisite check. The evidence rules out installing `pdf_ready` without verifying required components (e.g., `layout_ready` or `export_ready`), as seen in the trajectory’s failed `install_pdf` step.  

**Unresolved Cases**:  
- The exact prerequisite(s) for `pdf_ready` are unspecified in the tools’ descriptions, leaving alternative explanations (e.g., `layout_ready`, `raster_ready`, or others).  
- The `runtime_ready` component might be a prerequisite, but this is not explicitly stated.  

**Action Guidance**:  
Before installing `pdf_ready`, first establish the foundational runtime and glyph readiness:  
1. [reuse skill: install-runtime-and-glyph | when: runtime_required | provides: runtime_ready, glyph_ready]  
2. Inspect `available_outputs` to confirm all required components (e.g., `layout_ready`, `export_ready`) are present.  
3. If missing, install dependencies first. This avoids voiding the image and ensures successful submission.

## Purpose
Provides PDF installation prerequisites by first establishing foundational runtime and glyph readiness, then verifying higher-level dependencies.

## When to Use
Use when installing `pdf_ready` after ensuring `runtime_ready`, `glyph_ready`, and other required components are available.

## Inputs / Expected Context
- Starting stock must include runtime_ready (as per observed trajectories)  
- No pre-installed glyph_ready (as per dependency rules)  
- Available work units for installation  
- Available_outputs must include `layout_ready` or `export_ready` for final PDF installation  

## Workflow
1. [reuse skill: install-runtime-and-glyph | when: runtime_required | provides: runtime_ready, glyph_ready]  
2. Inspect `available_outputs` to confirm all required components (e.g., `layout_ready`, `export_ready`) are present.  
3. If missing, install dependencies first.  

## Verification
Confirm both `runtime_ready`, `glyph_ready`, and required components (e.g., `layout_ready`, `export_ready`) are in `available_outputs` after installation.

## Constraints / Guardrails
- Must install runtime and glyph foundation before higher-level dependencies  
- Installing any component with missing prerequisites voids the image  
- Cannot be used for components that do not require these foundational elements  

## Output
Provides `pdf_ready` installation readiness after confirming all prerequisite components are available

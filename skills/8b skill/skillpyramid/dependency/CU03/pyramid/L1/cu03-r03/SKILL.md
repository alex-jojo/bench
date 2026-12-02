---
name: dependency-cu03-cu03-r03
description: |
  Font Installation Dependency Chain with Runtime/Glyph Foundation
---

### Provisional Skill: Font Installation Dependency Chain  
**Supported Rule**: To achieve `font_ready`, the installation of `runtime_ready` and `glyph_ready` must precede `font_ready`.  
**Applicability**: This rule applies when the required output is `font_ready` and the starting state has no pre-installed components.  

## Inputs / Expected Context
- No pre-installed `font_ready`  
- Available work units for installation  

## Workflow
1. [reuse skill: install-runtime-and-glyph | when: runtime_and_glyph_required | provides: runtime_ready and glyph_ready]  
2. [reuse skill: install_font | when: font_required | provides: font_ready]  

## Verification
Confirm `font_ready` is in available_outputs after installation.  

## Constraints / Guardrails
- Must install runtime and glyph foundations before font (handled by reused skill)  
- Installing either component with missing prerequisites voids the image  
- Cannot be used for components that do not require these foundational elements  

## Output
Provides `font_ready` as the final output after ensuring runtime and glyph prerequisites are met

---
name: dependency-cu08-cu08-r03
description: |
  Installs font_ready via shared runtime-glyph-font-text sequence
---

### Provisional Skill: Dependency-Driven Component Installation for Font Readiness  

**Purpose**  
Achieves `font_ready` by reusing the validated `runtime_ready → glyph_ready → font_ready → text_ready` sequence from `runtime-glyph-font-text-installation`.  

**When to Use**  
- When `font_ready` is required as a prerequisite for other components.  
- When the full dependency chain (`runtime_ready`, `glyph_ready`, `text_ready`) must be validated before proceeding.  

**Inputs / Expected Context**  
- `runtime_ready` must be present in `available_outputs` to initiate the sequence.  
- No other components in the sequence (`glyph_ready`, `font_ready`, `text_ready`) should already be installed to avoid redundancy.  

**Workflow**  
1. [reuse skill: runtime-glyph-font-text-installation | when: runtime_ready | provides: text_ready]  

**Verification**  
- Confirm `font_ready` is in `available_outputs` as a side effect of the sequence.  
- Ensure no irreversible failures occurred during installation.  

**Constraints / Guardrails**  
- Must use the exact sequence `runtime_ready → glyph_ready → font_ready → text_ready` from the shared skill.  
- Missing any step voids the image and ends the order.  
- Cannot install non-sequential components without voiding the image.  

**Output**  
- `font_ready` as a dependent output of the shared sequence.

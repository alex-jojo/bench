---
name: dependency-cu08-cu08-r08
description: |
  Installs layout-ready components by reusing a shared sequence
---

### Layout-Ready Component Installation  
**Purpose**  
Installs layout-ready components by reusing a shared sequence of core dependencies.  

**When to Use**  
When layout_ready is required as a prerequisite for higher-level outputs like screen_ready or export_ready.  

**Inputs / Expected Context**  
- Starting stock with no pre-installed components  
- Available work units for installation steps  
- No prior installation of shared components  

**Workflow**  
1. [reuse skill: sequential-component-installation | when: layout_ready required | provides: runtime, glyph, font, text, layout]  
2. Confirm `layout_ready` is in `available_outputs`  
3. Submit installation  

**Verification**  
Confirm `layout_ready` appears in `available_outputs` before submission.  

**Constraints / Guardrails**  
- Strict dependency on shared sequence: skipping steps voids the image  
- Only `layout_ready` is required for this skill; other outputs (e.g., screen, export) are optional  
- Submission is only valid when `layout_ready` is installed  

**Output**  
`layout_ready` component ready for use in downstream tasks

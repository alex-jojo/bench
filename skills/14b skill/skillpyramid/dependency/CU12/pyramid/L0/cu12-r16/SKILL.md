---
name: dependency-cu12-cu12-r16
description: |
  Provisional Skill: Raster Installation Prerequisites
---

### Provisional Skill: Raster Installation Prerequisites

**Observed Rules**:  
- Installing `raster_ready` requires prior installation of `glyph_ready`, `font_ready`, `text_ready`, and `layout_ready` (as evidenced by successful sequential installation in steps 1–5).  
- The work order failed when attempting to install `preview_ready` after `raster_ready` was achieved, due to a **missing processing prerequisite** (likely an unmet dependency for `preview`).  

**Applicability**:  
- To deliver `raster_ready`, install components in the order: `glyph → font → text → layout → raster`.  
- Avoid installing components (e.g., `preview`) unless their prerequisites are explicitly confirmed via `inspect` or starting_stock.  

**Unresolved Cases**:  
- The exact prerequisite(s) for `preview` are unknown. The failure could stem from missing dependencies (e.g., `export`, `pdf`, or `runtime` configurations) or an unnecessary installation step.  
- Alternative explanation: Submitting after step 5 (when `raster_ready` was achieved) might have succeeded, but the trajectory proceeded to install `preview` instead.  

**Preserved Alternatives**:  
- `preview` may require additional components not installed here (e.g., `export` or `print`).  
- The failure could also result from exhausting work units or invalid reordering of independent installations.  

**Action Guidance**:  
Reuse confirmed outputs (`runtime_ready`, `raster_ready`) and submit immediately upon meeting `required_output`, avoiding speculative installations.

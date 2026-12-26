---
name: dependency-cu02-cu02-r12
description: |
  Preview Installation Dependency with Runtime Prerequisite
---

### Preview Installation Dependency with Runtime Prerequisite

**Observed Rules:**  
- Installing `preview_ready` requires prior installation of `layout_ready`. The attempt to install `preview` failed with a "missing_processing_prerequisite" error after installing `glyph`, `font`, and `text`, indicating that `layout` was not present.  
- The foundational `runtime_ready` is guaranteed via the shared prerequisite step before any component installation.  

**Applicability:**  
- To install `preview_ready`, `layout_ready` must be installed first. This is inferred from the irreversible failure when attempting `install_preview` without it.  

**Unresolved Cases:**  
- **Untested possibility:** Could `preview` depend on additional components beyond `layout` (e.g., `raster` or `export`)? The evidence does not confirm or rule this out.  
- **Alternative explanation:** The failure might stem from insufficient work units or a different missing prerequisite (e.g., `runtime` version incompatibility), but the error message explicitly cites a "missing_processing_prerequisite," pointing to a dependency gap.  

**Preserved Actions:**  
- [reuse skill: runtime-installation-prerequisite | when: before component installation | provides: foundational runtime environment]  
- Install `layout_ready` before attempting `preview_ready`.  
- Avoid redundant installations (e.g., `glyph`, `font`, `text` were installed but not required for `preview`).  

**Goal Scope:**  
- Focus on installing only `layout_ready` and `preview_ready` to meet the required output, minimizing calls and work units.

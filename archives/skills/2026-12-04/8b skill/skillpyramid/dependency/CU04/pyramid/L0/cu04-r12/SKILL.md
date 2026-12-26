---
name: dependency-cu04-cu04-r12
description: |
  Provisional Skill: Preview Installation Prerequisite
---

### Provisional Skill: Preview Installation Prerequisite  
**Supported Rule:** Installing the `preview_ready` component requires the prior installation of `layout_ready`.  
**Applicability:** This rule applies when `preview_ready` is the target output and `layout_ready` is not already present in `available_outputs`.  
**Observed Evidence:**  
- The `install_preview` step failed with a `missing_processing_prerequisite` error, indicating a dependency on an unmet requirement.  
- Prior steps installed `glyph_ready`, `font_ready`, `text_ready`, and `runtime_ready`, but `layout_ready` was not installed.  
- The `starting_stock` included `runtime_ready`, but no mention of `layout_ready` was made.  

**Untested Possibilities:**  
- The prerequisite might involve additional components (e.g., `raster_ready` or `screen_ready`) not explicitly tested in this case.  
- The dependency could be conditional on other workflows (e.g., `print_ready` or `pdf_ready`).  

**Evidence Rules Out:**  
- `text_ready` or `font_ready` were not the missing prerequisites, as they were already installed.  
- `runtime_ready` was present but insufficient to satisfy the `preview_ready` dependency.  

**Alternative Explanations:**  
- The failure could stem from an unlisted prerequisite or a misconfigured dependency chain.  
- The `layout_ready` requirement might be context-dependent (e.g., specific to the target output `preview_ready` in this instance).  

**Note:** This rule is provisional and cannot establish a universal "always" or "never" condition. Further testing with varied scenarios is required to confirm or refine dependencies.

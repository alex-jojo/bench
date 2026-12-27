---
name: dependency-cu04-cu04-r20
description: |
  **Provisional Skill:**
---

**Provisional Skill:**  
The observations establish that installing a component not required for the target output (`text_ready`) voids the image and ends the work order, even if the required output is already achieved. The evidence rules out the possibility of installing unnecessary components without triggering a failure, as seen in the failed attempt to install `raster` after `text_ready` was successfully installed.  

**Un-tested possibility:**  
Whether installing a component unrelated to the target output (e.g., `layout` or `preview`) might still be permitted under different conditions (e.g., if the target output is not required).  

**Resolved case:**  
The evidence confirms that installing `raster` (unnecessary for `text_ready`) caused a `candidate_void` and task failure, aligning with the rule that single-use installations with missing prerequisites void the image. Alternative explanations (e.g., insufficient work units) are ruled out by the observed `work_units` count (7 remaining after the failure).  

**Supported rules:**  
- Install only components required for the target output.  
- Installing a component already ready or with missing prerequisites voids the image.  
- Submission is required only when all requested outputs are ready.

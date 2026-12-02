---
name: dependency-cu02-cu02-r20
description: |
  Skill: Text Installation Completion
---

### Skill: Text Installation Completion  
**Supported Rules:**  
1. **Required Output Priority:** Install only components necessary to achieve the required output (`text_ready`). Once `text_ready` is produced, further installations (e.g., `screen_ready`) are unnecessary and may violate constraints.  
2. **Dependency Validation:** Installing a component (e.g., `screen`) requires all its prerequisites to be present. If a prerequisite is missing, the installation voids the image, as seen in the failure.  
3. **Resource Efficiency:** Avoid redundant steps (e.g., installing `screen` after `text_ready` is achieved) to prevent irreversible failures and conserve work units.  

**Applicability:**  
- Valid for tasks where the required output is explicitly defined (e.g., `text_ready`).  
- Applicable when starting_stock includes pre-installed components (e.g., `runtime_ready`).  

**Unresolved Cases:**  
- **Untested Possibility:** Could `screen_ready` have a hidden dependency (e.g., `layout_ready` or `preview_ready`) that was unmet?  
- **Evidence Rules Out:** The failure occurred after `text_ready` was achieved, indicating the error stemmed from an unnecessary installation, not a missing prerequisite for `text_ready`.  

**Preserved Alternatives:**  
- The task might have succeeded if `screen` was omitted.  
- The failure could also result from a misconfigured dependency chain for `screen`, but this is not confirmed.  

**Observations:**  
- `text_ready` was successfully produced after `font_ready`, `glyph_ready`, and `runtime_ready`.  
- Installing `screen` triggered a void, confirming that non-essential installations risk task failure.

---
name: dependency-cu01-cu01-r05
description: |
  Provisional Skill: Glyph Installation Dependency
---

### Provisional Skill: Glyph Installation Dependency

**Observed Rule:**  
In this case, installing the `Glyph` component (`install_glyph`) succeeded **after** first installing the `Runtime` component (`install_runtime`). This suggests a potential implicit dependency where `Runtime` may be a prerequisite for `Glyph`, as installing `Glyph` directly without `Runtime` might have failed (though untested here).

**Applicability:**  
- When the required output is `glyph_ready`, ensure `runtime_ready` is present before installing `Glyph`.  
- Use `inspect` to verify available outputs and confirm prerequisites are met.  

**Unresolved Cases:**  
- The tools do not explicitly define dependencies, so this is inferred from this single successful trajectory.  
- Alternative explanations exist: `Runtime` might not be a strict prerequisite, or the success could be coincidental.  

**Evidence:**  
- Installing `Runtime` first allowed `Glyph` installation to proceed without voiding the image.  
- Attempting `install_glyph` directly (without `Runtime`) would be untested in this case and cannot be ruled out as a possibility.  

**Preserved Alternatives:**  
- `Glyph` might not require `Runtime` in other scenarios.  
- Other components (e.g., `Export`, `Layout`) may have different dependency chains.  

This skill should be validated with additional trajectories before generalizing.

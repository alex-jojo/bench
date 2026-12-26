---
name: dependency-cu05-cu05-r05
description: |
  Provisional Skill: Glyph Dependency on Runtime
---

### Provisional Skill: Glyph Dependency on Runtime

**Observed Rule**:  
In this instance, installing the `Glyph` component required prior installation of the `Runtime` component. The trajectory shows that `install_runtime` was executed before `install_glyph`, and `glyph_ready` became available only after `runtime_ready` was established. This suggests a dependency where `Runtime` is a prerequisite for `Glyph` in this context.

**Applicability**:  
- **Supported**: The observed sequence implies that `Runtime` must be installed before `Glyph` in this specific case. This aligns with the system's rule that installations with missing prerequisites void the image. Since installing `Glyph` directly without `Runtime` would have failed (as seen in this trajectory), the dependency is inferred.  
- **Unresolved Cases**:  
  - **Untested Possibility**: Could `Glyph` be installed independently if `Runtime` were already present in `starting_stock`? This case is untested here.  
  - **Evidence-Ruled Out**: Installing `Glyph` without `Runtime` (or without prior installation of `Runtime`) would have voided the image, as seen in this trajectory.  

**Preserved Alternatives**:  
- Other dependencies (e.g., `Layout` or `Font`) might also require `Runtime` in different scenarios, but this instance does not confirm that.  
- The system’s rules allow for reordered installations of "independent legal" components, but `Glyph` and `Runtime` may not be independent here.  

**Goal Scope**:  
This rule applies to this specific work order (`CU05-R05`) where `Glyph` was the required output. It does not generalize to all cases unless further evidence confirms the dependency.

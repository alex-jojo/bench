

### Skill: Component Installation Sequence with Prerequisite Checks

**Supported Rules:**
1. **Dependency Chain Order**: Install components in the sequence: `runtime → glyph → font → text → layout → pdf → export` (and similar chains for other components like `raster`, `screen`, etc.). Each component depends on all preceding components in the chain.
2. **Prerequisite Validation**: Before installing a component, ensure all its prerequisites (as per the dependency chain) are already installed. Missing prerequisites trigger a `missing_processing_prerequisite` failure.
3. **Skip Existing Components**: If the starting stock already contains a component in the chain, skip it and proceed to the next required component.
4. **Single-Use Installation**: Installing a component that is already ready or missing prerequisites voids the image. Avoid redundant installations.
5. **Submission Condition**: Submit only when all required outputs are ready. Independent installations can be reordered, but dependencies must be respected.

**Applicability:**
- Works for all component installations (e.g., `export`, `font`, `layout`, `pdf`, etc.) where dependencies follow a linear chain.
- Respects starting stock (e.g., `runtime_ready` already present in some cases).

**Unresolved Cases:**
- **Non-Linear Dependencies**: If a component depends on non-consecutive prerequisites (e.g., `preview` depends on `raster` but not `text`), the rule may not apply directly. Further evidence is needed to generalize.
- **Optional Prerequisites**: Some failures (e.g., `install_preview` in CU05-R08) suggest dependencies beyond the chain. Additional training data would clarify these edge cases.

**Example Workflow:**
1. Check starting stock (e.g., `runtime_ready` already present).
2. Install `glyph`, `font`, `text`, etc., in order.
3. Verify each step’s success before proceeding.
4. Submit when the target component (e.g., `export_ready`) is ready.

This skill ensures minimal calls by avoiding redundant steps and adhering to dependency constraints, leveraging observed success patterns from the trajectories.
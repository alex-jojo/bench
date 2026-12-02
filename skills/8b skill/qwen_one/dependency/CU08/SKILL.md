

### Reusable Skill: Component Installation Dependency Chain

**Supported Rules:**
1. **Prerequisite Order**: Install components in the sequence: **runtime → glyph → font → text → layout → raster → pdf → [target component]**. This order ensures all foundational components are in place before installing the target.
2. **Check Starting Stock**: Reuse existing components from `starting_stock` to avoid redundant installations. If a prerequisite is already present, skip it.
3. **Validate Dependencies**: Before installing the target component, confirm all required prerequisites are installed. Missing prerequisites (e.g., `font` or `text`) will trigger a failure.
4. **Submission**: Submit only when all required outputs (including the target) are ready.

**Applicability:**
- **Success Cases**: Trajectories like `CU08-R01` (Export) and `CU08-R03` (Font) succeeded by installing prerequisites in order.
- **Failure Cases**: Trajectories like `CU08-R02` (Export) failed due to missing prerequisites (`font`, `text`).

**Unresolved Cases:**
- **Component-Specific Dependencies**: Some components (e.g., `preview`, `print`) may have unique dependencies not fully captured by the general chain. For example, `preview` might require `screen` or `layout` in addition to the base chain.
- **Optional Components**: Trajectories like `CU08-R06` (Glyph) installed extra components (`screen`, `print`) that were not required, suggesting flexibility in independent installations.

**Action Plan:**
- Always inspect `available_outputs` and `episode_completed_operations` to identify missing prerequisites.
- If a failure occurs, trace back to the first missing prerequisite in the dependency chain.
- Submit only after confirming all required outputs (including the target) are present.
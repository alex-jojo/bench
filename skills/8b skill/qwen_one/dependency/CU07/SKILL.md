

### Skill: Component Installation Sequence with Prerequisite Checks

**Supported Rules:**
1. **Runtime Dependency**: All installations require `runtime_ready` as a prerequisite. Install `runtime` first if not already present.
2. **Component Order**: Install components in the sequence: `glyph`, `font`, `text`, `layout`, `raster`, `pdf`, then the target component (e.g., `export`, `print`, etc.).
3. **Prerequisite Validation**: Ensure all dependencies for the target component are installed before attempting to install it. For example, `export` requires `font`, `glyph`, `text`, `layout`, `raster`, and `pdf`.
4. **Reuse Existing Outputs**: Skip components already present in `starting_stock` or previously installed.
5. **Submission**: Submit only when all required outputs (including the target) are ready.

**Applicability:**
- **Success Cases**: Trajectories like `CU07-R01` (export) and `CU07-R03` (font) follow this sequence, ensuring prerequisites are met.
- **Failure Cases**: Trajectories like `CU07-R02` (export) fail due to missing prerequisites (e.g., `pdf` not installed). Similarly, `CU07-R04` (pdf) fails because `raster` is missing.

**Unresolved Cases:**
- **Ambiguity in Dependencies**: Some components (e.g., `preview`, `print`) may have unobserved dependencies. For example, `preview` requires `screen` in `CU07-R11`, but `CU07-R12` fails without `screen`.
- **Optional Components**: Trajectories like `CU07-R06` (layout) install extra components (`preview`) that are not strictly required, suggesting flexibility in independent installations.

**Action Plan:**
- Always check `available_outputs` and `episode_completed_operations` via `inspect` to validate prerequisites.
- Follow the sequence: `runtime → glyph → font → text → layout → raster → pdf → target`.
- Submit only when the target component is present in `available_outputs`.


### Skill: Sequential Component Installation with Prerequisite Checks

**Supported Rules:**
1. **Prerequisite Order**: Components must be installed in the sequence: `runtime`, `glyph`, `font`, `text`, `layout`, `pdf`, `export`. Each subsequent component depends on the prior ones.
2. **Skip Existing Components**: If a component is already present in `starting_stock` or previously installed, skip it to avoid redundancy.
3. **Install Only Missing Components**: Only install components required for the `required_output`, avoiding unnecessary steps.
4. **Submit After Completion**: Once the `required_output` is achieved, submit the installation to finalize the order.

**Applicability:**
- **Successful Cases**: Trajectories like `CU01-R01` (Export) and `CU01-R03` (Font) follow this order, ensuring prerequisites are met.
- **Failed Cases**: Trajectories like `CU01-R02` (Export) fail due to missing prerequisites (e.g., `pdf` not installed before `export`).

**Unresolved Cases:**
- **Variations in Required Output**: For non-`export` targets (e.g., `screen`, `raster`), the sequence may truncate (e.g., `runtime`, `glyph`, `font`, `text`, `screen`). Further training is needed to generalize this.
- **Optional Dependencies**: Some components (e.g., `preview`, `print`) may have alternative prerequisite paths not fully observed.

**Example Workflow:**
1. **Check Starting Stock**: Identify pre-existing components (e.g., `runtime`).
2. **Install in Sequence**: Proceed with `glyph`, `font`, `text`, etc., as needed.
3. **Verify Availability**: Ensure each step’s output is present before advancing.
4. **Submit**: Once the `required_output` is ready, finalize the order.

This skill balances efficiency (minimizing calls) with correctness (avoiding voided states) by enforcing prerequisite order and skipping redundant steps.
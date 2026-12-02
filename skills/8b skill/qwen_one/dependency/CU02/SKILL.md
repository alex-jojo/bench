

### Reusable Skill: Installation Dependency Sequence

**Rules:**
1. **Prerequisite Order:** Install components in the sequence: `runtime → glyph → font → text → layout → pdf → [required_component]`. This sequence ensures all dependencies are met before installing the target component.
2. **Skip Existing Components:** If the starting stock already includes any components in the sequence (e.g., `runtime_ready`), skip them to avoid redundant installation.
3. **Submit After Final Component:** Only submit the work order after the required component is installed and all prerequisites are satisfied.

**Applicability:**
- **Success Cases:** Trajectories like `CU02-R01` (Export) and `CU02-R09` (PDF) followed the sequence successfully.
- **Failure Cases:** Trajectories like `CU02-R02` (Export) failed because missing prerequisites (e.g., `layout`, `pdf`) were skipped.

**Unresolved Alternatives:**
- **Component-Specific Dependencies:** Some components (e.g., `preview`, `screen`) may require additional steps not in the base sequence. For example, `preview` required `screen` in `CU02-R11`, which is not part of the base sequence.
- **Starting Stock Variations:** If starting stock includes non-sequential components (e.g., `runtime` and `layout`), the sequence must be adjusted to ensure all dependencies are met.

**Example Workflow:**
For a task requiring `export_ready`:
1. Install `runtime` (if not present).
2. Install `glyph`.
3. Install `font`.
4. Install `text`.
5. Install `layout`.
6. Install `pdf`.
7. Install `export`.
8. Submit.

This skill ensures minimal calls by reusing existing components and adhering to dependency order, avoiding irreversible failures.
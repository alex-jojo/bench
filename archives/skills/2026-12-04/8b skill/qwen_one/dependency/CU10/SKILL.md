

### Skill: Component Installation Dependency Chain

**Rules:**
1. **Sequential Prerequisites:** Install components in a predefined order: `runtime → glyph → font → text → raster → pdf → export` (for export tasks) or `runtime → glyph → font → text → layout → screen` (for screen tasks). Each step depends on the previous.
2. **Pre-Installation Check:** If starting stock includes some components (e.g., `runtime`), install missing prerequisites in the sequence before attempting the target component.
3. **Independent Reordering:** If no prerequisites are missing, independent components (e.g., `layout` or `preview`) can be installed in any order, but ensure all required dependencies for the final output are met.
4. **Validation:** Use `inspect` to verify available outputs before installing a component. If a prerequisite is missing, the installation fails (e.g., `install_export` fails without `font`).

**Unresolved Cases:**
- **Non-Linear Dependencies:** Some components (e.g., `print`, `preview`) may have alternative prerequisite paths not fully observed in the data.
- **Overlap in Sequences:** Conflicts may arise if multiple components share overlapping dependencies (e.g., `text` and `layout` both requiring `font`).

**Applicability:**  
This skill applies to tasks requiring sequential installation of components with cumulative dependencies. It ensures minimal calls by prioritizing prerequisites and avoiding invalid actions due to missing prerequisites.
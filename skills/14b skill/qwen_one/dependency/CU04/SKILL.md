

### Reusable Skill: Component Installation Dependency Chain

**Supported Rules:**
1. **Runtime is a universal prerequisite** for all components. It must be installed first in any work order.
2. **Glyph** is a prerequisite for **Font**, **Text**, **Screen**, and **Preview**. Install Glyph immediately after Runtime.
3. **Font** is required for **Text**, **Layout**, **PDF**, and **Print**. Install Font after Glyph.
4. **Text** is a prerequisite for **Layout**, **PDF**, **Print**, and **Raster**. Install Text after Font.
5. **Layout** is required for **PDF** and **Print**. Install Layout after Text.
6. **PDF** is a prerequisite for **Export** and **Print**. Install PDF after Layout.
7. **Raster** is required for **Print**. Install Raster after PDF.
8. **Screen** is a prerequisite for **Preview**. Install Screen after Glyph.

**Applicability:**
- Always begin with `install_runtime`, then `install_glyph`.
- For **Font**, **Text**, or **Screen**, install in sequence: `install_font` → `install_text` → `install_screen` (if needed).
- For **Layout**, **PDF**, or **Raster**, follow: `install_layout` → `install_pdf` → `install_raster` (if needed).
- **Print** requires all prior steps up to Raster.
- **Export** requires all prior steps up to PDF.
- **Preview** requires `install_screen` after Glyph.

**Unresolved Cases:**
- No explicit dependencies for **Runtime** itself (assumed foundational).
- No dependency conflicts observed between parallel components (e.g., Screen and Font can be installed independently if prerequisites are met).

**Counterexample Check:**
- In **CU04-R02**, installing `install_export` failed because prerequisites (Font, Text, Layout, PDF) were missing.
- In **CU04-R14**, installing `install_print` failed due to missing Layout, PDF, and Raster.

**Action Plan:**
1. Use `inspect` to verify available outputs and ensure prerequisites are met.
2. Install components in the dependency chain order.
3. Submit only when the required output is confirmed in `available_outputs`.

**Example:**
For `export_ready`:
```
install_runtime → install_glyph → install_font → install_text → install_layout → install_pdf → install_export → submit_installation
```
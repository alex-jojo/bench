

**Skill: Install Components in Sequential Order with Prerequisite Checks**  
**Applicable Rules:**  
1. **Install runtime first** as a foundational component.  
2. **Install glyph, font, text, layout, pdf** in sequence after runtime.  
3. **Install the target component (e.g., export, screen, print)** only after all preceding components are ready.  
4. **Use `inspect` to verify available outputs** before installing new components to avoid voiding the image.  
5. **Submit only when the required output is fully ready** (e.g., `export_ready`, `font_ready`).  

**Unresolved Cases:**  
- **Missing Prerequisites:** If a component fails due to missing prerequisites (e.g., `install_export` in CU04-R02), it may require additional components (e.g., `font_ready`, `text_ready`) to be installed first.  
- **Overlap Dependencies:** Some components (e.g., `install_print`) may depend on multiple non-sequential components, requiring manual verification.  

**Supported by Trajectories:**  
- Successful installations (e.g., CU04-R01, CU04-R03) follow the runtime → glyph → font → text → layout → pdf → target sequence.  
- Failed cases (e.g., CU04-R02, CU04-R04) highlight the need to ensure all prerequisites are met before installing the target.  

**Key Action:** Always install components in the inferred order, validate availability with `inspect`, and submit only when the required output is fully ready.
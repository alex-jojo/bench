

### Reusable Skill: Component Installation Dependencies and Prerequisite Validation

#### **Supported Rules**  
1. **Prerequisite Chain**:  
   - To install a component, **runtime_ready** must be installed first.  
   - **Glyph_ready** is a prerequisite for **font_ready**, **text_ready**, **layout_ready**, **pdf_ready**, **export_ready**, **print_ready**, **raster_ready**, **screen_ready**, and **preview_ready**.  
   - **Font_ready** is a prerequisite for **text_ready**, **layout_ready**, **pdf_ready**, **export_ready**, **print_ready**, **raster_ready**, and **screen_ready**.  
   - **Text_ready** is a prerequisite for **layout_ready**, **pdf_ready**, **export_ready**, and **print_ready**.  
   - **Layout_ready** is a prerequisite for **pdf_ready**, **export_ready**, and **print_ready**.  
   - **Pdf_ready** is a prerequisite for **export_ready**.  
   - **Raster_ready** is a prerequisite for **screen_ready** and **preview_ready**.  
   - **Screen_ready** is a prerequisite for **preview_ready**.  

2. **Installation Order**:  
   - Install components in the order: **runtime → glyph → font → text → layout → pdf → [target component]** (e.g., export, print, etc.).  
   - Skip components already present in **available_outputs**.  

3. **Validation Before Installation**:  
   - Use **inspect** to confirm all prerequisites are available before attempting to install the target component.  
   - Avoid installing a component if its prerequisites are missing, as this voids the image.  

4. **Submission Condition**:  
   - Submit only when the **required_output** (e.g., export_ready) is in **available_outputs** and all prerequisites are met.  

#### **Unresolved Cases**  
- **Ambiguity in Prerequisites**: Some components (e.g., **preview_ready**) depend on **raster_ready** and **screen_ready**, but the exact sequence for these is not explicitly defined in all trajectories.  
- **Alternative Paths**: Cases like **CU03-R04** and **CU03-R08** show that skipping prerequisites (e.g., installing **pdf_ready** without **layout_ready**) leads to failure, but the skill assumes the correct chain is always followed.  
- **Pre-Existing Components**: If a prerequisite is already present (e.g., **runtime_ready** in **CU03-R02**), the skill assumes it is valid but requires other prerequisites to be installed.  

#### **Applicability**  
This skill applies to any task requiring installation of components with dependencies, such as **export_ready**, **font_ready**, or **screen_ready**. It ensures minimal calls by reusing existing outputs and validating prerequisites before installation.  

#### **Example Workflow**  
1. **Install runtime** (always first).  
2. **Install glyph** (prerequisite for most components).  
3. **Install font** (prerequisite for text, layout, etc.).  
4. **Install text** (prerequisite for layout, pdf, etc.).  
5. **Install layout** (prerequisite for pdf, export, etc.).  
6. **Install pdf** (prerequisite for export).  
7. **Install target component** (e.g., export_ready).  
8. **Submit** when all required outputs are ready.  

This skill balances efficiency and correctness by leveraging observed patterns while preserving flexibility for edge cases.
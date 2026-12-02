

# Reusable Skill for Glyph Transition Rules

## Glyph g1 (Buttons A, H, I)
**Rule:**  
- Clicking a g1 cell toggles **itself** if its original value is **1**.  
- If the original value is **0**, it toggles **itself** and the **diagonally opposite cell** (if within bounds).  

**Supporting Evidence:**  
- **H01:** Clicking H (g1, 0) toggles H to 1 (no other changes).  
- **H02:** Clicking A (g1, 0) toggles A to 1 and H (diagonally opposite) to 0.  
- **H09:** Clicking I (g1, 0) toggles I to 1 (no other changes, as no diagonally opposite cell exists).  

**Application:**  
- For a g1 click on a 0, identify the diagonally opposite cell (e.g., A → H, I → G). Toggle both if in bounds.  

---

## Glyph g2 (Buttons E, F, G)
**Rule:**  
- Clicking a g2 cell **always toggles itself** regardless of its original value.  

**Supporting Evidence:**  
- **H07:** Clicking G (g2, 1) toggles G to 0.  
- **H03:** Clicking E (g2, 0) toggles E to 1.  
- **H16:** Clicking E (g2, 0) toggles E to 1.  

**Application:**  
- Toggle only the clicked g2 cell. No other changes.  

---

## Glyph g3 (Buttons B, C, D)
**Rule:**  
- Clicking a g3 cell toggles **itself** if its original value is **1**.  
- If the original value is **0**, it toggles **itself** and its **adjacent cells** (up, down, left, right).  

**Supporting Evidence:**  
- **H03:** Clicking D (g3, 1) toggles D to 0 (no other changes).  
- **H02:** Clicking B (g3, 0) toggles B to 1 and adjacent cells A and H.  
- **H01:** Clicking B (g3, 1) toggles B to 0 and adjacent cell A.  

**Application:**  
- For a g3 click on a 0, toggle the clicked cell and its in-bounds adjacent cells.  

---

## Notes on Uncertainty  
- **g3:** Some cases (e.g., H03) show only the clicked cell toggles when it's 1, but others (e.g., H02) show adjacent toggles when it's 0. This aligns with the rule, but boundary cases (e.g., corner cells) may require further validation.  
- **g1:** The diagonal toggle rule is inferred from H02 and H01, but edge cases (e.g., clicking H) require confirmation.  

Use these rules to predict board changes for new clicks.
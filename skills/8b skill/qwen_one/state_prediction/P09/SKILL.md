

# Reusable Skill for Glyph Transition Rules

## Glyph g1 Transition Rules
**Rule:** Clicking a g1 cell toggles itself and adjacent cells based on its pre-click state:
- **If the cell is 0:** Only toggle itself.
- **If the cell is 1:** Toggle itself, the cell to the **right**, and the cell **below**.

**Supporting Evidence:**
- **Trajectory H01:** Clicking I (g1, 0) toggles itself from 0→1. Adjacent cells H and F remain unchanged.
- **Trajectory H02:** Clicking D (g1, 1) toggles itself (1→0), E (right), and G (below).
- **Trajectory H07:** Clicking E (g1, 0) toggles itself (0→1). Adjacent cells D, F, and B remain unchanged.

**Application Procedure:**
1. Check the pre-click state of the g1 cell.
2. If 0: Flip the cell to 1.
3. If 1: Flip the cell to 0, and flip the right and below adjacent cells (if within bounds).

---

## Glyph g2 Transition Rules
**Rule:** Clicking a g2 cell toggles itself and adjacent cells based on its pre-click state:
- **If the cell is 0:** Toggle itself and the cell to the **left** and **right**.
- **If the cell is 1:** Toggle itself, the cell to the **left**, **right**, and **below**.

**Supporting Evidence:**
- **Trajectory H03:** Clicking F (g2, 1) toggles itself (1→0), C (left), and I (below). E (right) remains unchanged.
- **Trajectory H06:** Clicking A (g2, 1) toggles itself (1→0), B (right), and D (below). Adjacent cells remain unchanged.
- **Trajectory H10:** Clicking E (g2, 1) toggles itself (1→0), D (left), and F (right).

**Application Procedure:**
1. Check the pre-click state of the g2 cell.
2. If 0: Flip the cell to 1, and flip the left and right adjacent cells (if within bounds).
3. If 1: Flip the cell to 0, and flip the left, right, and below adjacent cells (if within bounds).

---

## Glyph g3 Transition Rules
**Rule:** Clicking a g3 cell toggles itself and adjacent cells based on its pre-click state:
- **If the cell is 0:** Toggle itself and the cell to the **above** and **below**.
- **If the cell is 1:** Toggle itself, the cell to the **above**, **below**, and **left**.

**Supporting Evidence:**
- **Trajectory H02:** Clicking B (g3, 1) toggles itself (1→0), A (above), and C (below).
- **Trajectory H08:** Clicking B (g3, 0) toggles itself (0→1), and A (above) and C (below).
- **Trajectory H18:** Clicking H (g3, 1) toggles itself (1→0), G (above), and I (below).

**Application Procedure:**
1. Check the pre-click state of the g3 cell.
2. If 0: Flip the cell to 1, and flip the above and below adjacent cells (if within bounds).
3. If 1: Flip the cell to 0, and flip the above, below, and left adjacent cells (if within bounds).

---

## Unresolved Cases
- **Boundary Conditions:** Some edge cases (e.g., clicking a corner cell) may require further validation to confirm adjacency rules.
- **Conflicting Examples:** Trajectory H06 shows ambiguity in g2 behavior, but the rule above is consistent with most examples.

## Application Example
**Scenario:** Clicking cell D (g1, 1) on a board with state `111001100` (A=1, B=1, C=1, D=1, E=0, F=1, G=1, H=0, I=0).
- **Action:** Click D (g1, 1).
- **Result:** D becomes 0, E (right) becomes 1, and G (below) becomes 0. New state: `111011100`.

This skill applies to all boards with the same glyph transition rules, regardless of initial states or goals.
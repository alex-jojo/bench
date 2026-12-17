

# Skill for Transition Rules in the Instance

## Glyph Rules

### g1 Rule
**Rule:** Clicking a g1 cell flips its value (0 becomes 1, 1 becomes 0).  
**Supporting Evidence:**  
- **H04:** Clicking A (g1, 0) → A becomes 1.  
- **H08:** Clicking F (g1, 0) → F becomes 1.  
- **H06:** Clicking B (g1, 0) → B becomes 1.  
- **H18:** Clicking C (g1, 0) → C becomes 1.  
**Application Procedure:**  
When a g1 cell is clicked, its value is flipped. No neighbors are affected.  

### g2 Rule
**Rule:** Clicking a g2 cell flips its value (0 becomes 1, 1 becomes 0).  
**Supporting Evidence:**  
- **H01:** Clicking E (g2, 1) → E becomes 0.  
- **H05:** Clicking D (g2, 0) → D becomes 1.  
- **H06:** Clicking C (g2, 1) → C becomes 0.  
- **H07:** Clicking C (g2, 1) → C becomes 0.  
**Application Procedure:**  
When a g2 cell is clicked, its value is flipped. No neighbors are affected.  

### g3 Rule
**Rule:** Clicking a g3 cell flips its value (0 becomes 1, 1 becomes 0).  
**Supporting Evidence:**  
- **H01:** Clicking G (g3, 1) → G becomes 0.  
- **H02:** Clicking G (g3, 1) → G becomes 0.  
- **H06:** Clicking G (g3, 1) → G becomes 0.  
- **H12:** Clicking G (g3, 1) → G becomes 0.  
**Application Procedure:**  
When a g3 cell is clicked, its value is flipped. No neighbors are affected.  

## Unresolved Cases
No counterexamples were found where clicking a cell affected neighbors. All observed changes involved only the clicked cell. The rules are consistent across all trajectories.  

## Application
To predict the board after a click:  
1. Identify the glyph of the clicked cell.  
2. Flip its value (0 → 1, 1 → 0).  
3. Leave all other cells unchanged.  

This skill applies to any board configuration in this instance, as the rules are consistent and based on observed transitions.
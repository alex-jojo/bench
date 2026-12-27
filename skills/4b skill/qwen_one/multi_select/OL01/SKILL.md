

**Skill: Onboarding Section Selection Based on Employee Facts**  
**Rules and Applicability:**  
1. **Always add "a" (Appointment)**: Required in all successful cases, regardless of other facts.  
2. **Add "c" (Training schedule)** when `normally_remote` is **true** and `company_equipment` is **true**.  
3. **Add "f" (Remote access)** when `normally_remote` is **true**.  
4. **Add "x" (Referral award)** when `cross_city_move` is **true** or `support_requested` is **true**.  
5. **Add "y" (Anniversary benefit)** when `support_requested` is **true**.  
6. **Add "b" (Onboarding contact)** when `normally_remote` is **false**.  
7. **Add "d" (Equipment handover)** when `company_equipment` is **true** and `normally_remote` is **false**.  
8. **Add "e" (Relocation support)** when `cross_city_move` is **true** and `support_requested` is **true**.  

**Unresolved Cases:**  
- **"e" (Relocation support)** is inconsistently added (e.g., R01: `cross_city_move` false, `support_requested` false, but "e" is added).  
- **"c" (Training schedule)** is added in some cases where `normally_remote` is false (e.g., R03).  

**Examples from Trajectories:**  
- **R01**: `normally_remote` true, `company_equipment` true → "a", "c", "f", "e" added.  
- **R02**: `cross_city_move` true → "a", "c", "x" added.  
- **R03**: `support_requested` true → "a", "b", "f", "x", "y" added.  
- **R04**: `support_requested` true, `normally_remote` true → "a", "b", "c", "d", "x", "y" added.  

**Key Insight:**  
The policy prioritizes "a" as a mandatory section. Other sections are conditionally added based on combinations of facts, but some rules (e.g., "e") require further clarification due to exceptions. Always validate against the trajectory-specific facts and resolve conflicts by checking for counterexamples.
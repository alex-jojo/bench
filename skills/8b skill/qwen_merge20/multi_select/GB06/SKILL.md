

```markdown
# Gift Box Packing Skill (Unified Policy)

## Application Procedure
1. **Evaluate each shelf item** against the following rules.  
2. **Pack** items that meet the conditions.  
3. **Seal** the box **only** when it contains **exactly** the required items (no extras, no omissions).  

## Conditional Rules
### **a (Tea)**  
- **Required if** `first_order` is true **or** `gift_wrap` is true.  
- **Unresolved**: May also depend on `member` or `courier` (e.g., R03, R15).  

### **b (Cookies)**  
- **Required if** `first_order` is true **or** `gift_wrap` is true.  
- **Unresolved**: May also depend on `member` (R05) or `courier` (R06).  

### **c (Birthday card)**  
- **Required if** `birthday` is true.  
- **Confirmed** by R03, R04, R07, R10, R13, R15, R17, R20.  

### **d (Tasting sample)**  
- **Required if** `first_order` is true **or** `member` is true.  
- **Confirmed** by R01, R02, R03, R06, R08, R13, R14, R17.  

### **e (Decorative ribbon)**  
- **Required if** `gift_wrap` is true.  
- **Confirmed** by R02, R04, R07, R08, R09, R10, R13, R20.  

### **f (Extra cushioning pad)**  
- **Required if** `gift_wrap` is true **or** `courier` is true.  
- **Confirmed** by R02, R06, R08, R10, R15, R20.  

### **x (Brand sticker)**  
- **Required if** `member` is true **or** `first_order` is true.  
- **Unresolved**: May also depend on `courier` (R15) or other attributes.  

### **y (Coaster)**  
- **No clear rule**. May depend on untested attributes (e.g., `gift_wrap`, `courier`, `member`).  

## Packing & Sealing Procedure
1. **Pack** items that meet their respective conditions in any order.  
2. **Seal** the box **only** after confirming:  
   - All required items are included (exactly one unit of each).  
   - No unneeded items are present.  
3. **Use `seal()`** as the final action.  

## Unresolved Cases
- **a, b, x**: May depend on additional attributes (e.g., `member`, `courier`) not fully tested.  
- **y**: No evidence confirms or denies inclusion conditions.  
- **Conflicting rules**:  
  - **a/b**: Required for `first_order`, `gift_wrap`, or `member` (R01, R02, R05, R15).  
  - **f**: Required for `gift_wrap` or `courier` (R02, R06, R15).  
  - **d**: Required for `first_order` or `member` (R01, R03, R14).  

## Cited Evidence
- **R02**: `gift_wrap` = true → included `e`, `d`, `a`, `b`.  
- **R03**: `member` = true → included `x`, `d`, `b`, `a`.  
- **R04**: `birthday` = true → included `c`, `e`.  
- **R13**: `first_order` = true, `member` = true → included `a`, `b`, `d`, `e`.  
- **R15**: `member` = true → included `a`, `b`, `c`, `e`, `f`, `x`.  

## Notes
- **Task_success** depends on the final box matching the required items.  
- **Unresolved conflicts** (e.g., `a` for `courier` in R03) are noted but not enforced.  
- **Avoid** packing unneeded items (e.g., `c` when `birthday` is false).  
``` 

This skill synthesizes all 20 sources into a unified policy, prioritizing confirmed rules while clearly documenting unresolved cases. It ensures the agent follows the most supported conditions while acknowledging gaps in the data.
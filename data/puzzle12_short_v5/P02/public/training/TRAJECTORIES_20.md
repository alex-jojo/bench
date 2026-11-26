# P02 training histories

Check whether the clicked cell is 0 or 1 before the click. Even for the same glyph, clicking a 0 can affect neighboring cells differently from clicking a 1. Observe the full board after each click. Submit at the goal or exhaust the recorded budget for an automatic goal check.

Layout in row order: A[g1] B[g3] C[g2] D[g2] E[g2] F[g1] G[g3] H[g1] I[g3]

## H01

Start 010001101. Goal 000101100. Budget 8.

- 010001101 click I gives 010001100.
- 010001100 click B gives 001001100.
- 001001100 click C gives 000001100.
- 000001100 click D gives 000101100.

Terminal reward 1.

## H02

Start 010001101. Goal 000101100. Budget 8.

- 010001101 click I gives 010001100.
- 010001100 click A gives 110001100.
- 110001100 click B gives 101001100.
- 101001100 click A gives 001101100.
- 001101100 click C gives 000101100.

Terminal reward 1.

## H03

Start 010001101. Goal 000101100. Budget 8.

- 010001101 click D gives 010101101.
- 010101101 click E gives 010111101.
- 010111101 click C gives 011111101.
- 011111101 click B gives 000111101.
- 000111101 click E gives 000101101.
- 000101101 click I gives 000101100.

Terminal reward 1.

## H04

Start 010001101. Goal 000101100. Budget 8.

- 010001101 click B gives 001001101.
- 001001101 click D gives 001101101.
- 001101101 click H gives 001101111.
- 001101111 click G gives 001101001.
- 001101001 click I gives 001101000.
- 001101000 click G gives 001101100.
- 001101100 click C gives 000101100.

Terminal reward 1.

## H05

Start 010001101. Goal 000101100. Budget 8.

- 010001101 click D gives 010101101.
- 010101101 click E gives 010111101.
- 010111101 click C gives 011111101.
- 011111101 click H gives 011111111.
- 011111111 click I gives 011111110.
- 011111110 click E gives 011101110.
- 011101110 click H gives 011101100.
- 011101100 click B gives 000101100.

Terminal reward 1.

## H06

Start 010001101. Goal 000101100. Budget 8.

- 010001101 click B gives 001001101.
- 001001101 click D gives 001101101.
- 001101101 click C gives 000101101.
- 000101101 click I gives 000101100.

Terminal reward 1.

## H07

Start 010001101. Goal 000101100. Budget 8.

- 010001101 click D gives 010101101.
- 010101101 click B gives 001101101.
- 001101101 click I gives 001101100.
- 001101100 click C gives 000101100.

Terminal reward 1.

## H08

Start 010001101. Goal 000101100. Budget 8.

- 010001101 click D gives 010101101.
- 010101101 click C gives 011101101.
- 011101101 click I gives 011101100.
- 011101100 click B gives 000101100.

Terminal reward 1.

## H09

Start 010001101. Goal 000101100. Budget 8.

- 010001101 click I gives 010001100.
- 010001100 click B gives 001001100.
- 001001100 click A gives 101001100.
- 101001100 click A gives 001101100.
- 001101100 click B gives 011101100.
- 011101100 click B gives 000101100.

Terminal reward 1.

## H10

Start 010001101. Goal 000101100. Budget 8.

- 010001101 click I gives 010001100.
- 010001100 click B gives 001001100.
- 001001100 click F gives 001000101.
- 001000101 click F gives 001001101.
- 001001101 click C gives 000001101.
- 000001101 click I gives 000001100.
- 000001100 click D gives 000101100.

Terminal reward 1.

## H11

Start 010001101. Goal 000101100. Budget 4.

- 010001101 click D gives 010101101.
- 010101101 click E gives 010111101.
- 010111101 click B gives 001111101.
- 001111101 click A gives 101111101.

Terminal reward 0.

## H12

Start 010001101. Goal 000101100. Budget 5.

- 010001101 click D gives 010101101.
- 010101101 click C gives 011101101.
- 011101101 click B gives 000101101.
- 000101101 click C gives 001101101.
- 001101101 click G gives 001101011.

Terminal reward 0.

## H13

Start 010001101. Goal 000101100. Budget 6.

- 010001101 click F gives 010000100.
- 010000100 click G gives 010000010.
- 010000010 click H gives 010000000.
- 010000000 click D gives 010100000.
- 010100000 click C gives 011100000.
- 011100000 click D gives 011000000.

Terminal reward 0.

## H14

Start 010001101. Goal 000101100. Budget 7.

- 010001101 click I gives 010001100.
- 010001100 click F gives 010000101.
- 010000101 click I gives 010000100.
- 010000100 click C gives 011000100.
- 011000100 click H gives 011000110.
- 011000110 click A gives 111000110.
- 111000110 click D gives 111100110.

Terminal reward 0.

## H15

Start 010001101. Goal 000101100. Budget 8.

- 010001101 click F gives 010000100.
- 010000100 click C gives 011000100.
- 011000100 click G gives 011000010.
- 011000010 click C gives 010000010.
- 010000010 click G gives 010000110.
- 010000110 click C gives 011000110.
- 011000110 click F gives 011001110.
- 011001110 click D gives 011101110.

Terminal reward 0.

## H16

Start 010001101. Goal 000101100. Budget 4.

- 010001101 click F gives 010000100.
- 010000100 click G gives 010000010.
- 010000010 click C gives 011000010.
- 011000010 click E gives 011010010.

Terminal reward 0.

## H17

Start 010001101. Goal 000101100. Budget 5.

- 010001101 click B gives 001001101.
- 001001101 click E gives 001011101.
- 001011101 click D gives 001111101.
- 001111101 click I gives 001111100.
- 001111100 click A gives 101111100.

Terminal reward 0.

## H18

Start 010001101. Goal 000101100. Budget 6.

- 010001101 click D gives 010101101.
- 010101101 click H gives 010101111.
- 010101111 click A gives 110101111.
- 110101111 click H gives 110101101.
- 110101101 click E gives 110111101.
- 110111101 click F gives 110110100.

Terminal reward 0.

## H19

Start 010001101. Goal 000101100. Budget 7.

- 010001101 click I gives 010001100.
- 010001100 click B gives 001001100.
- 001001100 click E gives 001011100.
- 001011100 click B gives 011011100.
- 011011100 click I gives 011011101.
- 011011101 click D gives 011111101.
- 011111101 click H gives 011111111.

Terminal reward 0.

## H20

Start 010001101. Goal 000101100. Budget 8.

- 010001101 click I gives 010001100.
- 010001100 click F gives 010000101.
- 010000101 click B gives 001000101.
- 001000101 click D gives 001100101.
- 001100101 click A gives 101100101.
- 101100101 click C gives 100100101.
- 100100101 click A gives 000000101.
- 000000101 click A gives 100000101.

Terminal reward 0.

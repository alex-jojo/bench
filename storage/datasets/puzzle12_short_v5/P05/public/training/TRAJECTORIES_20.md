# P05 training histories

Check whether the clicked cell is 0 or 1 before the click. Even for the same glyph, clicking a 0 can affect neighboring cells differently from clicking a 1. Observe the full board after each click. Submit at the goal or exhaust the recorded budget for an automatic goal check.

Layout in row order: A[g2] B[g1] C[g2] D[g3] E[g3] F[g1] G[g2] H[g1] I[g3]

## H01

Start 011000100. Goal 010101101. Budget 8.

- 011000100 click C gives 010000100.
- 010000100 click I gives 010000101.
- 010000101 click D gives 010110101.
- 010110101 click E gives 010101101.

Terminal reward 1.

## H02

Start 011000100. Goal 010101101. Budget 8.

- 011000100 click E gives 011011100.
- 011011100 click I gives 011011101.
- 011011101 click D gives 011101101.
- 011101101 click C gives 010101101.

Terminal reward 1.

## H03

Start 011000100. Goal 010101101. Budget 8.

- 011000100 click G gives 011000000.
- 011000000 click I gives 011000001.
- 011000001 click D gives 011110001.
- 011110001 click E gives 011101001.
- 011101001 click G gives 011101101.
- 011101101 click C gives 010101101.

Terminal reward 1.

## H04

Start 011000100. Goal 010101101. Budget 8.

- 011000100 click C gives 010000100.
- 010000100 click D gives 010110100.
- 010110100 click A gives 110110100.
- 110110100 click I gives 110110101.
- 110110101 click E gives 110101101.
- 110101101 click A gives 010101101.

Terminal reward 1.

## H05

Start 011000100. Goal 010101101. Budget 8.

- 011000100 click E gives 011011100.
- 011011100 click A gives 111011100.
- 111011100 click B gives 101001100.
- 101001100 click A gives 001001100.
- 001001100 click C gives 000001100.
- 000001100 click I gives 000001101.
- 000001101 click D gives 000111101.
- 000111101 click B gives 010101101.

Terminal reward 1.

## H06

Start 011000100. Goal 010101101. Budget 8.

- 011000100 click E gives 011011100.
- 011011100 click D gives 011101100.
- 011101100 click I gives 011101101.
- 011101101 click C gives 010101101.

Terminal reward 1.

## H07

Start 011000100. Goal 010101101. Budget 8.

- 011000100 click C gives 010000100.
- 010000100 click D gives 010110100.
- 010110100 click I gives 010110101.
- 010110101 click E gives 010101101.

Terminal reward 1.

## H08

Start 011000100. Goal 010101101. Budget 8.

- 011000100 click H gives 011000110.
- 011000110 click C gives 010000110.
- 010000110 click H gives 010000100.
- 010000100 click D gives 010110100.
- 010110100 click I gives 010110101.
- 010110101 click E gives 010101101.

Terminal reward 1.

## H09

Start 011000100. Goal 010101101. Budget 8.

- 011000100 click G gives 011000000.
- 011000000 click I gives 011000001.
- 011000001 click E gives 011011001.
- 011011001 click D gives 011101001.
- 011101001 click G gives 011101101.
- 011101101 click C gives 010101101.

Terminal reward 1.

## H10

Start 011000100. Goal 010101101. Budget 8.

- 011000100 click C gives 010000100.
- 010000100 click H gives 010000110.
- 010000110 click G gives 010000010.
- 010000010 click E gives 010011010.
- 010011010 click G gives 010011110.
- 010011110 click I gives 010011111.
- 010011111 click D gives 010101111.
- 010101111 click H gives 010101101.

Terminal reward 1.

## H11

Start 011000100. Goal 010101101. Budget 4.

- 011000100 click C gives 010000100.
- 010000100 click G gives 010000000.
- 010000000 click I gives 010000001.
- 010000001 click B gives 000010001.

Terminal reward 0.

## H12

Start 011000100. Goal 010101101. Budget 5.

- 011000100 click E gives 011011100.
- 011011100 click I gives 011011101.
- 011011101 click D gives 011101101.
- 011101101 click I gives 011101100.
- 011101100 click G gives 011101000.

Terminal reward 0.

## H13

Start 011000100. Goal 010101101. Budget 6.

- 011000100 click H gives 011000110.
- 011000110 click D gives 011110110.
- 011110110 click E gives 011101110.
- 011101110 click B gives 001111110.
- 001111110 click C gives 000111110.
- 000111110 click D gives 000001110.

Terminal reward 0.

## H14

Start 011000100. Goal 010101101. Budget 7.

- 011000100 click G gives 011000000.
- 011000000 click C gives 010000000.
- 010000000 click H gives 010000010.
- 010000010 click C gives 011000010.
- 011000010 click G gives 011000110.
- 011000110 click D gives 011110110.
- 011110110 click F gives 011111111.

Terminal reward 0.

## H15

Start 011000100. Goal 010101101. Budget 8.

- 011000100 click G gives 011000000.
- 011000000 click B gives 001010000.
- 001010000 click C gives 000010000.
- 000010000 click E gives 000001000.
- 000001000 click C gives 001001000.
- 001001000 click G gives 001001100.
- 001001100 click A gives 101001100.
- 101001100 click B gives 111011100.

Terminal reward 0.

## H16

Start 011000100. Goal 010101101. Budget 4.

- 011000100 click C gives 010000100.
- 010000100 click I gives 010000101.
- 010000101 click F gives 010001100.
- 010001100 click D gives 010111100.

Terminal reward 0.

## H17

Start 011000100. Goal 010101101. Budget 5.

- 011000100 click C gives 010000100.
- 010000100 click H gives 010000110.
- 010000110 click E gives 010011110.
- 010011110 click D gives 010101110.
- 010101110 click I gives 010101111.

Terminal reward 0.

## H18

Start 011000100. Goal 010101101. Budget 6.

- 011000100 click C gives 010000100.
- 010000100 click G gives 010000000.
- 010000000 click I gives 010000001.
- 010000001 click G gives 010000101.
- 010000101 click A gives 110000101.
- 110000101 click F gives 110001100.

Terminal reward 0.

## H19

Start 011000100. Goal 010101101. Budget 7.

- 011000100 click C gives 010000100.
- 010000100 click G gives 010000000.
- 010000000 click D gives 010110000.
- 010110000 click I gives 010110001.
- 010110001 click A gives 110110001.
- 110110001 click H gives 110110011.
- 110110011 click D gives 110000011.

Terminal reward 0.

## H20

Start 011000100. Goal 010101101. Budget 8.

- 011000100 click E gives 011011100.
- 011011100 click D gives 011101100.
- 011101100 click I gives 011101101.
- 011101101 click B gives 001111101.
- 001111101 click G gives 001111001.
- 001111001 click E gives 001100001.
- 001100001 click B gives 011110001.
- 011110001 click C gives 010110001.

Terminal reward 0.

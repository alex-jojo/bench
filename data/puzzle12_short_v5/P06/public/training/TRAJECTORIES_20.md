# P06 training histories

Check whether the clicked cell is 0 or 1 before the click. Even for the same glyph, clicking a 0 can affect neighboring cells differently from clicking a 1. Observe the full board after each click. Submit at the goal or exhaust the recorded budget for an automatic goal check.

Layout in row order: A[g2] B[g3] C[g2] D[g3] E[g1] F[g3] G[g1] H[g2] I[g1]

## H01

Start 101001100. Goal 000001010. Budget 8.

- 101001100 click B gives 111001100.
- 111001100 click G gives 111001010.
- 111001010 click A gives 011001010.
- 011001010 click C gives 000001010.

Terminal reward 1.

## H02

Start 101001100. Goal 000001010. Budget 8.

- 101001100 click G gives 101001010.
- 101001010 click B gives 111001010.
- 111001010 click C gives 100001010.
- 100001010 click A gives 000001010.

Terminal reward 1.

## H03

Start 101001100. Goal 000001010. Budget 8.

- 101001100 click E gives 101010110.
- 101010110 click G gives 101010000.
- 101010000 click E gives 101001010.
- 101001010 click C gives 110001010.
- 110001010 click B gives 100001010.
- 100001010 click A gives 000001010.

Terminal reward 1.

## H04

Start 101001100. Goal 000001010. Budget 8.

- 101001100 click C gives 110001100.
- 110001100 click G gives 110001010.
- 110001010 click C gives 101001010.
- 101001010 click B gives 111001010.
- 111001010 click C gives 100001010.
- 100001010 click A gives 000001010.

Terminal reward 1.

## H05

Start 101001100. Goal 000001010. Budget 8.

- 101001100 click D gives 101101100.
- 101101100 click A gives 001101100.
- 001101100 click D gives 001001100.
- 001001100 click I gives 001001101.
- 001001101 click C gives 010001101.
- 010001101 click B gives 000001101.
- 000001101 click G gives 000001011.
- 000001011 click I gives 000001010.

Terminal reward 1.

## H06

Start 101001100. Goal 000001010. Budget 8.

- 101001100 click A gives 001001100.
- 001001100 click C gives 010001100.
- 010001100 click B gives 000001100.
- 000001100 click G gives 000001010.

Terminal reward 1.

## H07

Start 101001100. Goal 000001010. Budget 8.

- 101001100 click G gives 101001010.
- 101001010 click C gives 110001010.
- 110001010 click B gives 100001010.
- 100001010 click A gives 000001010.

Terminal reward 1.

## H08

Start 101001100. Goal 000001010. Budget 8.

- 101001100 click A gives 001001100.
- 001001100 click C gives 010001100.
- 010001100 click F gives 010000100.
- 010000100 click G gives 010000010.
- 010000010 click B gives 000000010.
- 000000010 click F gives 000001010.

Terminal reward 1.

## H09

Start 101001100. Goal 000001010. Budget 8.

- 101001100 click D gives 101101100.
- 101101100 click A gives 001101100.
- 001101100 click D gives 001001100.
- 001001100 click C gives 010001100.
- 010001100 click B gives 000001100.
- 000001100 click G gives 000001010.

Terminal reward 1.

## H10

Start 101001100. Goal 000001010. Budget 8.

- 101001100 click G gives 101001010.
- 101001010 click C gives 110001010.
- 110001010 click G gives 110001100.
- 110001100 click H gives 110011010.
- 110011010 click B gives 100011010.
- 100011010 click G gives 100011100.
- 100011100 click H gives 100001010.
- 100001010 click A gives 000001010.

Terminal reward 1.

## H11

Start 101001100. Goal 000001010. Budget 4.

- 101001100 click H gives 101011010.
- 101011010 click C gives 110011010.
- 110011010 click H gives 110001100.
- 110001100 click G gives 110001010.

Terminal reward 0.

## H12

Start 101001100. Goal 000001010. Budget 5.

- 101001100 click B gives 111001100.
- 111001100 click G gives 111001010.
- 111001010 click D gives 111101010.
- 111101010 click I gives 111101011.
- 111101011 click E gives 111110001.

Terminal reward 0.

## H13

Start 101001100. Goal 000001010. Budget 6.

- 101001100 click E gives 101010110.
- 101010110 click I gives 101010111.
- 101010111 click C gives 110010111.
- 110010111 click F gives 110011111.
- 110011111 click G gives 110011001.
- 110011001 click B gives 100011001.

Terminal reward 0.

## H14

Start 101001100. Goal 000001010. Budget 7.

- 101001100 click B gives 111001100.
- 111001100 click G gives 111001010.
- 111001010 click C gives 100001010.
- 100001010 click B gives 110001010.
- 110001010 click G gives 110001100.
- 110001100 click A gives 010001100.
- 010001100 click H gives 010011010.

Terminal reward 0.

## H15

Start 101001100. Goal 000001010. Budget 8.

- 101001100 click D gives 101101100.
- 101101100 click A gives 001101100.
- 001101100 click G gives 001101010.
- 001101010 click F gives 001100010.
- 001100010 click A gives 101100010.
- 101100010 click D gives 101000010.
- 101000010 click B gives 111000010.
- 111000010 click E gives 111011000.

Terminal reward 0.

## H16

Start 101001100. Goal 000001010. Budget 4.

- 101001100 click D gives 101101100.
- 101101100 click A gives 001101100.
- 001101100 click G gives 001101010.
- 001101010 click H gives 001111100.

Terminal reward 0.

## H17

Start 101001100. Goal 000001010. Budget 5.

- 101001100 click C gives 110001100.
- 110001100 click A gives 010001100.
- 010001100 click E gives 010010110.
- 010010110 click F gives 010011110.
- 010011110 click E gives 010000100.

Terminal reward 0.

## H18

Start 101001100. Goal 000001010. Budget 6.

- 101001100 click A gives 001001100.
- 001001100 click I gives 001001101.
- 001001101 click C gives 010001101.
- 010001101 click B gives 000001101.
- 000001101 click G gives 000001011.
- 000001011 click F gives 000000011.

Terminal reward 0.

## H19

Start 101001100. Goal 000001010. Budget 7.

- 101001100 click G gives 101001010.
- 101001010 click B gives 111001010.
- 111001010 click C gives 100001010.
- 100001010 click F gives 100000010.
- 100000010 click A gives 000000010.
- 000000010 click I gives 000000011.
- 000000011 click D gives 000100011.

Terminal reward 0.

## H20

Start 101001100. Goal 000001010. Budget 8.

- 101001100 click B gives 111001100.
- 111001100 click G gives 111001010.
- 111001010 click D gives 111101010.
- 111101010 click I gives 111101011.
- 111101011 click E gives 111110001.
- 111110001 click F gives 111111001.
- 111111001 click G gives 111111111.
- 111111111 click B gives 101111111.

Terminal reward 0.

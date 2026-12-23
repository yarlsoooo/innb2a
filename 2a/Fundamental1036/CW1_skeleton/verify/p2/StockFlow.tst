load StockFlow.hdl,
output-file StockFlow.out,
compare-to StockFlow.cmp,
output-list itemID%D1.12.1 unitCost%D1.12.1 quantity%D1.12.1 address%D1.12.1 load%D1.12.1 probe%D1.12.1 sequential%D1.12.1 reset%D1.12.1 op%D1.12.1 packSize%D1.12.1 outID%D1.12.1 outCost%D1.12.1 outQuantity%D1.12.1 outAddress%D1.12.1 result%D1.12.1 quotient%D1.12.1 remainder%D1.12.1 found%D1.12.1 overflow%D1.12.1 divZero%D1.12.1;

 
set itemID 0, set unitCost 0, set quantity 0, set address 0, set load 0, set probe 0, set sequential 0, set reset 1, set op 0, set packSize 0, tick, tock;
set itemID 0, set unitCost 0, set quantity 0, set address 0, set load 0, set probe 0, set sequential 0, set reset 0, set op 0, set packSize 0, eval, output;
 
set itemID 0, set unitCost 0, set quantity 0, set address 0, set load 0, set probe 0, set sequential 0, set reset 1, set op 0, set packSize 0, tick, tock;
set itemID 1, set unitCost 2, set quantity 3, set address 3, set load 1, set probe 0, set sequential 0, set reset 0, set op 0, set packSize 0, tick, tock, output;
 
set itemID 0, set unitCost 0, set quantity 0, set address 3, set load 0, set probe 1, set sequential 0, set reset 0, set op 0, set packSize 0, eval, output;
 
set itemID 0, set unitCost 0, set quantity 0, set address 0, set load 0, set probe 0, set sequential 0, set reset 1, set op 0, set packSize 0, tick, tock;
set itemID 1, set unitCost 3, set quantity 2, set address 0, set load 1, set probe 0, set sequential 1, set reset 0, set op 0, set packSize 0, tick, tock, output;

 
set itemID 2, set unitCost 4, set quantity 1, set address 0, set load 1, set probe 0, set sequential 1, set reset 0, set op 0, set packSize 0, tick, tock, output;
 
set itemID 1, set unitCost 0, set quantity 0, set address 0, set load 0, set probe 1, set sequential 1, set reset 0, set op 0, set packSize 0, eval, output;

 
set itemID 0, set unitCost 0, set quantity 0, set address 0, set load 0, set probe 0, set sequential 0, set reset 1, set op 0, set packSize 0, tick, tock;
set itemID 1, set unitCost 3, set quantity 4, set address 0, set load 1, set probe 0, set sequential 0, set reset 0, set op 0, set packSize 0, tick, tock, output;
 
set itemID 1, set unitCost 0, set quantity 0, set address 0, set load 0, set probe 1, set sequential 0, set reset 0, set op 1, set packSize 0, eval, output;

 
set itemID 0, set unitCost 0, set quantity 0, set address 0, set load 0, set probe 0, set sequential 0, set reset 1, set op 0, set packSize 0, tick, tock;
set itemID 1, set unitCost 2, set quantity 7, set address 0, set load 1, set probe 0, set sequential 0, set reset 0, set op 0, set packSize 0, tick, tock, output;

 
set itemID 1, set unitCost 0, set quantity 0, set address 0, set load 0, set probe 1, set sequential 0, set reset 0, set op 2, set packSize 3, eval, output;

 
set itemID 0, set unitCost 0, set quantity 0, set address 0, set load 0, set probe 0, set sequential 0, set reset 1, set op 0, set packSize 0, tick, tock;
set itemID 1, set unitCost 2, set quantity 2, set address 0, set load 1, set probe 0, set sequential 0, set reset 0, set op 0, set packSize 0, tick, tock, output;

 
set itemID 2, set unitCost 3, set quantity 1, set address 1, set load 1, set probe 0, set sequential 0, set reset 0, set op 0, set packSize 0, tick, tock, output;

 
set itemID 3, set unitCost 4, set quantity 3, set address 2, set load 1, set probe 0, set sequential 0, set reset 0, set op 0, set packSize 0, tick, tock, output;

 
set itemID 0, set unitCost 0, set quantity 0, set address 0, set load 0, set probe 1, set sequential 0, set reset 0, set op 3, set packSize 0, eval, output;
 
set itemID 0, set unitCost 0, set quantity 0, set address 0, set load 0, set probe 1, set sequential 0, set reset 0, set op 4, set packSize 0, eval, output;
 
set itemID 0, set unitCost 0, set quantity 0, set address 0, set load 0, set probe 1, set sequential 0, set reset 0, set op 5, set packSize 0, eval, output;
 
set itemID 0, set unitCost 0, set quantity 0, set address 0, set load 0, set probe 0, set sequential 0, set reset 1, set op 0, set packSize 0, tick, tock;
set itemID 1, set unitCost 3, set quantity 2, set address 0, set load 1, set probe 0, set sequential 0, set reset 0, set op 0, set packSize 0, tick, tock, output;

 
set itemID 2, set unitCost 4, set quantity 1, set address 1, set load 1, set probe 0, set sequential 0, set reset 0, set op 0, set packSize 0, tick, tock, output;

 
set itemID 0, set unitCost 0, set quantity 0, set address 0, set load 0, set probe 1, set sequential 0, set reset 0, set op 6, set packSize 0, eval, output;

load StockFlow.hdl,
output-file ResetDemo.out,
output-list reset%D1.2.1 load%D1.2.1 sequential%D1.2.1 probe%D1.2.1 op%D1.2.1 address%D1.4.1 itemID%D1.6.1 outID%D1.6.1 outCost%D1.6.1 outQuantity%D1.4.1 outAddress%D1.4.1 result%D1.6.1 found%D1.2.1;

set reset 1, set load 0, set sequential 0, set probe 0, set op 0, set address 0, set itemID 0, set unitCost 0, set quantity 0, set packSize 0, tick, tock, eval, output;
set reset 0, set load 0, set sequential 0, set probe 1, set op 3, set address 0, set itemID 0, set unitCost 0, set quantity 0, set packSize 0, eval, output;

set reset 0, set load 1, set sequential 1, set probe 0, set op 0, set address 0, set itemID 11, set unitCost 5, set quantity 1, set packSize 0, tick, tock, eval, output;
set reset 0, set load 1, set sequential 1, set probe 0, set op 0, set address 0, set itemID 22, set unitCost 6, set quantity 2, set packSize 0, tick, tock, eval, output;
set reset 0, set load 1, set sequential 1, set probe 0, set op 0, set address 0, set itemID 33, set unitCost 7, set quantity 3, set packSize 0, tick, tock, eval, output;

set reset 0, set load 0, set sequential 1, set probe 1, set op 0, set address 0, set itemID 33, set unitCost 0, set quantity 0, set packSize 0, eval, output;
set reset 0, set load 0, set sequential 0, set probe 1, set op 3, set address 0, set itemID 0, set unitCost 0, set quantity 0, set packSize 0, eval, output;

set reset 1, set load 0, set sequential 0, set probe 0, set op 0, set address 0, set itemID 0, set unitCost 0, set quantity 0, set packSize 0, tick, tock, eval, output;
set reset 0, set load 0, set sequential 0, set probe 1, set op 0, set address 3, set itemID 0, set unitCost 0, set quantity 0, set packSize 0, eval, output;
set reset 0, set load 0, set sequential 0, set probe 1, set op 3, set address 0, set itemID 0, set unitCost 0, set quantity 0, set packSize 0, eval, output;

set reset 0, set load 1, set sequential 1, set probe 0, set op 0, set address 7, set itemID 99, set unitCost 7, set quantity 4, set packSize 0, tick, tock, eval, output;
set reset 0, set load 0, set sequential 0, set probe 1, set op 0, set address 0, set itemID 0, set unitCost 0, set quantity 0, set packSize 0, eval, output;
set reset 0, set load 0, set sequential 0, set probe 1, set op 0, set address 1, set itemID 0, set unitCost 0, set quantity 0, set packSize 0, eval, output;
set reset 0, set load 0, set sequential 0, set probe 1, set op 3, set address 0, set itemID 0, set unitCost 0, set quantity 0, set packSize 0, eval, output;

set reset 1, set load 1, set sequential 0, set probe 0, set op 0, set address 5, set itemID 55, set unitCost 8, set quantity 5, set packSize 0, tick, tock, eval, output;
set reset 0, set load 0, set sequential 0, set probe 1, set op 0, set address 5, set itemID 0, set unitCost 0, set quantity 0, set packSize 0, eval, output;
set reset 0, set load 0, set sequential 0, set probe 1, set op 3, set address 0, set itemID 0, set unitCost 0, set quantity 0, set packSize 0, eval, output;

set reset 0, set load 1, set sequential 0, set probe 0, set op 0, set address 2, set itemID 0, set unitCost 0, set quantity 0, set packSize 0, tick, tock, eval, output;
set reset 0, set load 0, set sequential 0, set probe 1, set op 0, set address 2, set itemID 0, set unitCost 0, set quantity 0, set packSize 0, eval, output;
set reset 0, set load 0, set sequential 0, set probe 1, set op 3, set address 0, set itemID 0, set unitCost 0, set quantity 0, set packSize 0, eval, output;

set reset 1, set load 0, set sequential 0, set probe 0, set op 0, set address 0, set itemID 0, set unitCost 0, set quantity 0, set packSize 0, tick, tock, eval, output;
set reset 0, set load 0, set sequential 0, set probe 1, set op 0, set address 2, set itemID 0, set unitCost 0, set quantity 0, set packSize 0, eval, output;

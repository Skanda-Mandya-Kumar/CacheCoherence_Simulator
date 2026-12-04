from model import MESI
m=MESI(4)
for core,write in [(0,False),(1,False),(1,True),(2,False)]: print(m.access(core,write))

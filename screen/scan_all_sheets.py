import openpyxl, numpy as np
from numpy.lib.stride_tricks import sliding_window_view as sw
import sys
wb=openpyxl.load_workbook(sys.argv[1] if len(sys.argv)>1 else '../sources/41467_2025_56404_MOESM11_ESM.xlsx',data_only=True)
st=np.random.RandomState(5489).random_sample(30000)
n=12
W=sw(st,n); Wc=W-W.mean(1,keepdims=True); Wn=np.sqrt((Wc**2).sum(1))
for ws in wb:
    for col in range(1,ws.max_column+1):
        v=[ws.cell(r,col).value for r in range(1,ws.max_row+1)]
        v=[x for x in v if isinstance(x,(int,float)) and not isinstance(x,bool)]
        if len(v)<n: continue
        # try each start block of n within column
        best=(0,)
        for s in range(0,len(v)-n+1,n):
            a=np.array(v[s:s+n],float); ac=a-a.mean()
            if (ac**2).sum()==0: continue
            r=(Wc@ac)/(Wn*np.sqrt((ac**2).sum()))
            i=int(np.argmax(r))
            if r[i]>best[0]: best=(r[i],s,i)
        if best[0]>0.97: print(ws.title,openpyxl.utils.get_column_letter(col),len(v),best)

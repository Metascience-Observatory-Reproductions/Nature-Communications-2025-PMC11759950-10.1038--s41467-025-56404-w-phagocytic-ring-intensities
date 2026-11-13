import openpyxl, numpy as np, sys
wb=openpyxl.load_workbook(sys.argv[1] if len(sys.argv)>1 else '../sources/41467_2025_56404_MOESM11_ESM.xlsx',data_only=True)
st=np.random.RandomState(5489).random_sample(20000)
def scan(vals,n=15):
    vals=np.array(vals[:n],float)
    res=[]
    from numpy.lib.stride_tricks import sliding_window_view as sw
    W=sw(st,n)
    vc=vals-vals.mean()
    Wc=W-W.mean(1,keepdims=True)
    r=(Wc@vc)/np.sqrt((Wc**2).sum(1)*(vc**2).sum())
    i=np.argmax(r); return i,r[i]
ws=wb['Fig 4d']
for col in range(3,21):
    v=[ws.cell(r,col).value for r in range(19,119)]
    v=[x for x in v if isinstance(x,(int,float))]
    if len(v)<15: continue
    i,r=scan(v)
    print(openpyxl.utils.get_column_letter(col),len(v),i,round(r,5))

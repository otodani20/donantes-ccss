import sys, warnings; warnings.filterwarnings("ignore"); import fitz as pymupdf
d=pymupdf.open(sys.argv[1])
with open(sys.argv[2],'w',encoding='utf-8') as f:
    for i,p in enumerate(d):
        f.write(f"\n=====PAG {i+1}=====\n"+p.get_text())

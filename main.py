import os,re
i=(g:=os.getenv)('MAKEFUN_INPUT_DIR');f,=os.listdir(i)
open(g('MAKEFUN_OUTPUT_DIR')+'/'+f[:-2]+'out','w').write(f"{sum(map(int,re.findall(r'took=(\d+)ms',open(i+'/'+f).read())))}")

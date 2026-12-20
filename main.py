import os,re
g=os.getenv;i=g('MAKEFUN_INPUT_DIR');f,=os.listdir(i)
print(sum(map(int,re.findall(r'took=(\d+)ms',open(i+'/'+f).read()))),file=open(g('MAKEFUN_OUTPUT_DIR')+'/'+f[:-2]+'out','w'))
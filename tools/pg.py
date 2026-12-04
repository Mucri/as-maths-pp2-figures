import re,json,sys,bisect
L=open('/home/claude/work/book.txt').read().replace('\f','\n').splitlines()
M=json.load(open('/home/claude/work/markers.json'))
idx=[m[0] for m in M]
def page(i):
    k=bisect.bisect_right(idx,i)-1
    # heading just before a marker belongs to next page
    if k+1<len(M) and 0< M[k+1][0]-i<=1: return M[k+1][1]
    return M[k][1] if k>=0 else None
def find(pat,lo=0,hi=None,flags=re.I):
    out=[]
    for i,l in enumerate(L[lo:hi],lo):
        if re.search(pat,l,flags): out.append((page(i),i,l.strip()[:90]))
    return out
if __name__=='__main__':
    lo=int(sys.argv[2]) if len(sys.argv)>2 else 0
    hi=int(sys.argv[3]) if len(sys.argv)>3 else None
    for r in find(sys.argv[1],lo,hi): print(r)

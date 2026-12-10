"""0/1 Knapsack Blitz solver.

Revision: document the strategy selection up front. Each case picks
the cheapest exact method for its shape: take-everything when all
items fit, meet-in-the-middle for n<=30, otherwise capacity DP or
value DP, whichever dimension is smaller. Exactness is never traded
for speed; the choice only changes which table is built.
"""
import os,sys
from bisect import bisect_right

def solve_case(items,W):
    # items: list of (w,v) usable, v>0
    if not items or W<=0:return 0
    tw=0;tv=0
    for w,v in items:tw+=w;tv+=v
    if tw<=W:return tv
    n=len(items)
    if n<=30:
        # meet in the middle
        h=n//2
        def subsets(part):
            out=[(0,0)]
            for w,v in part:
                out+=[(a+w,b+v) for a,b in out if a+w<=W]
            return out
        A=subsets(items[:h]);B=subsets(items[h:])
        B.sort()
        bw=[];bv=[];best=-1
        for w,v in B:
            if v>best:
                best=v;bw.append(w);bv.append(v)
        ans=0
        for w,v in A:
            j=bisect_right(bw,W-w)-1
            if j>=0:
                t=v+bv[j]
                if t>ans:ans=t
        return ans
    # compress: per weight keep only top floor(W/w) values (more can never all be taken)
    by={}
    for w,v in items:
        by.setdefault(w,[]).append(v)
    comp=[]
    for w,vs in by.items():
        k=W//w
        if len(vs)>k:
            vs.sort(reverse=True);vs=vs[:k]
        for v in vs:comp.append((w,v))
    items=comp;n=len(items)
    tv=sum(v for _,v in items)
    # choose cheaper DP dimension
    if W<=tv:
        dp=[0]*(W+1)
        for w,v in items:
            # dp[w:] = max(dp[w:], dp[:-w]+v)
            dp[w:]=[a if a>=b+v else b+v for a,b in zip(dp[w:],dp)]
        return dp[W]
    else:
        INF=10**30
        dp=[INF]*(tv+1);dp[0]=0
        cur=0
        for w,v in items:
            cur+=v
            # dp[v:cur+1] = min(dp[v:], dp[:cur+1-v]+w)
            dp[v:cur+1]=[a if a<=b+w else b+w for a,b in zip(dp[v:cur+1],dp)]
        ans=tv
        while dp[ans]>W:ans-=1
        return ans

def main():
    try:
        name=os.listdir('/input')[0]
        data=open('/input/'+name,'rb').read()
    except Exception:
        name=None;data=sys.stdin.buffer.read()
    a=list(map(int,data.split()))
    if not a:
        out=''
    else:
        t=a[0];i=1;res=[]
        for _ in range(t):
            if i>=len(a):break
            n=a[i];W=a[i+1];i+=2
            items=[]
            for _ in range(n):
                w=a[i];v=a[i+1];i+=2
                if w<=W and v>0:items.append((w,v))
            res.append(str(solve_case(items,W)))
        out='\n'.join(res)+'\n'
    if name:
        os.makedirs('/output',exist_ok=True)
        open('/output/'+name[:-3]+'.out','w').write(out)
    else:
        sys.stdout.write(out)
main()

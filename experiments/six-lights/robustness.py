from reference import *
B=128
with open(OUT/'robustness.csv','w',newline='') as f:
    w=csv.writer(f);w.writerow('seed network step replicate matched cross_agent'.split())
    for seed in [35027,50741]:
        U=tape(B,7206,seed)
        G=rule(U[:6,:,1:8].transpose(1,0,2),2)
        for net in (0,1):
            D=tasks(net)
            if seed==50741:
                D=np.array([4,1,5,2,6,3])[D[[4,2,0,3,1,5]]-1]
                D=np.stack([np.roll(row,i%3) for i,row in enumerate(D)])
            _,Q=train(G,D,2,U[6:])
            for k,rows in enumerate(Q):
                w.writerows([seed,net,k*120,b+1,row[0],row[3]] for b,row in enumerate(rows))
            print(seed,net,(Q[-1,:,0]==18).sum(),Q[-1,:,0].mean(),flush=True)

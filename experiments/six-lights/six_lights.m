function out = six_lights(mode)
% SIX_LIGHTS  Evolution of shared records in a six-person recall task.
% six_lights('demo') runs 16 groups. six_lights('full') checks the main
% experiment against checkpoints.csv. six_lights('long') checks long.csv.
% Keep the CSV files with this function. Requires modern base MATLAB.
if nargin==0, mode='demo'; end
assert(any(strcmp(mode,{'demo','full','long'})));
B=128; T=720; budgets=0:3;
if strcmp(mode,'demo'), B=16; end
if strcmp(mode,'long'), T=7200; budgets=2; end
if T==720, L=2*T; else, L=T; end
U=tape(B,L+6); blocks={};
for m=budgets
    init=zeros(B,6,7);
    for i=1:6
        init(:,i,:)=reshape(plan(U(:,2:8,i),m),B,1,7);
    end
    for net=0:1
        starts=[0 0 0 3 3 3]';
        if net==1, starts=(0:5)'; end
        D=mod(starts+(0:2),6)+1;
        if T==720
            [founders,Q]=learn(init,D,m,U(:,:,7:T+6),false,false);
            blocks{end+1}=records(net,m,'formation',Q); %#ok<AGROW>
            for name={'inherited','restart','turnover'}
                G=founders;
                if strcmp(name{1},'restart'), G=init; end
                [~,Q]=learn(G,D,m,U(:,:,T+7:end),strcmp(name{1},'turnover'),false);
                blocks{end+1}=records(net,m,name{1},Q); %#ok<AGROW>
            end
        else
            for name={'cold','seeded','seeded_turnover','private'}
                G=init;
                if startsWith(name{1},'seeded'), G=perfect(D,B); end
                [~,Q]=learn(G,D,m,U(:,:,7:end),strcmp(name{1},'seeded_turnover'),strcmp(name{1},'private'));
                blocks{end+1}=records(net,m,name{1},Q); %#ok<AGROW>
            end
        end
    end
end
out=vertcat(blocks{:});
root=fileparts(mfilename('fullpath'));
if ~strcmp(mode,'demo')
    ref='checkpoints.csv';
    if T==7200, ref='long.csv'; end
    R=readtable(fullfile(root,ref));
    for k=1:width(R)
        key=R.Properties.VariableNames{k};
        assert(isequal(string(R.(key)),string(out.(key))),['Mismatch in ' key]);
    end
    disp('Every checkpoint matches the reference.');
end
writetable(out,fullfile(root,['matlab_' mode '.csv']));
end

function U=tape(B,T)
% Exact in double precision. Same sequence and storage order as reference.py.
z=12091; v=zeros(11,B,T);
for k=1:numel(v)
    z=mod(16807*z,2147483647); v(k)=z/2147483647;
end
U=permute(v,[2 1 3]);
end

function x=plan(u,m)
% Columns 1:3 private lamp selections (only first m used), 4 writing action,
% 5:7 lookup addresses for the three questions. No answer values persist.
x=1+floor(u.*[6 6 6 13 m+2 m+2 m+2]);
end

function b=board(G)
w=G(:,:,4)-1; b=zeros(size(G,1),2);
for s=0:1
    chosen=w>6*s & w<=6*(s+1);
    b(:,s+1)=sum(chosen.*(w-6*s),2).*(sum(chosen,2)==1);
end
end

function [value,ok]=score(x,b,d,m)
B=size(x,1); sources=[x(:,1:m) b];
answer=sources((1:B)'+B*(x(:,5:7)-1));
ok=answer==d;
% Ignore the constant and multiply expected correct minus cost by 50.
value=25*sum(ok,2)-(x(:,4)~=1);
end

function q=observe(G,D,m)
B=size(G,1); b=board(G); q=zeros(B,6);
for i=1:6
    x=reshape(G(:,i,:),B,7);
    [~,ok]=score(x,b,D(i,:),m);
    [~,scrambled]=score(x,b(:,[2 1]),D(i,:),m);
    own=floor((x(:,4)-2)/6)+1;
    addr=x(:,5:7);
    cross=ok & addr>m & (addr-m~=own);
    q(:,1:4)=q(:,1:4)+[sum(ok,2) sum(ok & addr<=m,2) sum(scrambled,2) sum(cross,2)];
end
q(:,5)=sum(G(:,:,4)~=1,2); q(:,6)=sum(b>0,2);
assert(all(q(:,1)<=min(18,6*m+6)));
end

function [G,Q]=learn(G,D,m,U,renew,mute)
B=size(G,1); T=size(U,3); r=(1:B)';
if mute, G(:,:,4)=1; end
Q=zeros(B,6,T/120+1);
for t=1:T
    u=U(:,:,t);
    if mod(t-1,120)==0
        Q(:,:,(t-1)/120+1)=observe(G,D,m);
        if renew
            i=mod((t-1)/120,6)+1;
            G(:,i,:)=reshape(plan(u(:,2:8),m),B,1,7);
            continue
        end
    end
    i=1+floor(6*u(:,1));
    ix=r+B*(i-1)+6*B*(0:6);
    x=G(ix); y=x;
    proposal=plan(u(:,2:8),m);
    cols=1+floor(u(:,9:10)*(m+4));
    cols=cols+(3-m)*(cols>m);
    ix2=r+B*(cols-1);
    y(ix2)=proposal(ix2);
    if mute, y(:,4)=1; end
    old=score(x,board(G),D(i,:),m);
    G(ix)=y;
    new=score(y,board(G),D(i,:),m);
    reject=new<old | (new==old & u(:,11)>=0.5);
    if any(reject), G(ix(reject,:))=x(reject,:); end
end
Q(:,:,end)=observe(G,D,m);
end

function G=perfect(D,B)
% Positive control only. Identical rule format to unseeded agents.
G=ones(B,6,7);
for i=1:6
    priv=D(i,~ismember(D(i,:),[1 4]));
    G(:,i,1:2)=repmat(reshape(priv,1,1,2),B,1,1);
    [~,addr]=ismember(D(i,:),[priv 1 4]);
    G(:,i,5:7)=repmat(reshape(addr,1,1,3),B,1,1);
end
G(:,1,4)=2; G(:,4,4)=11;
end

function R=records(net,m,name,Q)
B=size(Q,1); K=size(Q,3); v=ones(B*K,1);
A=reshape(permute(Q,[1 3 2]),B*K,6);
R=table(net*v,m*v,repmat(string(name),B*K,1),repelem((0:K-1)'*120,B),repmat((1:B)',K,1),...
'VariableNames',{'network','memory','branch','step','replicate'});
R=[R array2table(A,'VariableNames',{'matched','private_only','swapped','cross_agent','writers','usable'})];
fprintf('layout %d  memory %d  %-16s  %.2f of 18 expected correct\n',net,m,name,9+mean(Q(:,1,end))/2);
end

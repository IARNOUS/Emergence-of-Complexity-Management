// Paired simulations. Build with g++ -std=c++17 -O3 reference.cpp -o reference
#include <algorithm>
#include <cassert>
#include <cstdint>
#include <iostream>
#include <random>
#include <vector>
#include <numeric>
#include <iomanip>
#include <limits>
using namespace std;
constexpr int P=12, T=2400, R=512;
struct Trial {
    vector<double> u,flip;
    int initial[6], shock, orientation;
    Trial(int r):u(T),flip(T) {
        mt19937 gen(528600+r);
        auto unit=[&](){return (gen()+.5)/4294967296.;};
        for(int &x:initial) x=int(P*unit());
        shock=int(6*unit()); orientation=int(2*unit());
        for(double &x:u) x=unit();
        for(double &x:flip) x=unit();
    }
};
void run(const Trial& z,int trial,int n,int d,bool joined,bool fifo,int start,int outage,int exception=0){
    // This token must be distinct from a real due time after the last tick.
    constexpr int served = numeric_limits<int>::max();
    int next[12], launches[6];
    int service[12]={};
    for(int i=0;i<n;++i){
        int s=z.initial[i];
        if(start==1 || start==2) s=2*i+z.orientation+(start==2 && z.shock==i);
        if(start==3) s=(s+5)%P;
        launches[i]=s;
        next[2*i]=s; next[2*i+1]=s+d;
    }
    int streak=0, first=-1, waiting=0, lateWait=0, lateOutput=0;
    for(int t=0;t<T;++t){
        bool strict=fifo && z.flip[t]>=exception/100.;
        int ids[12], k=0, pending=0, oldest=T+1;
        for(int w=0;w<2*n;++w) if(next[w]<=t){
            ++pending;
            if(strict && next[w]<oldest) {oldest=next[w];k=0;}
            if(!strict || next[w]==oldest) ids[k++]=w;
        }
        bool open=(!outage || (t+1)%outage);
        int delay=pending-(k>0 && open);
        waiting+=delay;
        if(t>=T/2) lateWait+=delay;
        if(k && open){
            int w=ids[int(k*z.u[t])], other=w^1, i=w/2;
            service[w]=t;
            if(!joined) next[w]=t+P;
            else{
                next[w]=served;
                // Release together once the slower of the two parts is finished.
                if(next[other]==served){
                    int release=max(service[2*i],service[2*i+1]-d)+P;
                    assert(release>t);
                    next[2*i]=release;
                    next[2*i+1]=release+d;
                    if(release>T/2 && release<=T) ++lateOutput;
                }
            }
        }
        streak=(delay==0)?streak+1:0;
        if(streak==2*P && first<0) first=t+1;
        if(!outage && first>=0) assert(delay==0);
    }
    cout<<trial<<','<<exception<<','<<n<<','<<d<<','<<joined<<','<<fifo<<','<<start<<','<<outage<<','<<first<<','<<waiting<<','<<lateWait<<','<<(joined?lateOutput:-1);
    for(int i=0;i<6;++i)cout<<','<<(i<n?launches[i]:-1);
    cout<<'\n';
}
int main(){
    cout<<"trial,exception,teams,gap,joined,fifo,start,outage,first,wait,late_wait,late_products,s1,s2,s3,s4,s5,s6\n";
    for(int r=0;r<R;r++){
        Trial z(r);
        for(int n:{4,5,6})for(int d=1;d<P;d++)run(z,r,n,d,true,false,0,0);
        for(int d:{4,5,7})run(z,r,6,d,false,false,0,0);
        for(int d:{5,7}){
            run(z,r,6,d,true,true,0,0);
            for(int e:{1,10,50})run(z,r,6,d,true,true,0,0,e);
            run(z,r,6,d,true,true,2,0);
            run(z,r,6,d,true,false,1,0);
            run(z,r,6,d,true,false,2,0);
            run(z,r,6,d,true,false,0,101);
        }
        run(z,r,6,7,true,false,3,0);
    }
}

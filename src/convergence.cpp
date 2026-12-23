// Exact reachability, C++17. Team labels are interchangeable.
// A positive remaining delay h on a pending B means its A waited h
// ticks more than B would if served now (or when due, if later).
#include <algorithm>
#include <array>
#include <cassert>
#include <cstdint>
#include <iostream>
#include <stdexcept>
#include <cstdlib>
#include <string>
#ifdef NDEBUG
#error This verifier requires assertions.
#endif
#include <unordered_map>
#include <vector>
using namespace std;

struct Closed {};

template<int N, int D=N+1> struct Check {
    static constexpr int P=2*N;
    static_assert(N>=2 && N<=10 && (D==N+1 || D==N-1));
    struct Team {
        int due; // next request time relative to the current tick
        int h;   // -1 for A, otherwise remaining delay on B
        bool operator<(Team b)const{return due!=b.due?due<b.due:h<b.h;}
    };
    using State=array<Team,N>;
    // Exact byte codes assigned on first use. Zero is reserved.
    int codes[4*N+2][2*N+2]={}, count=0;
    using Key=array<unsigned char,N>;
    struct Hash {
        size_t operator()(const Key& k)const{
            size_t x=0;
            for(auto c:k)x=x*257+c;
            return x^(x>>23);
        }
    };
    unordered_map<Key,int,Hash> index;
    vector<int*> stack;
    int serial=0,components=0,max_scc=0;
    long long starts=0;
    // Tarjan search on the graph contracted between oldest-request ties.
    // An active rank stores a discovery index. Its sign is negative if
    // this vertex has an edge into a previously certified component.
    // Pointers to map entries stay valid on rehash. No entry is erased.
    // A nonzero rank marks an active vertex. Zero means certified.
    // A return value of 0 indicates an edge to a certified component.
    int visit(State s){
        int calm=0;
        for(int t=0;;++t){
            sort(s.begin(),s.end());
            if(s[0].due<=0 && s[1].due==s[0].due)break;
            if(s[0].due==0)++calm;else calm=0;
            if(calm==2*P)return 0; // full period of repeated on-time launches
            if(t>100*P)throw runtime_error("unresolved deterministic trajectory");
            s=advance(s,0);
        }
        Key k;
        for(int i=0;i<N;i++){
            auto [d,h]=s[i];
            assert(-2*N<=d && d<=2*N && -1<=h && h<2*N);
            int& c=codes[d+2*N][h+1];
            if(!c)c=++count;
            assert(c<256);
            k[i]=c;
        }
        auto [it,fresh]=index.emplace(k,serial+1);
        int* rank=&it->second;
        if(!fresh)return abs(*rank);
        int id=++serial,low=id;
        stack.push_back(rank);
        bool exit=false;
        for(int j=0;j<N && s[j].due==s[0].due;j++){
            if(j && s[j].h==s[j-1].h)continue;
            int a=visit(advance(s,j));
            if(!a)exit=true;
            else low=min(low,a);
        }
        if(low<id){
            if(exit)*rank=-id;
            return low;
        }
        // At an SCC root one certified exit suffices for every member.
        int size=0;
        while(true){
            int* v=stack.back();stack.pop_back();
            exit|=(*v<0);
            *v=0;
            ++size;
            if(v==rank)break;
        }
        if(!exit)throw Closed{};
        ++components;max_scc=max(max_scc,size);
        return 0;
    }
    State advance(State s,int j){
        for(int i=0;i<N;i++){
            auto& a=s[i];
            if(i==j && a.due<=0){
                if(a.h<0){
                    // By the next tick B may already have waited.
                    int u=-a.due;
                    a={D-u-1,min(u,D-1)};
                }
                else a={P-D+a.h-1,-1};
            }else{
                if(a.h>0 && a.due<=0)--a.h;
                --a.due;
            }
        }
        return s;
    }
    void generate(State& s,int pos=0,int lo=0){
        if(pos==N){++starts;visit(s);return;}
        for(int j=lo;j<P;j++){s[pos]={j,-1};generate(s,pos+1,j);}
    }
    void run(){
        State s;generate(s);
        assert(stack.empty());
        cout<<N<<" teams, "<<starts<<" starts, "<<serial<<" tie states, "
            <<components<<" components, largest "<<max_scc<<", codes "<<count<<endl;
    }
};
int main(int argc,char** argv){
    int limit=argc==1?8:stoi(argv[1]);
    if(limit!=2 && limit!=4 && limit!=6 && limit!=8 && limit!=10)
        throw invalid_argument("choose 2, 4, 6, 8 or 10");
    // Known negative control. Check that congestion is actually detected.
    try{
        Check<6,5>().run();
        throw runtime_error("missed the gap-five trap");
    }catch(const Closed&){
        cout<<"Control passed, n=6 gap 5 has a closed congested component"<<endl;
    }
    try{
        Check<2>().run();
        if(limit>=4)Check<4>().run();
        if(limit>=6)Check<6>().run();
        if(limit>=8)Check<8>().run();
        if(limit>=10)Check<10>().run();
    }catch(const Closed&){
        cerr<<"Failure, closed component with ties for gap n+1"<<endl;
        return 1;
    }
}

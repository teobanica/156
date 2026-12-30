// c++ -O3 -std=c++17 graph_cpu.cpp -o graph_cpu
#include <algorithm>
#include <array>
#include <cstdio>
#include <cstdlib>
#include <numeric>
template<int p> void run(){
    std::array<int,p> a{};
    std::iota(a.begin(),a.end(),0);
    unsigned hist[p]={},n=0,other=0;
    do {
        ++n;
        int first=0;
        for(int h=1;h<=p/2;h++) {
            int counts[p]={};
            for(int x=0;x<p;x++) ++counts[(p+a[(x+h)%p]-a[x])%p];
            if(std::find(counts,counts+p,1)!=counts+p) { first=h; break; }
        }
        if(!first && !std::is_sorted(a.begin(),a.end())) {++other; for(int v:a) std::fprintf(stderr,"%d ",v); std::fprintf(stderr,"\n");}
        else ++hist[first];
    } while(std::next_permutation(a.begin()+2,a.end()));
    std::printf("p=%d normalized=%u identity=%u other=%u first_singletons",p,n,hist[0],other);
    for(int h=1;h<=p/2;h++) std::printf(" %u",hist[h]);
    std::puts("");
    if(hist[0]!=1) std::exit(3);
}
int main(){run<5>();run<7>();run<11>();run<13>();}

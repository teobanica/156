// nvcc -O3 -std=c++17 -arch=sm_86 graph_scan.cu -o graph_scan
// Enumerate normalized permutations and test all nonzero graph differences.
#include <cuda_runtime.h>
#include <cstdio>
#include <cstdlib>
#define CHECK(x) do { auto status=(x); if(status!=cudaSuccess) { std::fprintf(stderr,"%s\n",cudaGetErrorString(status)); std::exit(2); } } while(0)

template<int p>
__global__ void count_graphs(unsigned n, unsigned *hist) {
    unsigned rank=blockDim.x*blockIdx.x+threadIdx.x;
    if(rank>=n) return;
    int perm[p], pool[p];
    perm[0]=0; perm[1]=1;
    for(int i=2;i<p;i++) pool[i]=i;
    for(int i=2;i<p;i++) {
        int j=i+rank%(p-i);
        rank/=p-i;
        perm[i]=pool[j];
        pool[j]=pool[i];
    }
    for(int h=1;h<=p/2;h++) {
        unsigned seen=0, repeated=0;
        for(int x=0;x<p;x++) {
            int v=(perm[(x+h)%p]+p-perm[x])%p;
            unsigned mask=1u<<v;
            repeated |= seen & mask;
            seen |= mask;
        }
        if(seen!=repeated) {atomicAdd(hist+h,1);return;}
    }
    bool id=true;
    for(int i=0;i<p;i++) id &= (perm[i]==i);
    atomicAdd(hist+(id ? 0 : p-1),1);
}
template<int p> void run() {
    unsigned n=1;
    for(int i=2;i<=p-2;i++) n*=i;
    unsigned *hist;
    CHECK(cudaMallocManaged(&hist,p*sizeof(unsigned)));
    CHECK(cudaMemset(hist,0,p*sizeof(unsigned)));
    count_graphs<p><<<(n+127)/128,128>>>(n,hist);
    CHECK(cudaGetLastError());
    CHECK(cudaDeviceSynchronize());
    unsigned sum=0;
    for(int i=0;i<p;i++) sum+=hist[i];
    if(sum!=n || hist[0]!=1) std::exit(3);
    std::printf("p=%d normalized=%u identity=%u other=%u first_singletons",p,n,hist[0],hist[p-1]);
    for(int i=1;i<=p/2;i++) std::printf(" %u",hist[i]);
    std::puts("");
    CHECK(cudaFree(hist));
}
int main() {
    cudaDeviceProp dev;
    CHECK(cudaGetDeviceProperties(&dev,0));
    int runtime; CHECK(cudaRuntimeGetVersion(&runtime));
    std::printf("backend=cuda fallback=false device=%s runtime=%d threads=128\n",dev.name,runtime);
    run<5>(); run<7>(); run<11>(); run<13>();
}

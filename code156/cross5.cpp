// Exact test for the minimal columns in dimension 25.
// Build: c++ -std=c++17 -O3 cross5.cpp -o cross5
#include <algorithm>
#include <array>
#include <cassert>
#include <cstdint>
#include <iostream>
#include <vector>
using List = std::array<int,5>;
using Row = std::array<int,6>;  // slot 0 unused
List perm[120], diff[120][120];

// Compare row y with row z for the element g of Z/6.
// Returns 0 for failure, otherwise +1 or -1 for the corresponding pattern.
int test(const Row &y, const Row &z, int g) {
    List count{};
    for (int t = 1; t <= 5; ++t) {
        int u = (t+g)%6;
        if (!u) continue;
        const List &a = diff[y[u]][z[t]];
        for (int x=0; x<5; ++x) count[x] += a[x];
    }
    if (g==0) return count == List{5,5,5,5,5};
    std::sort(count.begin(),count.end());
    if (count==List{3,3,3,3,8}) return 1;
    if (count==List{0,5,5,5,5}) return -1;
    return 0;
}

int main() {
    List a{0,1,2,3,4};
    int n=0;
    do { perm[n++]=a; } while (std::next_permutation(a.begin(),a.end()));
    assert(n==120);
    for (int i=0; i<n; ++i)
        for (int j=0; j<n; ++j)
            for (int x=0; x<5; ++x)
                ++diff[i][j][(5+perm[i][x]-perm[j][x])%5];
    std::vector<Row> valid, negative, others;
    for (int b=0; b<n; ++b)
        for (int d=0; d<n; ++d)
            for (int e=0; e<n; ++e) {
                Row y{0,0,b,0,d,e};
                int sign=test(y,y,3); // independent of slot 3
                if (!sign) continue;
                for (int c=0; c<n; ++c) {
                    y[3]=c;
                    if (!test(y,y,1) || !test(y,y,2)) continue;
                    valid.push_back(y);
                    if (sign<0) negative.push_back(y);
                }
            }
    // Keep every first permutation whose first image is zero.
    for (const List &p: perm) if (p[0]==0)
        for (const Row &y: valid) {
            Row z{};
            for (int t=1; t<=5; ++t) {
                for (int x=0; x<5; ++x) a[x]=perm[y[t]][p[x]];
                z[t]=std::lower_bound(perm,perm+n,a)-perm;
                assert(z[t]<n && perm[z[t]]==a);
            }
            others.push_back(z);
        }
    std::cout << "valid " << valid.size() << " negative " << negative.size()
              << " others " << others.size() << '\n';
    std::array<std::uint64_t,6> passed{};
    int max_degree=0;
    for (const Row &y: negative) {
        int degree=0;
        for (const Row &z: others) {
            int g=0;
            while (g<6 && test(y,z,g)) ++passed[g++];
            if (g==6) ++degree;
        }
        max_degree=std::max(max_degree,degree);
    }
    std::cout << "successive passes";
    for (auto x: passed) std::cout << " " << x;
    std::cout << "\nmaximum degree " << max_degree << '\n';
    return max_degree<19 ? 0 : 1;
}

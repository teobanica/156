# Commuting families of Hadamard matrices 8: unbiased bases

**T. Banica and S. Pineda Montoya** (2026)

[Paper (PDF, 56 pages)](156.pdf) · [LaTeX source](156.tex) · [Code and reference files](code156/)

[Hexagon 2612.11674](https://hexagonmath.org/2612.11674v1) · [Zenodo 10.5281/zenodo.25772843](https://doi.org/10.5281/zenodo.25772843)

## How many unbiased bases can commuting matrices give?

Count the coordinate basis along with the bases given by the commuting Hadamard matrices. In dimension $m^2$ with $m>1$, suppose a common eigenvector has exactly $m$ nonzero coordinates. [Theorem A](156.pdf#page=2) gives at most $m+1$ bases.

If the matrices also admit a common orthonormal eigenbasis with all coordinates of modulus $1/m$, the bound drops to $m$. Both bounds are attained for every prime power $m$. In dimension 9, for example, the two sharp bounds are 4 and 3.

The paper also treats [complete systems](156.pdf#page=28) and [quadratic Fourier bases](156.pdf#page=38). In dimensions 3, 5 and 7 the maximum number of bases equals the dimension.

## Reproducing the calculations

Use Python 3.10 or later with the standard library. Keep Python assertions enabled. The directory called `code8-5-6` in the paper is [code156/](code156/) here.

Start in the repository root.

```sh
cd code156
python3 -B check.py
python3 -B compatibility.py > compatibility.out
diff -u compatibility.txt compatibility.out
```

[check.py](code156/check.py) runs eight Python tests and compares them with the stored outputs. [compatibility.py](code156/compatibility.py) compares the CPU and CUDA histograms and computes degrees for the 104 exceptional permutations at 13. It finds 39 vertices of degree 0 and 65 of degree 4.

### Separate C++ enumerations

With a C++17 compiler, run these commands from `code156/`. The graph program writes the list of exceptions to standard error. The second program checks the minimal columns in dimension 25.

```sh
c++ -O3 -std=c++17 graph_cpu.cpp -o graph_cpu
./graph_cpu > graph_cpu.out 2> other13.out
diff -u graph_cpu.txt graph_cpu.out
diff -u other13.txt other13.out
c++ -O3 -std=c++17 cross5.cpp -o cross5
./cross5 > cross5.out
diff -u cross5.txt cross5.out
```

### Optional CUDA runs

The CPU checks above work without a GPU. To repeat the GPU calculations, run the following in `code156/` with the NVIDIA CUDA toolkit. The reference device used `sm_86`. Adjust the architecture flag for your GPU.

```sh
nvcc -O3 -std=c++17 -arch=sm_86 graph_scan.cu -o graph_scan
./graph_scan > graph_scan.cuda.out
```

Compare the numerical results with the archived runs. Device names, timings and build notes may differ.

The reference for [graph_scan.cu](code156/graph_scan.cu) is [graph_scan.txt](code156/graph_scan.txt).

## Building the paper

Run `pdflatex 156.tex` three times from the repository root to resolve the contents and cross-references. The [computational section](156.pdf#page=54) describes how the programs relate to the proofs.

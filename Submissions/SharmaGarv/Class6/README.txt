Algorithms in Finance | Class 6 lab

Run from this folder with Python 3.12. All imports are from the standard library.
    python -B -m unittest -v
    python -B benchmark.py

The benchmark command prints medians and accuracy measures and regenerates
benchmark.csv with every repeat. The two random pricers share the same list
in each repeat, so their generation rows report the same measurement. Grid
rows have a blank seed. Every total is generation plus estimation for that
repeat. Results below were measured locally on Windows with Python 3.12.16.

Five-draw trace
For each z, compute S_T = 100 * exp(0.02 + 0.20*z) and discount
max(S_T - 100, 0) by exp(-0.04). For the first draw, z = 0.5 gives
S_T = 112.74968516 and a payoff of 12.24976285. The five discounted
payoffs in order are 12.24976285, 0, 36.23403732, 1.94092342, and 0.
Their mean is 10.08494472, and their sample standard deviation divided
by sqrt(5) is 6.92170060. With seven zero draws the payoff is constant at
1.94092342, so the standard error is zero. With those draws and strike 109
every payoff is zero. The exact Black-Scholes price is 9.925053717274437.

Revision
The first version uses the running sum and sum of squares. Its variance
calculation can lose precision when subtracting two nearly equal terms.
Welford's update instead accumulates deviations from a running mean. Both
versions process a draw iterable in one pass. The same tests check both versions.
For seven draws equal to -0.05, the sums version reports a small positive
standard error (about 8e-9) from rounding. Welford returns zero.

Test-first check
A replay with the pricing and draw functions stubbed out produced 12 errors
across the eight tests and their subtests. The same eight tests pass with
the finished implementation. The replay documents a fresh check and the
original pre-implementation run is unverified.

For 100,000 normal draws, the test tolerances are roughly four sampling
standard errors. The sampling standard errors are 1/sqrt(m) for the mean,
sqrt(2/(m-1)) for the sample variance, and sqrt(p*(1-p)/m) for the share
below 1.96, using p = 0.975.

Grid comparison
Absolute errors use the slide's rounded reference of 9.9251. Random seed 42.

         m     Random error       Grid error       Random SE         Grid SE*
        10       3.4059578         0.4283365        3.1403788        4.3254308
       100       0.0209551         0.0374573        1.5735400        1.4294455
     1,000       0.7092486         0.0036642        0.4899173        0.4553943
    10,000       0.0157075         0.0004026        0.1441423        0.1441617
   100,000       0.0263904         0.0000818        0.0456773        0.0455943

With an ordinary least-squares fit of log(error) against log(m), the slopes
over these five sizes are -0.94 for the grid and -0.43 for this random run.
The first two tenfold increases in m reduce grid error by factors of 11.4
and 10.2, consistent with approximately inverse-linear convergence here.
The grid's slope using the full-precision benchmark is -1.02. The random
error fluctuates with m. The expected Monte Carlo scale is O(m^(-1/2)).

*The program returns the same standard-error formula for grid draws.
Its sampling interpretation requires independent random draws. Repeating the
deterministic grid with any seed gives the same interval. At m = 1,000 that
interval is [9.0288631, 10.8140086] and would cover in 200 of 200 repetitions.
The actual random-draw coverage check covered in 188 of 200 repetitions.

A monthly path uses 12 coordinates. Ten grid values on each coordinate give
10^12 points. The midpoint grid can be efficient in one dimension. In higher
dimensions a full product grid quickly becomes impractical. Quasi-Monte
Carlo uses low-discrepancy points across the whole 12-dimensional cube
without forming that product. Its accuracy advantage depends on the payoff
and its effective dimension.

Runtime medians (seconds)
                 Shared        Sums          Sums       Welford       Welford
         m   generation  estimation         total    estimation         total
     1,000    0.0002023   0.0002568     0.0004603     0.0002905     0.0004915
    10,000    0.0019136   0.0025891     0.0045308     0.0029195     0.0049100
   100,000    0.0205776   0.0261172     0.0467449     0.0301015     0.0507292
 1,000,000    0.2200578   0.2608861     0.4826838     0.2958642     0.5166488

Median total time per path was about 0.45-0.48 microseconds for sums and
0.49-0.52 microseconds for Welford, consistent with linear runtime.

Random accuracy (both versions agree at the precision shown)
         m      Estimate       Std. error      Abs. error     sqrt(m) x SE
     1,000    10.6343486        0.4899173       0.7092486          15.4925
    10,000     9.9093925        0.1441423       0.0157075          14.4142
   100,000     9.9514904        0.0456773       0.0263904          14.4444
 1,000,000     9.9143830        0.0144017       0.0107170          14.4017

Optional memory check
A separate tracemalloc run at m = 1,000,000, seed 42, measured 3,692 peak
traced bytes with a generator and 32,449,648 with a list. Tracing began
before draw creation in both cases. Both runs returned the same result.

AI record
Codex drafted the Python implementation, tests, benchmark, and these notes.
It checked the test expectations against the payoff formula and ran the
tests and benchmark. The implementation uses Welford for the main pricer
and retains the sums version for comparison. The final notes clarify the grid's standard error
and label the pre-implementation check as a replay.

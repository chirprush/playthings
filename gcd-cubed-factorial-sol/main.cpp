#include <iostream>
#include <vector>
#include <string>
#include <map>
#include <set>
#include <algorithm>
#include <cmath>

#include <cstdlib>
#include <ctime>

typedef unsigned long long ll;

ll powmod(ll a, ll b, ll m) {
    ll ans = 1;
    while (b) {
        if (b % 2 == 1) { ans = (ans * a) % m; }
        b /= 2;
        a = (a * a) % m;
    }
    return ans;
}

ll find_generator(ll p, const std::vector<ll> &lpf) {
    while (true) {
        ll gen = (rand() % (p - 1) + 1);
        ll ord = p - 1;

        bool ok = true;

        while (ord > 1) {
            ll q = lpf[ord];

            while (ord % q == 0) { ord /= q; }

            if (powmod(gen, (p - 1) / q, p) == 1) {
                ok = false;
                break;
            }
        }

        if (ok) { return gen; }
    }
}

ll factmod(ll n, ll p) {
    if (n >= p) {
        return 0;
    }

    ll result = 1;

    for (ll k = 2; k <= n; k++) {
        result *= k;
        result %= p;
    }

    return result;

    // ll result = 1;

    // ll tmp = n;

    // while (tmp > 1) {
    //     ll q = lpf[tmp];

    //     while (tmp % q == 0) { tmp /= q; }

    //     ll e = 0;

    //     ll tmp_ = n / q;

    //     while (tmp_ > 0) {
    //         e += tmp_;
    //         tmp_ /= q;
    //     }

    //     std::cout << "(" << q << ", " << e << ")" << std::endl;

    //     result *= powmod(q, e, p);
    //     result %= p;
    // }

    // return result;
}

int main() {
    srand(time(0));

    constexpr ll N = 1e8;

    std::vector<bool> sieve(N + 1, true);
    std::vector<ll> lpf(N + 1, N);

    std::vector<ll> primes;

    for (ll p = 2; p <= N /* std::ceil(std::sqrt(N)) */; p++) {
        if (!sieve[p]) { continue; }

        primes.push_back(p);
        lpf[p] = p;

        for (ll j = p; j * p <= N; j++) {
            sieve[j * p] = false;
            lpf[j * p] = std::min(lpf[j * p], p);
        }
    }

    ll count = 0;

    for (const ll &p : primes) {
        if (p % 3 != 1) { continue; }

        ll g = find_generator(p, lpf);

        count++;

        if (count % 1000 == 0) {
            std::cout << count << std::endl;
        }

        ll w1 = powmod(g, (p - 1) / 3, p);
        ll w2 = w1 * w1 % p;

        if (factmod(w1, p) == 1) {
            std::cout << "Solution: " << w1 << " with prime factor " << p << std::endl;
        }

        if (factmod(w2, p) == 1) {
            std::cout << "Solution: " << w2 << " with prime factor " << p << std::endl;
        }
    }

    return 0;
}

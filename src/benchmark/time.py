import time
import statistics


def statistics_for(times):
    """
    Calculate statistical measurements for a list
    of benchmark timings in milliseconds.
    """

    return {
        "mean": statistics.mean(times),
        "median": statistics.median(times),
        "stdev": statistics.stdev(times),
        "p95": statistics.quantiles(times, n=100)[94],
        "p99": statistics.quantiles(times, n=100)[98],
        "min": min(times),
        "max": max(times),
    }


def time_required(kem, iterations=1000):
    """
    Benchmark a KEM implementation.

    Measures:
        - Key generation
        - Encapsulation
        - Decapsulation

    All timings are in milliseconds.
    """

    # ============================================================
    # KEY GENERATION
    # ============================================================

    keygen_times = []
    keypairs = []

    for _ in range(iterations):

        start = time.perf_counter()

        public_key, private_key = kem.keygen()

        elapsed = (time.perf_counter() - start) * 1000

        keygen_times.append(elapsed)

        keypairs.append(
            (public_key, private_key)
        )

    # ============================================================
    # ENCAPSULATION
    # ============================================================

    encaps_times = []
    encaps_results = []

    for public_key, private_key in keypairs:

        start = time.perf_counter()

        shared_secret, ciphertext = kem.encaps(public_key)

        elapsed = (time.perf_counter() - start) * 1000

        encaps_times.append(elapsed)

        encaps_results.append(
            (private_key, ciphertext, shared_secret)
        )

    # ============================================================
    # DECAPSULATION
    # ============================================================

    decaps_times = []

    for private_key, ciphertext, shared_secret in encaps_results:

        start = time.perf_counter()

        recovered_secret = kem.decaps(
            private_key,
            ciphertext
        )

        elapsed = (time.perf_counter() - start) * 1000

        decaps_times.append(elapsed)

        # Verify correctness
        assert (
            shared_secret == recovered_secret
        ), "Shared secrets do not match!"

    # ============================================================
    # RETURN RESULTS
    # ============================================================

    return {
        "keygen": statistics_for(keygen_times),

        "encaps": statistics_for(encaps_times),

        "decaps": statistics_for(decaps_times),

        "raw": {
            "keygen": keygen_times,
            "encaps": encaps_times,
            "decaps": decaps_times,
        },

        # Standardized algorithm sizes
        "public_key_size": kem.public_key_size,
        "secret_key_size": kem.secret_key_size,
        "ciphertext_size": kem.ciphertext_size,
        "shared_secret_size": kem.shared_secret_size,
    }
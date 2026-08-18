import time
import statistics


def statistics_for(times):
    return {
        "mean": statistics.mean(times),
        "median": statistics.median(times),
        "stdev": statistics.stdev(times),
        "p95": statistics.quantiles(times, n=100)[94],
    }


def time_required(kem, iterations=1000):
    keygen_times = []
    keypairs = []
    for _ in range(iterations):
        start = time.perf_counter()
        pk, sk = kem.keygen()
        elapsed = (time.perf_counter() - start) * 1000
        keygen_times.append(elapsed)
        keypairs.append((pk,sk))

    encaps_times = []
    encaps_result = []
    for pk,sk in keypairs:
        start = time.perf_counter()
        key, c = kem.encaps(pk)
        elapsed = (time.perf_counter() - start) * 1000
        encaps_times.append(elapsed)
        encaps_result.append((sk,c,key))

    decaps_times = []
    for sk,c,key in encaps_result:
        start = time.perf_counter()
        _key = kem.decaps(sk, c)
        elapsed = (time.perf_counter() - start) * 1000
        decaps_times.append(elapsed)
        assert key == _key, "Shared secrets do not match!"
    pk,sk = keypairs[0]
    _,c,key=encaps_result[0]
    return {
        "keygen": statistics_for(keygen_times),
        "encaps": statistics_for(encaps_times),
        "decaps": statistics_for(decaps_times),

        "raw": {
            "keygen": keygen_times,
            "encaps": encaps_times,
            "decaps": decaps_times,
        },

        "public_key_size": len(pk),
        "secret_key_size": len(sk),
        "ciphertext_size": len(c),
        "shared_secret_size": len(key),
    }
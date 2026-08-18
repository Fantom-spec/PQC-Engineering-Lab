# import time
# def time_required(kem, iterations=1000):
#     start = time.perf_counter()
#     for _ in range(iterations):
#         pk, sk = kem.keygen()
#     keygen_time = (time.perf_counter() - start) / iterations * 1000

#     start = time.perf_counter()
#     for _ in range(iterations):
#         key, c = kem.encaps(pk)
#     encaps_time = (time.perf_counter() - start) / iterations * 1000

#     start = time.perf_counter()
#     for _ in range(iterations):
#         _key = kem.decaps(sk, c)
#     decaps_time = (time.perf_counter() - start) / iterations * 1000

#     assert key == _key, "Shared secrets do not match!"

#     return {
#         "keygen": keygen_time,
#         "encaps": encaps_time,
#         "decaps": decaps_time,
#         "public_key_size": len(pk),
#         "secret_key_size": len(sk),
#         "cipher_text_size": len(c),
#         "shared_secret_size": len(key),
#     }
import time
import statistics


def statistics_for(times):
    return {
        "mean": statistics.mean(times),
        "median": statistics.median(times),
        "stdev": statistics.stdev(times),
        "p95": statistics.quantiles(times, n=100)[94]
    }


def time_required(kem, iterations=1000):

    # Key generation
    keygen_times = []

    for _ in range(iterations):
        start = time.perf_counter()

        pk, sk = kem.keygen()

        elapsed = (time.perf_counter() - start) * 1000
        keygen_times.append(elapsed)


    # Encapsulation
    encaps_times = []

    for _ in range(iterations):
        start = time.perf_counter()

        key, c = kem.encaps(pk)

        elapsed = (time.perf_counter() - start) * 1000
        encaps_times.append(elapsed)


    # Decapsulation
    decaps_times = []

    for _ in range(iterations):
        start = time.perf_counter()

        _key = kem.decaps(sk, c)

        elapsed = (time.perf_counter() - start) * 1000
        decaps_times.append(elapsed)


    assert key == _key, "Shared secrets do not match!"


    return {
        "keygen": statistics_for(keygen_times),
        "encaps": statistics_for(encaps_times),
        "decaps": statistics_for(decaps_times),

        "public_key_size": len(pk),
        "secret_key_size": len(sk),
        "ciphertext_size": len(c),
        "shared_secret_size": len(key),
    }
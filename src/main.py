# # from kyber_py.kyber import Kyber768
# # pk,sk=Kyber768.keygen()
# # key,c=Kyber768.encaps(pk)
# # _key=Kyber768.decaps(sk,c)
# # #print(key,type(key))
# # print(key.hex())
# # print(_key.hex())

# from kyber_py.kyber import Kyber512, Kyber768, Kyber1024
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

# results = [("ML-KEM-512", Kyber512),("ML-KEM-768", Kyber768),("ML-KEM-1024", Kyber1024)]

# for name,kem in results:
#     result = time_required(kem)
#     print(f"\n===== {name} =====")
#     print(f"Key generation : {result['keygen']:.2f} ms")
#     print(f"Encapsulation  : {result['encaps']:.2f} ms")
#     print(f"Decapsulation  : {result['decaps']:.2f} ms")
#     print(f"Public key     : {result['public_key_size']} bytes")
#     print(f"Secret key     : {result['secret_key_size']} bytes")
#     print(f"Ciphertext     : {result['cipher_text_size']} bytes")
#     print(f"Shared secret  : {result['shared_secret_size']} bytes")
from algorithms.ml_kem import ML_KEM
from benchmark.time import time_required


for name, kem in ML_KEM.items():

    result = time_required(kem)

    print(f"\n===== {name} =====")

    print("Key generation:")
    print(f"  Mean       : {result['keygen']['mean']:.4f} ms")
    print(f"  Median     : {result['keygen']['median']:.4f} ms")
    print(f"  Std Dev    : {result['keygen']['stdev']:.4f} ms")
    print(f"  P95        : {result['keygen']['p95']:.4f} ms")

    print("Encapsulation:")
    print(f"  Mean       : {result['encaps']['mean']:.4f} ms")
    print(f"  Median     : {result['encaps']['median']:.4f} ms")
    print(f"  Std Dev    : {result['encaps']['stdev']:.4f} ms")
    print(f"  P95        : {result['encaps']['p95']:.4f} ms")

    print("Decapsulation:")
    print(f"  Mean       : {result['decaps']['mean']:.4f} ms")
    print(f"  Median     : {result['decaps']['median']:.4f} ms")
    print(f"  Std Dev    : {result['decaps']['stdev']:.4f} ms")
    print(f"  P95        : {result['decaps']['p95']:.4f} ms")

    print(f"Public key     : {result['public_key_size']} bytes")
    print(f"Secret key     : {result['secret_key_size']} bytes")
    print(f"Ciphertext     : {result['ciphertext_size']} bytes")
    print(f"Shared secret  : {result['shared_secret_size']} bytes")
import itertools
import time
from concurrent.futures import ThreadPoolExecutor, as_completed


class BruteForceResult:
    def __init__(self):
        self.found = False
        self.value = ""
        self.attempts = 0
        self.elapsed = 0.0

    def __str__(self):
        if self.found:
            return f"[FOUND] {self.value}\nAttempts: {self.attempts:,}\nTime: {self.elapsed:.2f}s"
        return f"Not found.\nAttempts: {self.attempts:,}\nTime: {self.elapsed:.2f}s"


class BruteForce:
    def __init__(self, charset, min_length=1, max_length=8, threads=1):
        self.charset = charset
        self.min_length = min_length
        self.max_length = max_length
        self.threads = threads
        self._cancelled = False

    def cancel(self):
        self._cancelled = True

    def _generate(self, length):
        return itertools.product(self.charset, repeat=length)

    def _chunk_search(self, length, validator, start_chars):
        attempts = 0
        for combo in itertools.product(self.charset, repeat=length):
            if self._cancelled:
                return None, attempts
            candidate = "".join(combo)
            if candidate[0] not in start_chars:
                continue
            attempts += 1
            if validator(candidate):
                return candidate, attempts
        return None, attempts

    def search(self, validator):
        self._cancelled = False
        result = BruteForceResult()
        start_time = time.time()

        if self.threads <= 1:
            for length in range(self.min_length, self.max_length + 1):
                if self._cancelled:
                    break
                for combo in self._generate(length):
                    if self._cancelled:
                        break
                    result.attempts += 1
                    candidate = "".join(combo)
                    if validator(candidate):
                        result.found = True
                        result.value = candidate
                        result.elapsed = time.time() - start_time
                        return result
        else:
            chunk_size = max(1, len(self.charset) // self.threads)
            with ThreadPoolExecutor(max_workers=self.threads) as executor:
                futures = {}
                for length in range(self.min_length, self.max_length + 1):
                    for i in range(0, len(self.charset), chunk_size):
                        if self._cancelled:
                            break
                        chunk = self.charset[i:i + chunk_size]
                        future = executor.submit(self._chunk_search, length, validator, chunk)
                        futures[future] = length

                for future in as_completed(futures):
                    if self._cancelled:
                        break
                    candidate, attempts = future.result()
                    result.attempts += attempts
                    if candidate:
                        result.found = True
                        result.value = candidate
                        self._cancelled = True
                        break

        result.elapsed = time.time() - start_time
        return result

    def search_hash(self, target_hash, algo="md5"):
        from bf.hash_utils import verify_hash
        return self.search(lambda c: verify_hash(c, target_hash, algo))

    def search_wordlist(self, wordlist_path, target_hash, algo="md5"):
        from bf.hash_utils import verify_hash
        result = BruteForceResult()
        start_time = time.time()

        try:
            with open(wordlist_path, "r", encoding="latin-1") as f:
                for line in f:
                    if self._cancelled:
                        break
                    candidate = line.strip()
                    result.attempts += 1
                    if verify_hash(candidate, target_hash, algo):
                        result.found = True
                        result.value = candidate
                        break
                    if result.attempts % 100000 == 0:
                        print(f"\rAttempts: {result.attempts:,}", end="", flush=True)
        except FileNotFoundError:
            print(f"Error: File not found: {wordlist_path}")
            return result

        result.elapsed = time.time() - start_time
        return result

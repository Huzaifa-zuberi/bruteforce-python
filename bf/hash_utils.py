import hashlib


def hash_string(text, algo="md5"):
    h = hashlib.new(algo)
    h.update(text.encode())
    return h.hexdigest()


def identify_hash_type(hash_value):
    length = len(hash_value.strip())
    if length == 32:
        return "md5"
    elif length == 40:
        return "sha1"
    elif length == 64:
        return "sha256"
    return "unknown"


def verify_hash(candidate, target_hash, algo="md5"):
    return hash_string(candidate, algo) == target_hash

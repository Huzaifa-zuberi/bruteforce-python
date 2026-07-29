import sys
import os

sys.path.insert(0, os.path.dirname(__file__))

from bf import Charset, BruteForce, hash_string, identify_hash_type, verify_hash


def test_charset():
    assert len(Charset.resolve("lower")) == 26
    assert len(Charset.resolve("digits")) == 10
    assert len(Charset.resolve("hex")) == 16
    print("PASS: charset")


def test_hash():
    assert hash_string("hello") == "5d41402abc4b2a76b9719d911017c592"
    assert hash_string("hello", "sha1") == "aaf4c61ddcc5e8a2dabede0f3b482cd9aea9434d"
    assert hash_string("hello", "sha256") == "2cf24dba5fb0a30e26e83b2ac5b9e29e1b161e5c1fa7425e73043362938b9824"
    print("PASS: hash")


def test_identify():
    assert identify_hash_type("5d41402abc4b2a76b9719d911017c592") == "md5"
    assert identify_hash_type("aaf4c61ddcc5e8a2dabede0f3b482cd9aea9434d") == "sha1"
    print("PASS: identify hash type")


def test_verify():
    assert verify_hash("hello", "5d41402abc4b2a76b9719d911017c592", "md5")
    assert not verify_hash("world", "5d41402abc4b2a76b9719d911017c592", "md5")
    print("PASS: verify hash")


def test_search():
    bf = BruteForce("abc", min_length=2, max_length=2)
    result = bf.search(lambda c: c == "ba")
    assert result.found
    assert result.value == "ba"
    print("PASS: search")


def test_hash_crack():
    bf = BruteForce("abc", min_length=2, max_length=2)
    target = hash_string("bc")
    result = bf.search_hash(target)
    assert result.found
    assert result.value == "bc"
    print("PASS: hash crack")


def test_multithread():
    bf = BruteForce("abc", min_length=2, max_length=2, threads=4)
    result = bf.search(lambda c: c == "ca")
    assert result.found
    assert result.value == "ca"
    print("PASS: multithread")


if __name__ == "__main__":
    test_charset()
    test_hash()
    test_identify()
    test_verify()
    test_search()
    test_hash_crack()
    test_multithread()
    print("\nAll tests passed!")

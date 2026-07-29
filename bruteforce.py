import argparse
import sys
import os

sys.path.insert(0, os.path.dirname(__file__))

from bf import Charset, BruteForce, identify_hash_type


def print_usage():
    print("""BruteForce Framework - CTF Tool

Usage: python bruteforce.py [options]

Modes:
  --custom       Custom string brute force
  --hash <type>  Hash cracking (md5, sha1, sha256)
  --wordlist     Wordlist-based search

Options:
  --target <str> Target string/hash
  --charset <s>  Character set (lower, upper, digits, special, alpha, all, hex)
  --min <n>      Min length (default: 1)
  --max <n>      Max length (default: 8)
  --threads <n>  Thread count (default: 1)
  --wordlist <f> Path to wordlist file

Examples:
  python bruteforce.py --custom --target hello --charset lower --max 6
  python bruteforce.py --hash md5 --target 5d41402abc4b2a76b9719d911017c592 --charset lower --max 5
  python bruteforce.py --wordlist --target <hash> --wordlist rockyou.txt
""")


def main():
    parser = argparse.ArgumentParser(description="BruteForce Framework - CTF Tool")
    parser.add_argument("--custom", action="store_true", help="Custom string brute force")
    parser.add_argument("--hash", metavar="TYPE", help="Hash cracking (md5, sha1, sha256)")
    parser.add_argument("--wordlist", action="store_true", help="Wordlist-based search")
    parser.add_argument("--target", help="Target string/hash")
    parser.add_argument("--charset", default="lower", help="Character set")
    parser.add_argument("--min", type=int, default=1, help="Min length")
    parser.add_argument("--max", type=int, default=8, help="Max length")
    parser.add_argument("--threads", type=int, default=1, help="Thread count")
    parser.add_argument("--wordlist-file", help="Path to wordlist file")

    args = parser.parse_args()

    if not any([args.custom, args.hash, args.wordlist]):
        print_usage()
        return 1

    if not args.target and not args.wordlist:
        print("Error: --target required")
        return 1

    charset = Charset.resolve(args.charset)
    mode = "custom"
    hash_algo = "md5"

    if args.hash:
        mode = "hash"
        hash_algo = args.hash
    elif args.wordlist:
        mode = "wordlist"

    print(f"BruteForce Framework")
    print(f"Mode: {mode}")
    print(f"Charset: {len(charset)} characters")
    print(f"Length: {args.min}-{args.max}")
    print(f"Threads: {args.threads}\n")

    bf = BruteForce(charset, args.min, args.max, args.threads)

    if mode == "wordlist":
        wordlist_path = args.wordlist_file
        if not wordlist_path:
            print("Error: --wordlist-file required for wordlist mode")
            return 1
        result = bf.search_wordlist(wordlist_path, args.target, hash_algo)
    elif mode == "hash":
        result = bf.search_hash(args.target, hash_algo)
    else:
        result = bf.search(lambda c: c == args.target)

    print(f"\n{result}")
    return 0 if result.found else 1


if __name__ == "__main__":
    sys.exit(main())

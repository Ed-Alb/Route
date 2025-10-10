def obscure_answer(ans, key):
    return ''.join([chr(ord(c) ^ (ord(key[(i + 2) % len(ans)]) % 3)) for i, c in enumerate(ans)])

def decrypt(key):
    # (OPTIONAL) TODO - find the original 
    pass

def main():
    answer = "??????"
    key = "tricky" # It stays like this.
    res = obscure_answer(answer, key)
    print(res) # ...

if __name__ == "__main__":
    main()

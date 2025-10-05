# Simple flag checker for the Beginner CTF
expected = {
    "Forensics": "flag{Hello_from_log}",
    "Crypto": "flag{this_better}",
    "Web": "flag{hidden_in_html_comment}",
    "Reverse": "flag{reverse_me_if_needed}",
    "Stego": "flag{stegano_simple}"
}

def ask(name):
    ans = input(f"Enter flag for {name}: ").strip()
    if ans == expected[name]:
        print("Correct!")
        return 1
    else:
        print("Incorrect. Try again.")
        return 0

if __name__ == '__main__':
    score = 0
    for k in expected:
        score += ask(k)
    print(f"Score: {score}/{len(expected)}")

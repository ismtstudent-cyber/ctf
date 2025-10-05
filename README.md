# Beginner CTF — Package

This folder contains 5 beginner-friendly challenges:

1. **Forensics** — `mystery_log.txt`  
   - Task: Convert the hex payload to ASCII.  
   - Hint: `echo HEX | xxd -r -p` or use an online hex-to-text tool.

2. **Crypto** — `note.enc`  
   - Task: It's a Caesar cipher. Try shifts 1–25.  
   - Hint: Use a short Python script or an online Caesar solver.

3. **Web** — `index_page.html`  
   - Task: Open in browser and View Page Source to find comment with flag.

4. **Reverse** — `tinyprog.c`  
   - Task: Read the source (or compile with `gcc tinyprog.c -o tinyprog`) and run: `./tinyprog opensesame`
   - The program prints the flag when given the correct passphrase.

5. **Stego** — `hidden.png.txt` (simulated)  
   - Task: Inspect the file with `strings hidden.png.txt | grep flag` or open it in a text editor.

## Auto-checker
`check_flags.py` is a simple script that will prompt you for each flag and tell you whether it's correct.

## Flags (for instructor / solution reference)
- Forensics: `flag{Hello_from_log}`
- Crypto: `flag{this_better}`
- Web: `flag{hidden_in_html_comment}`
- Reverse: `flag{reverse_me_if_needed}`
- Stego: `flag{stegano_simple}`

## Notes
- The `hidden.png.txt` file simulates a PNG metadata chunk for simplicity. If you want a real PNG with embedded text, tell me and I can create one.

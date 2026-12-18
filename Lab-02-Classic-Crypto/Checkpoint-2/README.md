# Checkpoint 2 – Substitution Cipher Attacks

## Objective

The objective of this checkpoint was to decrypt two different monoalphabetic substitution ciphers using frequency analysis and pattern recognition.

## Cipher 1: First Substitution Cipher

### Approach

1. Counted the frequency of each letter in the ciphertext using Python.
2. Compared the letter frequencies with the standard frequency distribution of English letters.
3. Considered common English letters such as E, T, A, O, and I as possible substitutions.
4. Examined common word patterns and repeated letters.
5. Gradually refined the substitution mapping until the decrypted text became readable.

### Program

File: `substitution_attack.py`

### Result

The first ciphertext was successfully decrypted.

The plaintext begins:

"In a particular and, in each case, different way..."

### Conclusion

The first substitution cipher was decrypted using frequency analysis and pattern recognition. A monoalphabetic substitution cipher preserves the frequency distribution of the original language, which makes it vulnerable to statistical analysis.

---

## Cipher 2: Second Substitution Cipher

### Approach

1. Counted the frequency of letters in the second ciphertext using Python.
2. Compared the frequency counts with the English letter frequency distribution.
3. Identified likely substitutions by examining common words and repeated patterns.
4. Used recognizable words and sentence structures to improve the mapping.
5. Applied the final substitution mapping to decrypt the ciphertext.

### Program

File: `substitution_cipher2.py`

### Result

The supplied ciphertext was successfully decrypted as far as the provided text allowed.

The plaintext begins:

"Bilbo was very rich and very peculiar, and had been the wonder of the Shire for sixty years..."

The supplied ciphertext ends in the middle of a sentence, so the decrypted output also ends there.

### Conclusion

The second substitution cipher was decrypted using frequency analysis and word-pattern recognition. Recognizing repeated words and familiar English sentence structures helped identify the correct substitutions.

---

## Comparison: Which Cipher Was Easier?

The second cipher was easier to identify and decrypt in our attempt.

The repeated words, recognizable word patterns, and familiar names in its plaintext helped us identify substitutions more quickly. Both ciphers were vulnerable to frequency analysis because monoalphabetic substitution preserves letter-frequency patterns.

## Overall Conclusion

Both substitution ciphers were successfully attacked using frequency analysis and pattern recognition. This experiment demonstrates that monoalphabetic substitution is not secure against frequency-based cryptanalysis, especially when the ciphertext contains enough text to reveal statistical patterns.

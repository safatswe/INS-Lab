# Lab 2: Attacking Classic Crypto Systems

**Course:** CSE-478 – Introduction to Computer Security Lab

## 1. Introduction

The objective of this lab was to attack two classic cryptographic systems and demonstrate their weaknesses by decrypting their ciphertexts.

Two types of encryption techniques were studied:

1. Caesar Cipher
2. Monoalphabetic Substitution Cipher

Python was used to write programs that attempted to recover the original plaintext. The attacks were based on trying possible keys, analyzing letter frequencies, and recognizing common English words and patterns.

## 2. Checkpoint 1: Caesar Cipher Attack

### 2.1 Objective

The objective of this checkpoint was to decrypt a message encrypted using the Caesar cipher.

### 2.2 Understanding the Caesar Cipher

The Caesar cipher is a substitution technique in which each letter is shifted by a fixed number of positions in the alphabet.

For example, if the shift is 3:

- A becomes D.
- B becomes E.
- C becomes F.

The same shift is applied to every letter. Since the English alphabet contains only 26 letters, there are only 26 possible shifts.

### 2.3 Attack Approach

Instead of guessing the encryption key, I used a brute-force approach.

My thought process was:

1. The Caesar cipher has only 26 possible shifts.
2. Therefore, I did not need to know the original key.
3. I wrote a Python program to try every possible shift from 0 to 25.
4. For each shift, the program generated a possible decrypted message.
5. I examined the outputs and identified the one that formed meaningful English text.

This approach was effective because the key space of the Caesar cipher is very small.

### 2.4 Python Implementation

The program used:

- `range(26)` to try all possible shifts.
- `ord()` to convert characters into numerical values.
- `chr()` to convert numerical values back into characters.
- `% 26` to keep the shifted character within the English alphabet.

### 2.5 Result

The correct plaintext was obtained at shift 10:

**"ethereum is the best smart contract platform out there"**

### 2.6 Conclusion

The Caesar cipher was successfully broken using brute-force analysis. The attack demonstrated that a cipher with a very small key space can be easily broken by trying every possible key.

---

## 3. Checkpoint 2: Monoalphabetic Substitution Cipher Attacks

### 3.1 Objective

The objective was to decrypt two different ciphertexts created using monoalphabetic substitution ciphers with different keys.

The lab manual also provided the frequency distribution of English characters to help with the attacks.

### 3.2 Understanding Monoalphabetic Substitution

In a monoalphabetic substitution cipher, each plaintext letter is replaced by another letter according to a fixed substitution key.

Unlike the Caesar cipher, the substitution does not have to follow a fixed alphabetical shift.

For example, a plaintext letter may always be replaced by the same ciphertext letter throughout the message.

This creates a weakness: although the letters are changed, their frequency patterns remain unchanged.

### 3.3 Frequency Analysis

Frequency analysis is a technique used to study how frequently letters appear in a ciphertext.

In normal English text:

- E is one of the most frequently used letters.
- T is the second most frequent letter.
- Other letters also have characteristic frequencies.

According to the lab manual, E occurs approximately 12.22% of the time, while T occurs approximately 9.67% of the time.

Therefore, frequently occurring ciphertext letters can be compared with common English letters to identify possible substitutions.

However, frequency alone cannot always identify the correct letter. Word patterns, repeated letters, and sentence structure are also important.

---

## 4. Cipher 1: First Substitution Cipher

### 4.1 Initial Analysis

I first examined the ciphertext and noticed that the same encrypted letters appeared repeatedly.

My first step was to write a Python program to count the frequency of each character.

The frequency results helped me identify which encrypted letters appeared most often.

### 4.2 Attack Strategy

I followed these steps:

1. Counted the frequency of all letters in the ciphertext.
2. Compared the results with the English letter-frequency distribution.
3. Considered common English letters as possible replacements for frequently occurring ciphertext letters.
4. Examined short words and repeated word patterns.
5. Applied possible substitutions using a Python dictionary.
6. Printed the decrypted message and checked whether the output formed meaningful English sentences.
7. Refined the substitutions until the message became readable.

### 4.3 Result

The first substitution ciphertext was successfully decrypted.

The plaintext begins:

"In a particular and, in each case, different way..."

The decrypted passage discusses individuals who were important to the research of psychohistory.

### 4.4 Conclusion

The first substitution cipher was broken by combining frequency analysis with word-pattern recognition.

The experiment showed that replacing letters does not completely hide the statistical characteristics of English text.

---

## 5. Cipher 2: Second Substitution Cipher

### 5.1 Initial Analysis

The second ciphertext was also encrypted using a monoalphabetic substitution cipher, but it used a different key.

I created another Python program to count the frequency of letters in this ciphertext.

The most frequent encrypted letters were then examined as possible replacements for common English letters.

### 5.2 Attack Strategy

I followed a similar approach:

1. Counted the frequency of each encrypted letter.
2. Compared the frequency results with the English character-frequency table.
3. Identified possible substitutions for frequently occurring letters.
4. Examined common three-letter words and repeated patterns.
5. Used recognizable English words to confirm possible substitutions.
6. Stored the substitutions in a Python dictionary.
7. Used the dictionary to generate a partially decrypted message.
8. Refined the mapping until the plaintext became readable.

Recognizing repeated words was particularly useful. For example, identifying the encrypted word corresponding to "the" helped reveal the substitutions for several letters.

### 5.3 Result

The second ciphertext was successfully decrypted as far as the supplied ciphertext allowed.

The plaintext begins:

"Bilbo was very rich and very peculiar, and had been the wonder of the Shire for sixty years..."

The supplied ciphertext ends in the middle of a sentence, so the decrypted output also ends in the middle of a sentence.

### 5.4 Conclusion

The second substitution cipher was successfully attacked using frequency analysis and word-pattern recognition.

Recognizable words and sentence structures helped confirm the substitution mapping.

---

## 6. Comparison: Which Cipher Was Easier to Break?

In my practical attempt, the second substitution cipher was easier to identify and decrypt.

The repeated words, recognizable names, and familiar English sentence patterns helped me identify the correct substitutions.

Both ciphers demonstrated the same weakness: monoalphabetic substitution preserves the frequency patterns of the original plaintext.

The difficulty of an attack can also depend on the length and characteristics of the ciphertext.

---

## 7. Overall Conclusion

In this lab, I implemented attacks against Caesar and monoalphabetic substitution ciphers using Python.

The Caesar cipher was broken using brute force because it has only 26 possible shifts.

The two substitution ciphers were attacked using frequency analysis and pattern recognition. By comparing ciphertext frequencies with English letter frequencies and examining recognizable word patterns, I was able to recover readable plaintext.

Overall, this lab demonstrated that classic substitution-based encryption techniques have weaknesses and can be attacked using relatively simple cryptanalysis methods.

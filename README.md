# BIP39 Proof-of-Flip

English | [中文](README.zh-CN.md)

A printable A4 worksheet for generating a 24-word [BIP39](https://github.com/bitcoin/bips/blob/master/bip-0039.mediawiki) mnemonic from your own coin flips, so you don't have to trust any device's random number generator.

Everything is done with pen and paper except the 8 checksum bits of word 24. A hardware wallet or an offline computer has to calculate those, and the sheet explains how.

## Preview

Click a page to open the PDF.

<table>
  <tr>
    <td align="center" width="33%"><a href="sheet/BIP39-Coin-Flip-Sheet-EN.pdf"><img src="assets/en-1-sheet.png" width="260" alt="1. Coin flip sheet"></a></td>
    <td align="center" width="33%"><a href="sheet/BIP39-Coin-Flip-Sheet-EN.pdf"><img src="assets/en-2-word24.png" width="260" alt="2. Computing word 24"></a></td>
    <td align="center" width="33%"><a href="sheet/BIP39-Coin-Flip-Sheet-EN.pdf"><img src="assets/en-3-wordlist.png" width="260" alt="3. BIP39 English wordlist"></a></td>
  </tr>
  <tr>
    <td align="center">1. Coin flip sheet</td>
    <td align="center">2. Computing word 24</td>
    <td align="center">3. BIP39 English wordlist</td>
  </tr>
</table>

## Contents

```
.
├── LICENSE
├── README.md
├── README.zh-CN.md
├── assets/            # README preview images
│   ├── en-1-sheet.png  en-2-word24.png  en-3-wordlist.png
│   └── zh-1-sheet.png  zh-2-word24.png  zh-3-wordlist.png
├── sheet/
│   ├── BIP39-Coin-Flip-Sheet-EN.pdf
│   └── BIP39-Coin-Flip-Sheet-ZH.pdf
└── src/
    ├── english.txt
    └── last_word.py
```

| File | Description |
|---|---|
| [`sheet/BIP39-Coin-Flip-Sheet-EN.pdf`](sheet/BIP39-Coin-Flip-Sheet-EN.pdf) | The worksheet in English (3 pages, A4) |
| [`sheet/BIP39-Coin-Flip-Sheet-ZH.pdf`](sheet/BIP39-Coin-Flip-Sheet-ZH.pdf) | The same worksheet in Simplified Chinese. The wordlist is still the official English BIP39 list. |
| [`src/last_word.py`](src/last_word.py) | Offline script that calculates word 24 from words 1–23 and your 3 flipped bits |
| [`src/english.txt`](src/english.txt) | Unmodified copy of the official [BIP39 English wordlist](https://github.com/bitcoin/bips/blob/master/bip-0039/english.txt) from bitcoin/bips |

Both PDFs have the same three pages:

1. **Coin flip sheet**: 24 rows of 11 bit cells, a weight header (1024 … 1), and Index and Word columns. In row 24 you flip only the first 3 cells. The other 8 are marked **X** because they hold the checksum.
2. **Computing word 24**: how the checksum works, step-by-step instructions for a hardware wallet or an offline computer, a table for picking the right candidate, the verification steps, and the full source of `last_word.py`.
3. **BIP39 English wordlist**: all 2048 words on one page (16 columns × 128), each numbered with its Index 0–2047, so you can keep it beside the sheet.

## How it works

As defined in [BIP39](https://github.com/bitcoin/bips/blob/master/bip-0039.mediawiki), a 24-word mnemonic is 256 bits of entropy plus an 8-bit checksum: 264 bits, or 24 words of 11 bits each.

| Part | Bits | Source |
|---|---|---|
| Words 1–23 | 23 × 11 = 253 | 11 coin flips per word |
| Word 24, first 3 bits | 3 | 3 coin flips |
| Word 24, last 8 bits | 8 | First 8 bits of SHA-256(entropy), calculated by a device |

**Index numbering is 0-based.** The Index of a word is its line number in [`src/english.txt`](src/english.txt) minus 1, so `abandon` = 0 and `zoo` = 2047. The sheet and the wordlist page both use this numbering, so you never have to add 1.

**Word 24 cannot be chosen freely.** The 8 checksum bits depend on all 256 bits of entropy. Once words 1–23 and your 3 bits are fixed, exactly one word is valid. Across the 8 possible values of the 3 bits, there are 8 valid candidates, one in each Index range:

| 3 bits | 000 | 001 | 010 | 011 | 100 | 101 | 110 | 111 |
|---|---|---|---|---|---|---|---|---|
| Index of word 24 | 0–255 | 256–511 | 512–767 | 768–1023 | 1024–1279 | 1280–1535 | 1536–1791 | 1792–2047 |

## Usage

1. **Print** [`sheet/BIP39-Coin-Flip-Sheet-EN.pdf`](sheet/BIP39-Coin-Flip-Sheet-EN.pdf) or [`sheet/BIP39-Coin-Flip-Sheet-ZH.pdf`](sheet/BIP39-Coin-Flip-Sheet-ZH.pdf) on A4 at 100% / actual size, not "fit to page".
2. **Prepare a private space.** Leave phones and smart devices outside the room, and check for cameras. Write on a single sheet on a hard surface so nothing presses through to the sheet below.
3. **Flip.** Flip a real coin once for every cell. Never fill a cell by feel. Use 0 = heads and 1 = tails (or the reverse) consistently throughout.
4. **Convert each row.** The Index is the sum of the header values above every cell marked 1. Look up the word with that Index on page 3.
5. **Get word 24.** Flip the first 3 cells of row 24, then calculate the word using one of these methods:
   - **Hardware wallet (recommended).** Use the wallet that will hold the seed, so no extra device sees it.
     - Coldcard: Import Existing → 24 Words
     - SeedSigner: Seeds → Create a seed → Calc 12th/24th word
     - Jade: Recover wallet → Advanced → Calculate

     If the device asks for the final bits, enter your 3 bits. If it lists candidates, pick the one whose Index falls in your range from the table above. Never let it pick at random.
   - **Offline computer.** Run [`src/last_word.py`](src/last_word.py) (see below).
6. **Verify.**
   1. Import all 24 words into the hardware wallet. It accepts only a valid checksum.
   2. Note the wallet fingerprint or xpub.
   3. Wipe the device, restore it from your paper backup, and check that the fingerprint or xpub matches.
7. **Clean up.** Once the backup is verified, destroy the filled-in sheet, because the coin flips are equivalent to the seed. Store the final mnemonic securely, for example stamped into metal.

## `src/last_word.py`

The script uses only the Python 3 standard library. It must be run on an **air-gapped** machine, for example a computer booted from Tails with networking disabled. Never type a real mnemonic on an online computer.

The script reads `english.txt` from the current folder. Copy both files in [`src/`](src/) to the offline machine and run the script inside that folder:

```
cd src
python3 last_word.py
```

[`src/english.txt`](src/english.txt) is an unmodified copy of the official wordlist. You can also download it yourself from bitcoin/bips ([raw file](https://raw.githubusercontent.com/bitcoin/bips/master/bip-0039/english.txt)). The script:

- refuses to run if the SHA-256 of `english.txt` is wrong,
- rejects any word that is not in the wordlist,
- prints the Index of words 1–23, so you can check them against the Index column on your sheet,
- prints word 24, its Index and the 8 checksum bits.

**Test vector** (the BIP39 all-zero entropy vector). Enter `abandon` 23 times, then `000`. The output should be:

```
Word 24: art
Index 24: 102
Checksum bits: 01100110
```

## Verifying the files

| File | SHA-256 |
|---|---|
| [`src/english.txt`](src/english.txt) | `2f5eed53a4727b4bf8880d8f3f199efc90e58503646d9ff8eff3a2ed3b24dbda` |
| [`src/last_word.py`](src/last_word.py) | `6f4758bd604230c3b3904ae1c1da76d4c094dd836c1e57c55baf6166d635db22` |

From the repository root:

```
shasum -a 256 src/english.txt src/last_word.py   # macOS
sha256sum src/english.txt src/last_word.py       # Linux
```

The `english.txt` hash must also match the [official file in bitcoin/bips](https://github.com/bitcoin/bips/blob/master/bip-0039/english.txt). The source code printed on page 2 of the PDFs is the same `src/last_word.py`, and its SHA-256 is printed there too.

The published PDFs were checked as follows:

- The wordlist page was generated directly from `src/english.txt`. That file matches the wordlists bundled with [python-mnemonic](https://github.com/trezor/python-mnemonic) (Trezor) and [bip39](https://github.com/bitcoinjs/bip39) (bitcoinjs).
- Text extracted from the PDFs was compared against `src/english.txt` for all 2048 Index–word pairs.
- The printed source code was compared character by character against `src/last_word.py`.
- `src/last_word.py` was tested against python-mnemonic with 500 random entropies.

## Security notes

- **Coin bias barely matters.** Even a 51/49 coin loses only a tiny fraction of a bit per flip. The real risks are people (skipping flips, inventing values), cameras, and entering the seed on an online device.
- **24 words vs. 12.** The overall security of a secp256k1 wallet is capped at about 128 bits, because Pollard's rho solves ECDLP in about √n steps. In theory, 12 words (128 bits) already reach that level. With hand-made entropy, 24 words leave a wide margin for bias or mistakes.
- **Never fill in the sheet digitally.** Don't type it into a spreadsheet, don't photograph it, and don't use online BIP39 tools.
- **Optional:** add a BIP39 passphrase as a separate secret, so that a stolen paper backup alone cannot spend your funds.

## References

- [BIP39: Mnemonic code for generating deterministic keys](https://github.com/bitcoin/bips/blob/master/bip-0039.mediawiki)
- [BIP39 English wordlist](https://github.com/bitcoin/bips/blob/master/bip-0039/english.txt) ([raw](https://raw.githubusercontent.com/bitcoin/bips/master/bip-0039/english.txt))
- [python-mnemonic](https://github.com/trezor/python-mnemonic): reference implementation by Trezor
- [bip39](https://github.com/bitcoinjs/bip39): JavaScript implementation by bitcoinjs

## Disclaimer

This project is provided as is, without warranty of any kind. You are solely responsible for your keys and funds. Practise the whole process with a throwaway seed first, and test a restore before depositing anything of value.

## License

[MIT](LICENSE).

[`src/english.txt`](src/english.txt) is copied unmodified from [BIP39](https://github.com/bitcoin/bips/blob/master/bip-0039.mediawiki) by Marek Palatinus, Pavol Rusnak, Aaron Voisine and Sean Bowe, which is also published under the MIT license.

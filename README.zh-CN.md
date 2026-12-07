# BIP39 掷硬币证明

[English](README.md) | 中文

一份可打印的 A4 记录表，用你自己掷硬币的结果生成 24 个词的 [BIP39](https://github.com/bitcoin/bips/blob/master/bip-0039.mediawiki) 助记词，不需要信任任何设备的随机数生成器。

除了第 24 个词的 8 位校验位必须交给硬件钱包或离线电脑计算，其余步骤全部用纸笔完成。表里写明了怎么算这 8 位。

## 预览

点击页面即可打开 PDF。

<table>
  <tr>
    <td align="center" width="33%"><a href="sheet/BIP39-Coin-Flip-Sheet-ZH.pdf"><img src="assets/zh-1-sheet.png" width="260" alt="1. 掷硬币记录表"></a></td>
    <td align="center" width="33%"><a href="sheet/BIP39-Coin-Flip-Sheet-ZH.pdf"><img src="assets/zh-2-word24.png" width="260" alt="2. 如何计算第 24 个词"></a></td>
    <td align="center" width="33%"><a href="sheet/BIP39-Coin-Flip-Sheet-ZH.pdf"><img src="assets/zh-3-wordlist.png" width="260" alt="3. BIP39 英文词表"></a></td>
  </tr>
  <tr>
    <td align="center">1. 掷硬币记录表</td>
    <td align="center">2. 如何计算第 24 个词</td>
    <td align="center">3. BIP39 英文词表</td>
  </tr>
</table>

## 文件说明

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

| 文件 | 说明 |
|---|---|
| [`sheet/BIP39-Coin-Flip-Sheet-EN.pdf`](sheet/BIP39-Coin-Flip-Sheet-EN.pdf) | 英文版记录表（3 页，A4） |
| [`sheet/BIP39-Coin-Flip-Sheet-ZH.pdf`](sheet/BIP39-Coin-Flip-Sheet-ZH.pdf) | 简体中文版记录表，内容与英文版相同。词表本身仍是官方 BIP39 英文词表。 |
| [`src/last_word.py`](src/last_word.py) | 离线脚本：根据第 1–23 个词和你掷出的 3 位，计算第 24 个词 |
| [`src/english.txt`](src/english.txt) | 官方 [BIP39 英文词表](https://github.com/bitcoin/bips/blob/master/bip-0039/english.txt)（bitcoin/bips）的原样副本，未做任何修改 |

两个 PDF 都是同样的三页：

1. **掷硬币记录表**：24 行，每行 11 个比特格，表头是位权（1024 … 1），另有 Index 和单词两列。第 24 行只掷前 3 格，其余 8 格标了 **X**，因为那是校验位。
2. **如何计算第 24 个词**：校验位的原理、用硬件钱包或离线电脑计算的分步说明、选择正确候选词的对照表、验证步骤，以及 `last_word.py` 的完整源码。
3. **BIP39 英文词表**：2048 个词排在一页上（16 栏 × 128 个），每个词标注 Index 0–2047，可以单独放在记录表旁边查阅。

## 原理

按照 [BIP39](https://github.com/bitcoin/bips/blob/master/bip-0039.mediawiki) 的定义，24 个词的助记词由 256 位熵加 8 位校验组成，共 264 位，正好是 24 个 11 位的词。

| 部分 | 位数 | 来源 |
|---|---|---|
| 第 1–23 个词 | 23 × 11 = 253 | 每个词掷 11 次硬币 |
| 第 24 个词的前 3 位 | 3 | 掷 3 次硬币 |
| 第 24 个词的后 8 位 | 8 | SHA-256(熵) 的前 8 位，由设备计算 |

**Index 从 0 开始编号。** 一个词的 Index 等于它在 [`src/english.txt`](src/english.txt) 中的行号减 1，所以 `abandon` = 0，`zoo` = 2047。记录表和词表页都用这套编号，查词时不需要再加 1。

**第 24 个词不能随便选。** 8 位校验位取决于全部 256 位熵。第 1–23 个词和你掷出的 3 位一旦确定，合法的第 24 个词就只有一个。3 位共有 8 种取值，所以一共有 8 个合法候选词，每个 Index 范围里正好一个：

| 3 位 | 000 | 001 | 010 | 011 | 100 | 101 | 110 | 111 |
|---|---|---|---|---|---|---|---|---|
| 第 24 个词的 Index | 0–255 | 256–511 | 512–767 | 768–1023 | 1024–1279 | 1280–1535 | 1536–1791 | 1792–2047 |

## 使用步骤

1. **打印**：把 [`sheet/BIP39-Coin-Flip-Sheet-ZH.pdf`](sheet/BIP39-Coin-Flip-Sheet-ZH.pdf) 或 [`sheet/BIP39-Coin-Flip-Sheet-EN.pdf`](sheet/BIP39-Coin-Flip-Sheet-EN.pdf) 用 A4 纸按 100% / 实际大小打印，不要选「适合页面」。
2. **准备一个私密的环境**：手机和智能设备留在房间外，确认房间里没有摄像头。只在单张纸上书写，下面垫硬桌面，避免在下面的纸上留下压痕。
3. **掷硬币**：每一格都真实掷一次，绝不凭感觉填写。全程统一用 0 = 正面、1 = 反面（反过来也可以，但要前后一致）。
4. **换算每一行**：Index = 写了 1 的格子上方位权之和。到第 3 页查这个 Index 对应的词。
5. **得到第 24 个词**：掷出第 24 行的前 3 格，然后用下面任一方法算出这个词：
   - **硬件钱包（推荐）**：用最终要保存这个种子的那台钱包来算，这样不会有额外的设备接触到它。
     - Coldcard：Import Existing → 24 Words
     - SeedSigner：Seeds → Create a seed → Calc 12th/24th word
     - Jade：Recover wallet → Advanced → Calculate

     设备要求输入最后几位时，输入你掷出的 3 位；设备列出候选词时，选 Index 落在你那一段范围里的词（见上表）。不要让设备随机挑选。
   - **离线电脑**：运行 [`src/last_word.py`](src/last_word.py)（见下文）。
6. **验证**：
   1. 把全部 24 个词导入硬件钱包。钱包只接受校验和正确的助记词。
   2. 记下钱包的指纹（fingerprint）或 xpub。
   3. 清空设备，从纸质备份恢复，确认指纹或 xpub 与之前一致。
7. **收尾**：备份验证通过后，销毁填写过的记录表，因为上面的掷币结果就等于你的种子。把最终的助记词妥善保存，例如刻在金属板上。

## `src/last_word.py`

脚本只用 Python 3 标准库，必须在**物理隔离**的电脑上运行，例如用 Tails 启动并关闭网络的电脑。绝不要在联网电脑上输入真实的助记词。

脚本从当前文件夹读取 `english.txt`。把 [`src/`](src/) 里的两个文件一起拷到离线电脑上，在这个文件夹里运行：

```
cd src
python3 last_word.py
```

[`src/english.txt`](src/english.txt) 是官方词表的原样副本，你也可以自己从 bitcoin/bips 下载（[raw 原始文件](https://raw.githubusercontent.com/bitcoin/bips/master/bip-0039/english.txt)）。脚本会：

- 检查 `english.txt` 的 SHA-256，不对就拒绝运行；
- 拒绝任何不在词表中的词；
- 打印第 1–23 个词的 Index，方便和记录表上的 Index 列逐个核对；
- 打印第 24 个词、它的 Index 和 8 位校验位。

**测试向量**（BIP39 全零熵测试向量）：输入 23 个 `abandon`，再输入 `000`，输出应为：

```
Word 24: art
Index 24: 102
Checksum bits: 01100110
```

## 校验文件

| 文件 | SHA-256 |
|---|---|
| [`src/english.txt`](src/english.txt) | `2f5eed53a4727b4bf8880d8f3f199efc90e58503646d9ff8eff3a2ed3b24dbda` |
| [`src/last_word.py`](src/last_word.py) | `6f4758bd604230c3b3904ae1c1da76d4c094dd836c1e57c55baf6166d635db22` |

在仓库根目录运行：

```
shasum -a 256 src/english.txt src/last_word.py   # macOS
sha256sum src/english.txt src/last_word.py       # Linux
```

`english.txt` 的哈希还应与 [bitcoin/bips 中的官方文件](https://github.com/bitcoin/bips/blob/master/bip-0039/english.txt)一致。PDF 第 2 页印的源码就是这份 `src/last_word.py`，页面上也印有它的 SHA-256。

发布的 PDF 经过以下核对：

- 词表页直接由 `src/english.txt` 生成。该文件与 [python-mnemonic](https://github.com/trezor/python-mnemonic)（Trezor）和 [bip39](https://github.com/bitcoinjs/bip39)（bitcoinjs）自带的词表完全一致。
- 从 PDF 中提取的文字与 `src/english.txt` 逐项比对了全部 2048 组 Index–单词。
- 印出的源码与 `src/last_word.py` 逐字符比对。
- `src/last_word.py` 用 500 组随机熵与 python-mnemonic 交叉测试。

## 安全提示

- **硬币的轻微偏差影响极小**：即使是 51/49 的硬币，每次也只损失极少一点熵。真正的风险在于人（漏掷、自己编数字）、摄像头，以及把种子输入联网设备。
- **24 个词还是 12 个词**：secp256k1 钱包的整体安全强度上限约为 128 位，因为 Pollard's rho 算法解椭圆曲线离散对数（ECDLP）大约只需 √n 步。理论上 12 个词（128 位）已经达到这个水平。手工生成的熵难免有偏差或失误，用 24 个词能留出充足余量。
- **绝不以数字形式填写记录表**：不要输入电子表格，不要拍照，也不要使用在线 BIP39 工具。
- **可选**：另设一个 BIP39 passphrase 作为单独的秘密，这样即使纸质备份被盗，单靠它也无法转走资金。

## 参考资料

- [BIP39：用于生成确定性密钥的助记码](https://github.com/bitcoin/bips/blob/master/bip-0039.mediawiki)
- [BIP39 英文词表](https://github.com/bitcoin/bips/blob/master/bip-0039/english.txt)（[raw](https://raw.githubusercontent.com/bitcoin/bips/master/bip-0039/english.txt)）
- [python-mnemonic](https://github.com/trezor/python-mnemonic)：Trezor 的参考实现
- [bip39](https://github.com/bitcoinjs/bip39)：bitcoinjs 的 JavaScript 实现

## 免责声明

本项目按「原样」提供，不附带任何形式的担保。你需要自行对私钥和资金负责。请先用一个废弃的种子完整演练一遍流程，并在存入任何有价值的资产之前测试恢复。

## 许可证

[MIT](LICENSE)。

[`src/english.txt`](src/english.txt) 原样取自 [BIP39](https://github.com/bitcoin/bips/blob/master/bip-0039.mediawiki)（作者 Marek Palatinus、Pavol Rusnak、Aaron Voisine、Sean Bowe），BIP39 同样以 MIT 协议发布。

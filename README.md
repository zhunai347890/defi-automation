# defi-automation

**DeFi strategy automation framework for testnet and owned funds.**

![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg) ![Python](https://img.shields.io/badge/Python-3.10%2B-blue.svg) ![Status](https://img.shields.io/badge/Status-active-green.svg)

> ⚠️ **Safety first / 安全声明**
> Testnet, owned funds or explicitly authorized environments only. Never commit private keys, mnemonics or API keys.
> 仅限测试网、自有资金或获授权环境。绝不提交私钥、助记词或 API Key。不用于攻击、盗取或规避监管。


## Overview
A strategy framework for researching DeFi interactions (swap, provide liquidity, stake) with explicit risk parameters. Transport and signing are intentionally left out: you plug in your own audited adapter.

## Features
- `Strategy` base class with `prepare` / `evaluate` / `report` lifecycle.
- Risk limits: max position percentage, max slippage, cooldown between actions.
- `DRY_RUN` default, full step log.
- Testnet chain id by default (Sepolia, 11155111).
- Position journal in plain CSV.

## Quick start
```bash
git clone https://github.com/zhunai347890/defi-automation.git
cd defi-automation
python src/defi_automation.py --demo
```

## Configuration
| Variable | Default | Meaning |
| --- | --- | --- |
| `RPC_URL` | empty | Your own RPC endpoint |
| `CHAIN_ID` | `11155111` | Testnet default |
| `DRY_RUN` | `true` | No adapter = no transaction |
| `MAX_POSITION_PCT` | `5` | Per-action size cap (percent) |

## Safety
This is a research skeleton, not a trading bot. No private key handling, no profit guarantee. Use only testnets or funds you can afford to lose, and understand every contract you interact with.


## Roadmap
- [ ] Core framework and documentation
- [ ] Community feedback and issue-driven improvements
- [ ] Optional provider adapters (testnet first)

## Contributing
Issues and pull requests are welcome. Keep changes small, documented and testnet-safe.
Read [SECURITY.md](SECURITY.md) before opening a PR.

## License
[MIT](LICENSE) © 2026 Zhunai · Onchain Labs

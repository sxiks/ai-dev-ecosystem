# Requirements

What a machine needs before the setup automation of this project runs (ADR-007). This repository does not record anyone's personal machine, installed software or configuration (ADR-022).

---

## Operating System

| Item | Requirement |
|------|-------------|
| System | Linux (64-bit) |
| Shell | Bash |
| Version control | Git and a GitHub account |
| Operating system packages, dotfiles, desktop and terminal | Outside this project |

## Tools the Setup Expects

| Tool | Used for |
|------|----------|
| Node.js and npm | Platforms and MCP servers distributed through npm |
| Python 3 and pipx | Python tools and checks (ADR-015) |
| Docker | Containerized checks such as ZAP (UTL-031) and the Docker MCP gateway |
| GitHub CLI (`gh`) | Repository and pull request work from the terminal |

Each platform's own requirements are in its file: PLT-001 to PLT-005.

## Reference Machine Profiles

Used by the model files and the usage guide to say what runs where (ADR-006, ADR-020).

| Profile | Hardware | Local models | Hosted models |
|---------|----------|--------------|---------------|
| GPU workstation | About 32 GB RAM; GPU with 8 GB and Vulkan (for example AMD Polaris cards, RX 400/500 series, which ROCm does not support) | Small dense models fully on the GPU. Mixture-of-experts models of about 20B to 30B total failed on the GPU of an AMD Polaris card through Vulkan with Ollama 0.40.21 and run CPU-only (MDL-002, test of 2026-12-07) | Yes |
| Light laptop | About 12 GB RAM; integrated graphics | Small completion models only | Yes, for agent work |

## Before Running the Setup

- Back up the configuration folders of the platforms you already use.
- Keep credentials in environment variables, never in a repository (ADR-011).
- Run the setup on a scratch project first (compatibility protocol: [compatibility-testing.md](./compatibility-testing.md)).

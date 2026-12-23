---
title: Installation
---

# Installation

Install juicer with [Homebrew](https://brew.sh):

```bash
brew tap edadma/tap
brew trust edadma/tap
brew install edadma/tap/juicer
```

Or build it from its source:

```bash
git clone https://github.com/sysl-lang/juicer.git
cd juicer
sysl build .
```

## Requirements

- macOS on Apple silicon, or Linux on x86_64 or arm64
- [sysl](https://sysl.sh) 0.22.0 or later, for building from source
- `sass` and `esbuild`, only for a site that has juicer build its style
  sheets and scripts

# devtool-py-git-secret-precommit — Fast Pre-Commit Git Diff Secret & High-Entropy Key Scanner

> Scans unified git diffs or staged files in milliseconds for private keys, cloud tokens, connection strings with passwords, and high-entropy secrets.

[![License: MIT](https://img.shields.io/badge/License-MIT-blue.svg)](LICENSE)
[![Python 3.9+](https://img.shields.io/badge/Python-3.9%2B-3776AB.svg)](https://www.python.org/)
[![Zero Dependencies](https://img.shields.io/badge/Dependencies-Zero-success.svg)](#)

## Overview | نظرة عامة
**EN:** Scans unified git diffs or staged files in milliseconds for private keys, cloud tokens, connection strings with passwords, and high-entropy secrets.

**AR (حارس ما قبل الرفع لـ Git لمنع تسريب المفاتيح وكلمات المرور):** يفحص تعديلات Git قبل رفعها لمنع تسرب كلمات المرور وروابط قواعد البيانات ومفاتيح السحابة.

## Quick Start | التشغيل السريع
```bash
git clone https://github.com/ElNeMeR70/devtool-py-git-secret-precommit.git
cd devtool-py-git-secret-precommit
git diff --cached | python core.py
```

## Run Unit Tests | تشغيل الاختبارات
```bash
python -m unittest discover -v
```

## Author
**Eng. Mahmoud Bek ElNemer** (`@ElNeMeR70`) — [ElNeMeR Mega Hub](https://elnemer-ai.com/megahub/tool.php?name=devtool-py-git-secret-precommit)

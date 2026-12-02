@echo off
chcp 65001 >nul
cd /d "%~dp0"
echo Cai dat SDK chinh thuc cua Anthropic (Claude Opus 5.5) de dung Web AI nang cao...
python -m pip install --upgrade anthropic
echo Hoan tat! Anh iu co the nhap API Key trong muc Cai dat cua giao dien Web.
pause

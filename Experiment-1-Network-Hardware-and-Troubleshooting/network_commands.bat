@echo off
setlocal

echo EXPERIMENT 1 - NETWORK HARDWARE AND TROUBLESHOOTING
echo.
echo [Basic IP configuration]
ipconfig

echo.
echo [Detailed IP configuration]
ipconfig /all

echo.
echo [MAC addresses]
getmac

echo.
echo [Loopback test]
ping -n 4 127.0.0.1

echo.
set /p GATEWAY=Enter the default gateway shown by ipconfig (for example 192.168.1.1): 
if not "%GATEWAY%"=="" ping -n 4 "%GATEWAY%"

echo.
echo [External IPv4 test]
ping -n 4 8.8.8.8

echo.
echo [DNS test]
nslookup google.com

echo.
echo [Route test]
tracert google.com

echo.
pause

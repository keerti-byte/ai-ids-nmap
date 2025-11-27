# IDS NMAP ATTACK TESTING SCRIPT
param([string]$TargetIP = "127.0.0.1")

Write-Host "Starting NMAP tests..." -ForegroundColor Cyan
Write-Host "Target: $TargetIP" -ForegroundColor Green
Write-Host ""

nmap -sS -p 1-1000 $TargetIP | Out-Null
Write-Host "[1/10] SYN Scan " -ForegroundColor Green

nmap -sA -p 22,80,443 $TargetIP | Out-Null
Write-Host "[2/10] ACK Scan " -ForegroundColor Green

nmap -sF -p 1-500 $TargetIP | Out-Null
Write-Host "[3/10] FIN Scan " -ForegroundColor Green

nmap -sN -p 1-500 $TargetIP | Out-Null
Write-Host "[4/10] NULL Scan " -ForegroundColor Green

nmap -sX -p 1-500 $TargetIP | Out-Null
Write-Host "[5/10] Xmas Scan " -ForegroundColor Green

nmap -sU -p 53,123,161 $TargetIP | Out-Null
Write-Host "[6/10] UDP Scan " -ForegroundColor Green

nmap -sV -p 22,80,443 $TargetIP | Out-Null
Write-Host "[7/10] Version Detection " -ForegroundColor Green

nmap -A -p 22,80,443 $TargetIP | Out-Null
Write-Host "[8/10] Aggressive Scan " -ForegroundColor Green

nmap -T5 -p 1-500 $TargetIP | Out-Null
Write-Host "[9/10] Timing T5 " -ForegroundColor Green

nmap -f -p 22,80,443 $TargetIP | Out-Null
Write-Host "[10/10] Fragmented Scan " -ForegroundColor Green

Write-Host ""
Write-Host "All 10 Nmap attacks completed!" -ForegroundColor Cyan

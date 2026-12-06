<#  Suno Forge launcher (A13). Double-click "Launch Suno Forge.bat" rather than this file.
    Starts, in order: Ollama (allowing Forge's page) -> warms the model -> Forge Audio helper (if installed) -> Forge in Chrome/Edge.
    Switches:  -WhatIf      print what would happen, change nothing
               -NoBrowser   do everything except open Forge
               -Model name  warm a different model this run (default below)          #>
param([switch]$WhatIf,[switch]$NoBrowser,[string]$Model='qwen3.5:9b')

# ---------- settings ----------
$OllamaUrl    = 'http://127.0.0.1:11434'   # not 'localhost': PowerShell tries IPv6 ::1 first and stalls ~2 s
$AudioUrl     = 'http://127.0.0.1:11435'
$KeepAlive    = '30m'          # how long the warmed model stays in VRAM after its last use
$Root         = Split-Path -Parent $MyInvocation.MyCommand.Path
$ForgeHtml    = Join-Path $Root 'suno-forge.html'
$AudioStarter = Join-Path $Root 'forge-audio\Start Forge Audio.bat'
$LogDir       = Join-Path $Root 'logs'
$LogFile      = Join-Path $LogDir 'launch.log'
$ErrorActionPreference = 'Stop'
$script:Failed = $false
$t0 = Get-Date

# ---------- output ----------
New-Item -ItemType Directory -Force -Path $LogDir | Out-Null
function Log([string]$line){ Add-Content -Path $LogFile -Value ("{0:yyyy-MM-dd HH:mm:ss}  {1}" -f (Get-Date),$line) }
function Say([string]$tag,[string]$msg,[string]$fix=''){
  $col=@{OK='Green';START='Cyan';SKIP='DarkGray';WARN='Yellow';FAIL='Red';PLAN='Magenta'}[$tag]
  Write-Host ("  {0,-5} " -f $tag) -ForegroundColor $col -NoNewline; Write-Host $msg
  if($fix){ Write-Host "        -> $fix" -ForegroundColor DarkYellow }
  Log ("{0,-5} {1}{2}" -f $tag,$msg,($(if($fix){"  | fix: $fix"}else{''})))
  if($tag -eq 'FAIL'){ $script:Failed=$true }
}
trap { Say 'FAIL' ("Unexpected error: " + $_.Exception.Message) 'Send logs\launch.log to Claude'; Write-Host ''; exit 1 }
function Act([string]$what,[scriptblock]$do){ if($WhatIf){ Say 'PLAN' "would $what"; return $null } else { & $do } }

# ---------- http helpers (Windows PowerShell 5.1 safe) ----------
function Get-Json([string]$url,[int]$timeoutSec=3){
  try { return Invoke-RestMethod -Uri $url -TimeoutSec $timeoutSec -UseBasicParsing } catch { return $null }
}
function Test-Up([string]$url){ return $null -ne (Get-Json $url 4) }
function Test-OriginAllowed {
  # Forge is opened from a file, so Chrome sends "Origin: null". Ollama answers 403 when that origin isn't allowed.
  try { $null = Invoke-WebRequest -Uri "$OllamaUrl/api/version" -Headers @{Origin='null'} -TimeoutSec 3 -UseBasicParsing; return $true }
  catch { $r=$_.Exception.Response; if($r -and [int]$r.StatusCode -eq 403){ return $false }; return $null }
}
function Wait-Up([string]$url,[int]$seconds){ $end=(Get-Date).AddSeconds($seconds); while((Get-Date) -lt $end){ if(Test-Up $url){ return $true }; Start-Sleep -Milliseconds 500 }; return $false }

# ---------- find things ----------
function Find-Ollama {
  $c=Get-Command ollama.exe -ErrorAction SilentlyContinue; $dir=$null
  if($c){ $dir=Split-Path $c.Source } elseif(Test-Path "$env:LOCALAPPDATA\Programs\Ollama\ollama.exe"){ $dir="$env:LOCALAPPDATA\Programs\Ollama" }
  if(-not $dir){ return $null }
  $tray=Join-Path $dir 'ollama app.exe'
  return [pscustomobject]@{ Cli=(Join-Path $dir 'ollama.exe'); Tray=$(if(Test-Path $tray){$tray}else{$null}) }
}
function Find-Browser {
  $paths=@(
    (Get-ItemProperty 'HKLM:\SOFTWARE\Microsoft\Windows\CurrentVersion\App Paths\chrome.exe' -ErrorAction SilentlyContinue).'(default)',
    (Get-ItemProperty 'HKCU:\SOFTWARE\Microsoft\Windows\CurrentVersion\App Paths\chrome.exe' -ErrorAction SilentlyContinue).'(default)',
    "$env:ProgramFiles\Google\Chrome\Application\chrome.exe","${env:ProgramFiles(x86)}\Google\Chrome\Application\chrome.exe","$env:LOCALAPPDATA\Google\Chrome\Application\chrome.exe",
    (Get-ItemProperty 'HKLM:\SOFTWARE\Microsoft\Windows\CurrentVersion\App Paths\msedge.exe' -ErrorAction SilentlyContinue).'(default)',
    "${env:ProgramFiles(x86)}\Microsoft\Edge\Application\msedge.exe","$env:ProgramFiles\Microsoft\Edge\Application\msedge.exe")
  foreach($p in $paths){ if($p -and (Test-Path $p)){ return $p } }
  return $null
}
function Start-Ollama($o){
  $env:OLLAMA_ORIGINS='*'   # inherited by the tray app and the server it spawns; this run only, Windows settings untouched
  if($o.Tray){ Start-Process -FilePath $o.Tray } else { Start-Process -FilePath $o.Cli -ArgumentList 'serve' -WindowStyle Hidden }
}
function Get-PortOwner([int]$port){
  try{ $c=Get-NetTCPConnection -LocalPort $port -State Listen -ErrorAction Stop | Select-Object -First 1; if($c){ return Get-Process -Id $c.OwningProcess -ErrorAction SilentlyContinue } }catch{}
  return $null
}
function Stop-Ollama {
  Get-Process -Name 'ollama app','ollama' -ErrorAction SilentlyContinue | Stop-Process -Force -ErrorAction SilentlyContinue
  $end=(Get-Date).AddSeconds(10); while((Get-Date) -lt $end -and (Get-PortOwner 11434)){ Start-Sleep -Milliseconds 300 }
}

Write-Host ''; Write-Host '  SUNO FORGE' -ForegroundColor White -NoNewline; Write-Host ("  launcher" + $(if($WhatIf){'  (dry run: nothing will change)'}else{''})) -ForegroundColor DarkGray; Write-Host ''
Log ('---- launch' + $(if($WhatIf){' (WhatIf)'}else{''}))

# ---------- 1 - Forge file ----------
if(Test-Path $ForgeHtml){ Say 'OK' 'Forge found' } else { Say 'FAIL' "suno-forge.html is missing from $Root" 'Put this launcher in the SUNO MASTER folder next to suno-forge.html' }

# ---------- 2 - Ollama ----------
$o=Find-Ollama
if(-not $o){ Say 'FAIL' 'Ollama is not installed' 'Install it from https://ollama.com/download, then run this again' }
else{
  if(Test-Up "$OllamaUrl/api/version"){
    $allowed=Test-OriginAllowed
    if($allowed -eq $false){
      Say 'WARN' 'Ollama is running but blocks Forge (OLLAMA_ORIGINS not set)'
      Act 'restart Ollama so it allows Forge' { Say 'START' 'Restarting Ollama so it allows Forge...'; Stop-Ollama; Start-Ollama $o } | Out-Null
      if(-not $WhatIf){
        if((Wait-Up "$OllamaUrl/api/version" 25) -and (Test-OriginAllowed)){ Say 'OK' 'Ollama restarted and allows Forge' }
        else{ Say 'FAIL' 'Ollama did not come back allowing Forge' 'Quit Ollama from the tray, run:  setx OLLAMA_ORIGINS "*"  then start Ollama and this launcher again' }
      }
    } elseif($allowed){ Say 'OK' 'Ollama is running and allows Forge' }
    else{ Say 'WARN' 'Ollama is running, but the Forge-access check could not be read' 'If Forge says "blocked by Ollama", run this launcher again' }
  } else {
    $owner=Get-PortOwner 11434
    if($owner -and $owner.ProcessName -notmatch '^ollama'){ Say 'FAIL' "Port 11434 is taken by $($owner.ProcessName) (PID $($owner.Id)), so Ollama can't start" "Close $($owner.ProcessName), then run this again" }
    elseif($owner){ Say 'WARN' "Ollama is holding port 11434 but not answering (PID $($owner.Id))"; Act 'restart the stuck Ollama' { Say 'START' 'Restarting Ollama...'; Stop-Ollama; Start-Ollama $o } | Out-Null }
    else{ Act 'start Ollama (allowing Forge)' { Say 'START' 'Starting Ollama...'; Start-Ollama $o } | Out-Null }
    if(-not $WhatIf -and -not $script:Failed){
      if(Wait-Up "$OllamaUrl/api/version" 30){ if(Test-OriginAllowed){ Say 'OK' 'Ollama started and allows Forge' } else { Say 'FAIL' 'Ollama started but still blocks Forge' 'Run:  setx OLLAMA_ORIGINS "*"  then quit Ollama from the tray and run this again' } }
      else{ Say 'FAIL' 'Ollama did not start within 30 s' "See $env:LOCALAPPDATA\Ollama\server.log and app.log" }
    }
  }
}

# ---------- 3 - warm the model ----------
if(-not $script:Failed -and $o){
  $tags=Get-Json "$OllamaUrl/api/tags" 5
  $names=@(); if($tags){ $names=@($tags.models | ForEach-Object { $_.name }) }
  $want=$Model.ToLower(); $alt=$want -replace '^(.*)-(\d+(\.\d+)?b)$','$1:$2'   # accepts "qwen3.5-4b" as "qwen3.5:4b"
  $hit=$names | Where-Object { $n=$_.ToLower(); $n -eq $want -or $n -eq $alt -or $n -eq "${alt}:latest" -or $n.StartsWith("$alt-") } | Select-Object -First 1
  if($WhatIf -and -not $tags){ Say 'PLAN' "would warm $Model (Ollama not reachable in dry run)" }
  elseif(-not $hit){ Say 'WARN' "Model $Model is not installed (Forge still opens; pick another model there)" "ollama pull $alt" }
  else{
    $ps=Get-Json "$OllamaUrl/api/ps" 3
    if($ps -and ($ps.models | Where-Object { $_.name -eq $hit })){ Say 'OK' "$hit is already loaded" }
    else{
      Act "load $hit into the GPU (keep $KeepAlive)" {
        Say 'START' "Loading $hit..."
        try{ $body=@{model=$hit;keep_alive=$KeepAlive} | ConvertTo-Json -Compress
             $sw=[Diagnostics.Stopwatch]::StartNew(); $null=Invoke-RestMethod -Uri "$OllamaUrl/api/generate" -Method Post -Body $body -ContentType 'application/json' -TimeoutSec 180 -UseBasicParsing
             $p=(Get-Json "$OllamaUrl/api/ps" 3).models | Where-Object { $_.name -eq $hit } | Select-Object -First 1
             $where=if($p -and $p.size -gt 0){ '{0:P0} on GPU' -f ([double]$p.size_vram/[double]$p.size) }else{'loaded'}
             Say 'OK' ("$hit ready in {0:N1} s ($where)" -f $sw.Elapsed.TotalSeconds) }
        catch{ Say 'WARN' "Couldn't load $hit ($($_.Exception.Message))" 'Forge still opens; it loads the model on first use' }
      } | Out-Null
    }
  }
}

# ---------- 4 - Forge Audio helper (A12 M2+) ----------
if(-not (Test-Path $AudioStarter)){ Say 'SKIP' 'Forge Audio helper not installed yet (stems and lyrics arrive in A12 M2)' }
elseif(Test-Up "$AudioUrl/health"){ Say 'OK' 'Forge Audio helper is running' }
else{
  Act 'start the Forge Audio helper' { Say 'START' 'Starting Forge Audio...'; Start-Process -FilePath $AudioStarter -WorkingDirectory (Split-Path $AudioStarter) -WindowStyle Minimized } | Out-Null
  if(-not $WhatIf){ if(Wait-Up "$AudioUrl/health" 60){ Say 'OK' 'Forge Audio helper is running' } else { Say 'WARN' 'Forge Audio helper did not answer within 60 s' "See $Root\forge-audio\logs" } }
}

# ---------- 5 - desktop shortcut ----------
$lnk=Join-Path ([Environment]::GetFolderPath('Desktop')) 'Suno Forge.lnk'
$bat=Join-Path $Root 'Launch Suno Forge.bat'
$browser=Find-Browser
if(-not (Test-Path $lnk) -and (Test-Path $bat)){
  Act 'create the "Suno Forge" desktop shortcut' {
    try{ $s=(New-Object -ComObject WScript.Shell).CreateShortcut($lnk); $s.TargetPath=$bat; $s.WorkingDirectory=$Root; $s.WindowStyle=1
         if($browser){ $s.IconLocation="$browser,0" }; $s.Description='Start Ollama, the model and Suno Forge'; $s.Save(); Say 'OK' 'Desktop shortcut "Suno Forge" created' }
    catch{ Say 'WARN' "Couldn't create the desktop shortcut ($($_.Exception.Message))" }
  } | Out-Null
}

# ---------- 6 - open Forge ----------
if($NoBrowser){ Say 'SKIP' 'Not opening Forge (-NoBrowser)' }
elseif(Test-Path $ForgeHtml){
  if(-not $browser){ Say 'FAIL' 'Chrome or Edge not found' 'Install Chrome; Forge needs a Chromium browser' }
  else{
    $uri=([Uri]$ForgeHtml).AbsoluteUri
    Act "open Forge in $(Split-Path $browser -Leaf)" { Start-Process -FilePath $browser -ArgumentList "`"$uri`""; Say 'OK' ("Forge opened in " + $(if($browser -match 'msedge'){'Edge'}else{'Chrome'})) } | Out-Null
  }
}

# ---------- done ----------
$secs=((Get-Date)-$t0).TotalSeconds
Write-Host ''
if($script:Failed){ Write-Host ("  Something needs fixing (see -> lines above). Log: $LogFile") -ForegroundColor Red; Log ("---- FAILED after {0:N1} s" -f $secs); exit 1 }
Write-Host ("  Ready in {0:N1} s." -f $secs) -ForegroundColor Green; Log ("---- ready in {0:N1} s" -f $secs)
if(-not $WhatIf){ Start-Sleep -Seconds 3 }
exit 0

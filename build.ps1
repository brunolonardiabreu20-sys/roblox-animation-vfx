# Rebuild the standalone place using PowerShell 7. Run from any directory.
$ErrorActionPreference = 'Stop'
$root = $PSScriptRoot
$count = 0
function New-ScriptItem($File, $Kind) {
    $source = [IO.File]::ReadAllText($File.FullName).Replace("`r`n","`n")
    $name = $File.Name.Split('.')[0]
    $value = [Security.SecurityElement]::Escape($source)
    return "<Item class='$Kind' referent='$name'><Properties><string name='Name'>$name</string><ProtectedString name='Source'>$value</ProtectedString></Properties></Item>"
}
$modules = @()
$clients = @()
$servers = @()
foreach ($file in Get-ChildItem -LiteralPath (Join-Path $root src) -Filter '*.luau' | Sort-Object Name) {
    if ($file.Name -like '*.client.luau') { $clients += New-ScriptItem $file LocalScript }
    elseif ($file.Name -like '*.server.luau') { $servers += New-ScriptItem $file Script }
    else { $modules += New-ScriptItem $file ModuleScript }
    $count++
}
$preview = ''
if (Test-Path -LiteralPath (Join-Path $root 'Tidepool.rbxmx')) {
    $preview = ([xml][IO.File]::ReadAllText((Join-Path $root 'Tidepool.rbxmx'))).roblox.Item.OuterXml
}
$xml = @"
<roblox version="4">
<External>null</External><External>nil</External>
<Item class="Workspace" referent="World"><Properties><string name="Name">Workspace</string></Properties>$preview</Item>
<Item class="ReplicatedStorage" referent="Shared"><Properties><string name="Name">ReplicatedStorage</string></Properties>$modules</Item>
<Item class="ServerScriptService" referent="Server"><Properties><string name="Name">ServerScriptService</string></Properties>$servers</Item>
<Item class="StarterPlayer" referent="Player"><Properties><string name="Name">StarterPlayer</string></Properties>
<Item class="StarterPlayerScripts" referent="Client"><Properties><string name="Name">StarterPlayerScripts</string></Properties>$clients</Item>
</Item>
</roblox>
"@
$check = [xml]$xml
if ($check.SelectNodes('//ProtectedString').Count -ne $count -or $count -lt 3) { throw 'Incomplete build' }
[IO.File]::WriteAllText((Join-Path $root 'MotionLab.rbxlx'), $xml + [char]10, [Text.UTF8Encoding]::new($false))
Write-Output "Packed $count scripts in MotionLab.rbxlx"

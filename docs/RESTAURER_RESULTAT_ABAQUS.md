# Restaurer le résultat Abaqus volumineux

Les fichiers CAE et ODB des deux dossiers de simulation sont stockés avec Git LFS. Après avoir récupéré la branche, lancez dans le dossier du dépôt.

```powershell
git lfs install
git lfs pull
```

Le résultat M357_Grille_Validee.odb est fourni sous forme d’une archive ZIP sans perte en 3 parties. Les commandes ci-dessous reconstituent le fichier dans son dossier d’origine et vérifient son empreinte SHA-256. Elles utilisent Python 3 sur Windows.

```powershell
$dir = (Resolve-Path -LiteralPath '.\abaqus\V2_Structure_Renforcee_Grille_130mm').Path
$odb = Join-Path $dir 'M357_Grille_Validee.odb'
if (Test-Path -LiteralPath $odb) { throw "Le résultat ODB existe déjà." }
$parts = @(Get-ChildItem -LiteralPath $dir -File -Filter 'M357_Grille_Validee.odb.zip.part-*' | Sort-Object Name)
if ($parts.Count -ne 3) { throw "Téléchargez les 3 parties avec git lfs pull." }
$zip = Join-Path $env:TEMP ("M357_" + [guid]::NewGuid() + ".zip")
$out = [IO.File]::Open($zip, [IO.FileMode]::CreateNew)
try {
    foreach ($part in $parts) {
        $inputFile = [IO.File]::OpenRead($part.FullName)
        try { $inputFile.CopyTo($out) } finally { $inputFile.Dispose() }
    }
} finally { $out.Dispose() }
if ((Get-FileHash -LiteralPath $zip).Hash -ne '001dc449ce79f6fcc68622777dc79dcd5c5e0ca3441adc6df3f1fee6980f055a') { throw "L'archive est incomplète." }
py -3 -m zipfile -e $zip $dir
if ($LASTEXITCODE -ne 0) { throw "L'extraction a échoué." }
if ((Get-FileHash -LiteralPath $odb).Hash -ne 'f69b26b1dc0b14b0eed9d2163dae0566dc165c6c182ee4c4b05f0e144c1ef93d') { throw "L'empreinte du résultat ODB diffère." }
Remove-Item -LiteralPath $zip
```

Ouvrez ensuite M357_Grille_Validee.odb dans Abaqus/Viewer.

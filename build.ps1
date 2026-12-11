#Requires -Version 7.4

# Build project
$libPath = ".\src\bonsai-onix1\"
dotnet build $libPath --configuration Release

# Export workflow vectors with the docs' own Bonsai environment, which also has the packages that
# only the example workflows need, such as Bonsai.Scripting.IronPython
$libPath = Join-Path $libPath "artifacts\bin\OpenEphys.Onix1.Design\release"
.\docfx-tools\scripts\Export-Image.ps1 -bootstrapperPath .\.bonsai\Bonsai.exe $libPath

# Surface inherited Bonsai.IO.FileSink properties on FileSink-derived operators
$externalTypes = 'Bonsai.IO.FileSink', 'Bonsai.IO.PathSuffix'
.\include-external-api.ps1 -Package Bonsai.System
dotnet docfx metadata
.\include-external-api.ps1 -Types $externalTypes

# Name the library version the docs are built from in the announcement banner. The
# version suffix is set per build (dev0 locally), so only the prefix is used.
$props = [xml](Get-Content .\src\bonsai-onix1\Directory.Build.props)
$onix1Version = @($props.Project.PropertyGroup.VersionPrefix | Where-Object { $_ })[0]

dotnet docfx build @args --metadata "_onix1Version=v$onix1Version"

# External-type YAMLs exist only as data sources for the template extension;
# their generated HTML pages should not appear on our site.
.\include-external-api.ps1 -RemoveHtml -Types $externalTypes

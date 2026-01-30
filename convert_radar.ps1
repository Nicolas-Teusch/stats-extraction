


$inputFilePath = "./radar/1744886460.json"
$lines = 1000000
$convertedFilePath = "./file_0001_${lines}_lines_converted.json"
$content = Get-Content -Head $lines -Path $inputFilePath

new-item -type File -Name $convertedFilePath -Force
$fs = New-Object IO.FileStream $convertedFilePath ,'Append','Write','Read'
$sw = New-Object System.IO.StreamWriter($fs)

$sw.WriteLine("[")
$i = 1
foreach ($line in $content) {
    if($i -lt $content.count) {
        $sw.WriteLine($line + ",")
    } else {
        $sw.WriteLine($line)
    }
    $i++
}
$sw.WriteLine("]")

$sw.Dispose()
$fs.Dispose()

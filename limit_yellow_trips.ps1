


$inputFilePath = "./yellow_trip_json/yellow_tripdata_2025-01.json"
$lines = 100
$convertedFilePath = "./yellow_trip_json/yellow_tripdata_2025-01_${lines}.json"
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

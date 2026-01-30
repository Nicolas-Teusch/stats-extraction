import json, os
from pathlib import Path
from tabulate import tabulate
import csv


INPUT_FOLDER = "stats/in/"
STATS_OUTPUT_FOLDER = "stats/out/"
TABLE_OUTPUT_FOLDER = "stats/tables/"
CSV_OUTPUT_FOLDER = "stats/csv/"


def get_input_file_path(filename: str) -> Path:
    return Path(INPUT_FOLDER + filename)

def get_statistics_output_file_path(file: Path) -> Path:
    return Path(STATS_OUTPUT_FOLDER + file.name)

def get_table_output_file_path(file: Path) -> Path:
    filename = file.name.removesuffix(".json")  + ".txt"
    return Path(TABLE_OUTPUT_FOLDER + filename)

def get_csv_output_file_path(file: Path) -> Path:
    filename = file.name.removesuffix(".json")  + ".csv"
    return Path(CSV_OUTPUT_FOLDER + filename)




def convert(file: Path):
    formats = {}

    with open(file) as fp:
        data = json.load(fp)

        for format in data["formats"]:
            formats[format["format"] + "-" + format["compression"]] = format["statistics"]

    return formats


def write_stats_to_file(input_file_path: Path, formats: dict):
    output_filepath = get_statistics_output_file_path(input_file_path)
    with open(output_filepath, "w+") as fp:
        json.dump(formats, fp)



def format_median_value(stat):
    return fmt(stat["median"])
    

def fmt(value):
    return "{:.3f}".format(value)

def detect_unit(value: int) -> tuple[float, str]: 
    units = [
        [3, "KB"],
        [6, "MB"],
        [9, "GB"],
    ]

    for unit in units:
        converted = value / pow(10, unit[0]) 
        if(converted < 1000):
            return (converted, unit[1])

    raise ValueError("Unit not Found!")


def write_as_csv(input_file_path: Path, headers: list[str], table: list[list[str]]):
    output_file_path = get_csv_output_file_path(input_file_path)
    with open(output_file_path, "w+") as fp:
        fp.write(",".join(headers) + "\n")
        fp.writelines([",".join(d) + "\n" for d in table])


def transform_to_table_data(formats: dict):
    headers = ["Format", "Dateigr.", "(W) WC", "(W) WC SIG", "(W) CPU Times", "(W) CPU Times SIG", "(W) USS", "(W) USS SIG", "(W) RSS", "(W) RSS SIG", "(R) WC", "(R) WC SIG", "(R) CPU Times", "(R) CPU Times SIG", "(R) USS", "(R) USS SIG", "(R) RSS", "(R) RSS SIG"] 
    table = []

    for format_name, format_statistics in formats.items():
        format_data = []
        format_data.append(format_name)
        [filesize, unit] = detect_unit(format_statistics["fileSizeInBytes"]["median"])
        format_data.append(fmt(filesize) + " " + unit)

        #write

        # runtime wc + cpu times write
        runtime_write_wc = format_median_value(format_statistics["runtimeWrite"])
        format_data.append(runtime_write_wc)
        runtime_write_wc_sigma = fmt((format_statistics["runtimeWrite"]["standardDeviation"]))
        format_data.append(runtime_write_wc_sigma)
        
        runtime_write_cpu_times = format_median_value(format_statistics["cpuTimesWrite"])
        format_data.append(runtime_write_cpu_times)
        runtime_write_cpu_times_sigma = fmt(format_statistics["cpuTimesWrite"]["standardDeviation"])
        format_data.append(runtime_write_cpu_times_sigma)

        # uss / rss write
        [uss_write, unit_uss_write] = detect_unit(format_statistics["maxUSSWrite"]["median"])
        format_data.append(fmt(uss_write) + " " + unit_uss_write)
        [uss_write_sigma, unit_uss_write_sigma] = detect_unit(format_statistics["maxUSSWrite"]["standardDeviation"])
        format_data.append(fmt(uss_write_sigma) + " " + unit_uss_write_sigma)
  
        [rss_write, unit_rss_write] = detect_unit(format_statistics["maxRSSWrite"]["median"])
        format_data.append(fmt(rss_write) + " " + unit_rss_write)
        [rss_write_sig, unit_rss_write_sig] = detect_unit(format_statistics["maxRSSWrite"]["standardDeviation"])
        format_data.append(fmt(rss_write_sig) + " " + unit_rss_write_sig)



        # runtime wc + cpu times read
        runtime_read_wc = format_median_value(format_statistics["runtimeRead"])
        format_data.append(runtime_read_wc)
        runtime_read_wc_sig = fmt(format_statistics["runtimeRead"]["standardDeviation"])
        format_data.append(runtime_read_wc_sig)

        runtime_read_cpu_times = format_median_value(format_statistics["cpuTimesRead"])
        format_data.append(runtime_read_cpu_times)
        runtime_read_cpu_times_sig = fmt(format_statistics["cpuTimesRead"]["standardDeviation"])
        format_data.append(runtime_read_cpu_times_sig)

        # uss / rss read
        [uss_read, unit_uss_read] = detect_unit(format_statistics["maxUSSRead"]["median"])
        format_data.append(fmt(uss_read) + " " + unit_uss_read)
        [uss_read_sig, unit_uss_read_sig] = detect_unit(format_statistics["maxUSSRead"]["standardDeviation"])
        format_data.append(fmt(uss_read_sig) + " " + unit_uss_read_sig)

        [rss_read, unit_rss_read] = detect_unit(format_statistics["maxRSSRead"]["median"])
        format_data.append(fmt(rss_read) + " " + unit_rss_read)
        [rss_read_sig, unit_rss_read_sig] = detect_unit(format_statistics["maxRSSRead"]["standardDeviation"])
        format_data.append(fmt(rss_read_sig) + " " + unit_rss_read_sig)
   



        table.append(format_data)
   
    return (table, headers)


def create_latex_table(table, headers):
    return tabulate(table, headers, tablefmt="latex")

def write_latex_table_to_file(input_file_path: Path, table):
    output_filepath = get_table_output_file_path(input_file_path)
    with open(output_filepath, "w+") as fp:
        fp.writelines(table)



files = os.listdir(INPUT_FOLDER)


for file in files:
    file_path = get_input_file_path(file)
    formats = convert(file_path)
    #write_stats_to_file(file_path, formats)
    [table, headers] = transform_to_table_data(formats)
    # latex_table = create_latex_table(table, headers)
    write_as_csv(file_path, headers, table)
    # write_latex_table_to_file(file_path, latex_table)
from typing import Protocol
from data_processor import (
    NumericProcessor,
    TextProcessor,
    LogProcessor
)
import data_stream

class ExportPlugin(Protocol):
    def process_output(self, data: list[tuple[int, str]]) -> None:
        ...


class CSVPlugin():
    def process_output(self, data: list[tuple[int, str]]) -> None:
        print("CSV Output:")
        format_data = ''
        for i, j in data:
            if i == 0:
                format_data += j
                continue
            format_data += ',' + j
        print(format_data)


class JSONPlugin():
    def process_output(self, data: list[tuple[int, str]]) -> None:
        print("JSON Output:")
        formated_data = {f"item_{i}": j for i, j in data}
        print(formated_data)


def main():
    print("=== Code Nexus - Data Pipeline ===\n")
    print("Initialize Data Stream...")
    dt_stream = data_stream.DataStream()
    num_processor = NumericProcessor()
    log_processor = LogProcessor()
    txt_processor = TextProcessor()
    json_plugin = JSONPlugin()
    csv_plugin = CSVPlugin()
    dt_stream.print_processors_stats()
    print("\nRegistering Processors\n")
    dt_stream.register_processor(num_processor)
    dt_stream.register_processor(txt_processor)
    dt_stream.register_processor(log_processor)
    batch =  [
        'Hello world', 
        [3.14, -1, 2.71], 
        [
            {
                'log_level': 'WARNING', 
                'log_message': 'Telnet access! Use ssh instead'
            }, 
            {
                'log_level': 'INFO',
                'log_message': 'User wil isconnected'
            }
        ],
        42, 
        ['Hi', 'five']
    ]
    print(f"Sending first batch of data on stream: {batch}\n")
    dt_stream.process_stream(batch)
    print("Send 3 processed data from each processor to a CSV plugin:\n")
    dt_stream.output_pipeline(3, csv_plugin)
    print()
    dt_stream.print_processors_stats()
    print()
    batch =  [
        21,
        ['I Hata AI','LLMs are terrible', 'Stay healthy'],
        [
            {
                'log_level': 'ERROR', 
                'log_message': '500 server crash'
            }, 
            {
                'log_level': 'NOTICE',
                'log_message': 'Certificate expires in 10 days'
            }
        ],
        [32, 42, 64, 84, 128, 168],
        'World hello'
    ]
    print(f"Send another batch of data: {batch}\n")
    dt_stream.process_stream(batch)
    dt_stream.print_processors_stats()
    print()
    print('Send 5 processed data from each processor to a JSON plugin')
    dt_stream.output_pipeline(5, json_plugin)
    print()
    dt_stream.print_processors_stats()


if __name__ == "__main__":
    main()
from data_processor import DataProcessor, NumericProcessor
from data_processor import LogProcessor, TextProcessor
from typing import Any

from data_pipeline import ExportPlugin


class DataStream():
    def __init__(self):
        self.procs: list[DataProcessor] = []

    def register_processor(self, proc: DataProcessor):
        self.procs.append(proc)

    def print_error(self, data):
        print(f"DataStream error - Can't process element in stream: {data}")

    def process_stream(self, stream: list[Any]) -> None:
        for s in stream:
            if not any([p.validate(s) for p in self.procs]):
                self.print_error(s)
                continue
            for p in self.procs:
                if p.validate(s):
                    p.ingest(s)

    def print_processors_stats(self):
        print("== DataStream statics ==")
        if not self.procs:
            print("No processor found, no data")

        for p in self.procs:
            name = type(p).__name__.replace("Processor", " Processor")
            print(f"{name}: total {p.count} items processed, remaing " \
                  f"{len(p.data)} on processor")

    def output_pipeline(self, nb: int, plugin: ExportPlugin) -> None:
        for processor in self.procs:
            if processor.data:
                n = nb if len(processor.data) >= nb else len(processor.data)
                data = [processor.output() for _ in range(n)]
                plugin.process_output(data)


def main():
    print("=== Code Nexus - Data Stream ===\n")
    print("Initialize Data Stream...")
    dtStream = DataStream()
    numProcessor = NumericProcessor()
    logProcessor = LogProcessor()
    txtProcessor = TextProcessor()
    dtStream.print_processors_stats()
    print("\nRegistering Numeric Processor\n")
    dtStream.register_processor(numProcessor)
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
    print(f"Sending first batch of data on stream: {batch}")
    dtStream.process_stream(batch)
    dtStream.print_processors_stats()
    print("\nRegistering other data processors\n")
    dtStream.register_processor(txtProcessor)
    dtStream.register_processor(logProcessor)
    print("Send the same batch again")
    dtStream.process_stream(batch)
    dtStream.print_processors_stats()
    print("\nConsume some elements from the data processors: Numeric 3 " \
          "Text: 2, Log 1")
    numProcessor.output()
    numProcessor.output()
    numProcessor.output()
    txtProcessor.output()
    txtProcessor.output()
    logProcessor.output()
    dtStream.print_processors_stats()


if __name__ == "__main__":
    main()

from typing import Protocol
from data_processor import (
    NumericProcessor,
    TextProcessor,
    LogProcessor
)
from data_stream import DataStream as BaseDataStream

class ExportPlugin(Protocol):
    def process_output(self, data: list[tuple[int, str]]) -> None:
        ...


class DataStream(BaseDataStream):
    def output_pipelone(self, nb: int, plugin: ExportPlugin) -> None:
        for processor in self.procs:
            for _ in range(nb):
                plugin.process_output(processor.output())


class CSVPlugin():
    def process_output(self, data: list[tuple[int, str]]) -> None:
        print("CSV Output:")
        print([d + ',' for d in data])
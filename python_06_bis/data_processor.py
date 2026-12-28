from abc import ABC, abstractmethod
from typing import Any


class DataProcessor(ABC):
    def __init__(self):
        self.data = []
        self.count = 0

    @abstractmethod
    def validate(self, data: Any) -> bool:
        ...

    @abstractmethod
    def ingest(self, data: Any) -> None:
        ...

    def output(self) -> tuple[int, str]:
        if self.count == 0:
            return (-1, "")
        return self.data.pop(0)


class NumericProcessor(DataProcessor):
    def validate(self, data):
        if isinstance(data, (int, float)):
            return True
        elif isinstance(data, list):
            if any([not isinstance(d, (int, float)) for d in data]):
                return False
            return True
        else:
            return False

    def ingest(self, data):
        if (not self.validate(data)):
            raise Exception(f'Improper numeric data: {data}')
        if isinstance(data, list):
            for i in data:
                self.data.append((self.count, str(i)))
                self.count += 1
        else:
            self.data.append((self.count, str(data)))
            self.count += 1


class TextProcessor(DataProcessor):
    def validate(self, data):
        if isinstance(data, str):
            return True
        elif isinstance(data, list):
            if any([not isinstance(d, str) for d in data]):
                return False
            return True
        else:
            return False

    def ingest(self, data):
        if not self.validate(data):
            raise Exception(f'Improper Text data: {data}')
        if isinstance(data, list):
            for d in data:
                self.data.append((self.count, d))
                self.count += 1
            return
        self.data.append((self.count, data))
        self.count += 1


class LogProcessor(DataProcessor):
    def validate(self, data):
        if isinstance(data, list):
            for i in data:
                if isinstance(i, dict):
                    if (any([not isinstance(k, str) for k in i.keys()])
                            or any([not isinstance(v, str)
                                    for v in i.values()])):
                        return False
                else:
                    return False
            return True
        elif isinstance(data, dict):
            if (any([not isinstance(k, str) for k in data.keys()])
                    or any([not isinstance(v, str)
                            for v in data.values()])):
                return False
            else:
                return True

    def extract_str(self, d: dict) -> str:
        key = d["log_level"]
        value = d["log_message"]
        return f"{key}: {value}"

    def ingest(self, data: dict):
        if not self.validate(data):
            raise Exception(f'Invalid input for this Processor: {data}')
        if isinstance(data, list):
            for d in data:
                self.data.append((self.count, self.extract_str(d)))
                self.count += 1
            return
        self.data.append((self.count, self.extract_str(data)))
        self.count += 1


def test_processor(name: str, dataProcessor: DataProcessor, input_errors: list,
                   input_correct: list, input_without_validation, type,
                   count_extract: int) -> None:
    print(f"Testing {name}...")
    for i in input_errors:
        print(f"    Trying to validate input {i}: {dataProcessor.validate(i)}")
    try:
        dataProcessor.ingest(input_without_validation)
    except Exception as ex:
        print(f'    Got exception: {ex}')
    print(f"    Processing data: {input_correct}")
    dataProcessor.ingest(input_correct)
    print(f"    Extrating {count_extract} values...")
    for i in range(count_extract):
        print(f"    {type} value {i}: {dataProcessor.output()[1]}")


def main():
    print("=== Code Nexus - DataProcessor ===\n")
    numProcessor = NumericProcessor()
    txtProcessor = TextProcessor()
    logProcessor = LogProcessor()
    data_num = [1, 2, 3, 4, 5]
    data_txt = ["Hello", "World"]
    data_log = [{'log_level': 'NOTICE', 'log_message': 'Connection to server'},
                {'log_level': 'ERROR', 'log_message': 'Unauthorized access!!'}]
    test_processor("Numeric Processor", numProcessor, [42, 'Hello'], data_num,
                   'foo', "Numeric", 3)
    print()
    test_processor("Text Processor", txtProcessor, [42], data_txt, 3, "Text",
                   1)
    print()
    test_processor("Log Processor", logProcessor, [2, 'Hello'], data_log, 'Hi',
                   "Log entry", 2)


if __name__ == "__main__":
    main()

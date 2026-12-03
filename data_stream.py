from typing import Any

from data_processor import (DataProcessor, LogProcessor, NumericProcessor,
                            TextProcessor)


class DataStream:
    def __init__(self) -> None:
        self._procs: list[DataProcessor] = []

    def register_processor(self, proc: DataProcessor) -> None:
        self._procs.append(proc)

    def process_stream(self, stream: list[Any]) -> None:
        for element in stream:
            for proc in self._procs:
                if proc.validate(element):
                    proc.ingest(element)
                    break
            else:
                print("DataStream error - Can't process element in "
                      f"stream: {element}")

    def print_processors_stats(self) -> None:
        print("== DataStream statistics ==")
        if not self._procs:
            print("No processor found, no data")
        for p in self._procs:
            print(f"{p.name}: total {p.total} items processed, "
                  f"remaining {p.remaining} on processor")


def main() -> None:
    print("=== Code Nexus - Data Stream ===\n")
    print("Initialize Data Stream...")
    stream = DataStream()
    stream.print_processors_stats()

    num, text, log = NumericProcessor(), TextProcessor(), LogProcessor()
    print("\nRegistering Numeric Processor")
    stream.register_processor(num)
    batch: list[Any] = [
        "Hello world", [3.14, -1, 2.71],
        [{"log_level": "WARNING", "log_message": "Telnet access!"},
         {"log_level": "INFO", "log_message": "User wil is connected"}],
        42, ["Hi", "five"]]
    print(f"\nSend first batch of data on stream: {batch}")
    stream.process_stream(batch)
    stream.print_processors_stats()

    print("\nRegistering other data processors")
    stream.register_processor(text)
    stream.register_processor(log)
    print("Send the same batch again")
    stream.process_stream(batch)
    stream.print_processors_stats()

    print("\nConsume some elements from the data processors: "
          "Numeric 3, Text 2, Log 1")
    for proc, n in ((num, 3), (text, 2), (log, 1)):
        for _ in range(n):
            proc.output()
    stream.print_processors_stats()


if __name__ == "__main__":
    main()
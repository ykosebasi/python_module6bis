from typing import Any, Protocol

from data_processor import LogProcessor, NumericProcessor, TextProcessor
from data_stream import DataStream as BaseStream



class ExportPlugin(Protocol):
    def process_output(self, data: list[tuple[int, str]]) -> None:
        ...


class DataStream(BaseStream):
    def output_pipeline(self, nb: int, plugin: ExportPlugin) -> None:
        for processor in self._procs:
            count = min(max(nb, 0), processor.remaining)

            if count > 0:
                data = []

                for _ in range(count):
                    data.append(processor.output())
                plugin.process_output(data)


class CsvExport:
    @staticmethod
    def _cell(value: str) -> str:
        if any(char in value for char in ',"\n\r'):
            return '"' + value.replace('"', '""') + '"'
        return value

    def process_output(self, data: list[tuple[int, str]]) -> None:
        print("CSV Output:")
        values = [self._cell(value) for _, value in data]
        print(",".join(values))


class JsonExport:
    @staticmethod
    def _escape(value: str) -> str:
        value = value.replace("\\", "\\\\")
        value = value.replace('"', '\\"')
        value = value.replace("\n", "\\n")
        value = value.replace("\r", "\\r")
        return value.replace("\t", "\\t")

    def process_output(self, data: list[tuple[int, str]]) -> None:
        print("JSON Output:")
        items = [f'"item_{rank}": "{self._escape(value)}"'
                 for rank, value in data]
        print("{" + ", ".join(items) + "}")


def log(level: str, message: str) -> dict[str, str]:
    return {"log_level": level, "log_message": message}


def main() -> None:
    print("=== Code Nexus - Data Pipeline ===\n")

    stream = DataStream()
    print("Initialize Data Stream...\n")
    stream.print_processors_stats()

    print("\nRegistering Processors")
    stream.register_processor(NumericProcessor())
    stream.register_processor(TextProcessor())
    stream.register_processor(LogProcessor())

    batch1: list[Any] = [
        "Hello world",
        [3.14, -1, 2.71],
        [
            log("WARNING", "Telnet access! Use ssh instead"),
            log("INFO", "User wil is connected")
        ],
        42,
        ["Hi", "five"]
    ]

    print(f"\nSend first batch of data on stream: {batch1}\n")
    stream.process_stream(batch1)
    stream.print_processors_stats()

    print("\nSend 3 processed data from each processor to a CSV plugin:")
    stream.output_pipeline(3, CsvExport())
    print()
    stream.print_processors_stats()

    batch2: list[Any] = [
        21,
        ["I love AI", "LLMs are wonderful", "Stay healthy"],
        [
            log("ERROR", "500 server crash"),
            log("NOTICE", "Certificate expires in 10 days")
        ],
        [32, 42, 64, 84, 128, 168],
        "World hello"
    ]

    print(f"\nSend another batch of data: {batch2}\n")
    stream.process_stream(batch2)
    stream.print_processors_stats()

    print("\nSend 5 processed data from each processor to a JSON plugin:")
    stream.output_pipeline(5, JsonExport())
    print()
    stream.print_processors_stats()


if __name__ == "__main__":
    main()

from typing import Iterable, List, Tuple
from pypdf import PdfReader, PdfWriter


def parse_ranges(ranges_text: str, num_pages: int) -> List[Tuple[int, int]]:
    result: List[Tuple[int, int]] = []
    for part in ranges_text.split(","):
        part = part.strip()
        if not part:
            continue
        if "-" in part:
            a, b = part.split("-", 1)
            start = max(1, int(a))
            end = min(num_pages, int(b))
        else:
            start = end = max(1, min(num_pages, int(part)))
        if start <= end:
            result.append((start, end))
    return result


class Splitter:
    def split_by_ranges(self, input_file: str, ranges: Iterable[Tuple[int, int]], output_pattern: str) -> List[str]:
        reader = PdfReader(input_file)
        outputs: List[str] = []
        for idx, (start, end) in enumerate(ranges, start=1):
            writer = PdfWriter()
            # pages are 1-based in ranges; convert to 0-based
            for p in range(start - 1, end):
                writer.add_page(reader.pages[p])
            out_path = output_pattern.format(index=idx, start=start, end=end)
            with open(out_path, "wb") as f_out:
                writer.write(f_out)
            outputs.append(out_path)
        return outputs

    def split_pages(self, input_file: str, pages: Iterable[int], output_pattern: str) -> List[str]:
        reader = PdfReader(input_file)
        outputs: List[str] = []
        for idx, page_num in enumerate(pages, start=1):
            writer = PdfWriter()
            writer.add_page(reader.pages[page_num - 1])
            out_path = output_pattern.format(index=idx, page=page_num)
            with open(out_path, "wb") as f_out:
                writer.write(f_out)
            outputs.append(out_path)
        return outputs



#!/usr/bin/env python3

import sys
import os
from pypdf import PdfWriter


def main():
    if len(sys.argv) < 3:
        print(f"Usage: {sys.argv[0]} <output.pdf> <input1.pdf> <input2.pdf> ...")
        sys.exit(1)

    output_file = sys.argv[1]
    input_files = sys.argv[2:]

    writer = PdfWriter()

    for file in input_files:
        if not os.path.isfile(file):
            print(f"Warning: '{file}' not found. Skipping.")
            continue

        if file.lower().endswith('.pdf'):
            title = os.path.splitext(os.path.basename(file))[0]
            writer.append(file, outline_item=title)
        else:
            print(f"Warning: '{file}' does not have a .pdf extension. Skipping.")

    writer.write(output_file)
    writer.close()

    print(f"PDFs merged and saved to '{output_file}'.")


if __name__ == "__main__":
    main()

# -*- coding: utf-8 -*-
"""
Created on Fri Feb 20 10:38:20 2026

@author: DELL
"""

def main():
    input_file = "Bible.txt"
    output_file = "grouped_output.txt"

    groups = {}

    with open(input_file, 'r', encoding='utf-8') as f:
        content = f.read()
        words = content.split()

        for word in words:
            word = word.lower()
            size = len(word)

            if size in groups:
                if word not in groups[size]:
                    groups[size].append(word)
            else:
                groups[size] = [word]

    # Write output to a file
    with open(output_file, 'w', encoding='utf-8') as out:
        for size, group in sorted(groups.items()):
            out.write(f"{size}: {group}\n")

    print("Grouping complete. Output saved in grouped_output.txt")

if __name__ == "__main__":
    main()
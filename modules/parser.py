def find_url_above(line_number, lines):
    for i in range(line_number, -1, -1):
        line = lines[i]
        if "http" in line and "[INFO]" in line:
            return line.strip()
    return ""

def parse_sqlmap_output(file_name):
    try:
        with open(file_name, "r", errors="ignore") as file:
            lines = file.readlines()

        output_blocks = []
        i = 0
        while i < len(lines):
            line = lines[i]
            if "available databases" in line:
                try:
                    num_databases = int(line.split("[")[1].split("]")[0])
                except Exception:
                    i += 1
                    continue

                block_lines = []
                block_lines.append(lines[i].strip())
                for j in range(i + 1, min(i + num_databases + 1, len(lines))):
                    block_lines.append(lines[j].strip())

                url = find_url_above(i, lines)
                if url:
                    block_lines.append(f"URL: {url.strip()}")

                block_lines.append("-" * 70)
                output_blocks.append("\n".join(block_lines))
                i += num_databases
            i += 1

        if not output_blocks:
            return ""

        return "\n".join(output_blocks)

    except FileNotFoundError:
        return ""

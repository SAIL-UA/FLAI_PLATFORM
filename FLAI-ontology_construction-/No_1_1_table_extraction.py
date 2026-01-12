# Import dependencies
import re
from bs4 import BeautifulSoup as bs
import json

OUTPUT_JSON = './output/tables.json'


def replace_tables(filename, text, output_json=OUTPUT_JSON):
    # Find all markdown headers
    pattern = r"^(#{1,6})\s+(.*)$"
    md_headers = list(re.finditer(pattern, text, re.MULTILINE))
    
    # Find all tables in the text
    table_matches = list(re.finditer(r'<html.*?<table.*?</table>.*?</html>', text, re.DOTALL | re.IGNORECASE))[::-1]# Avoid indexing issues
    tables_with_pos = [(match.group(), match.start(), match.end()) for match in table_matches]


    # Initialize list to store table information
    tables_info = []
    for i, (t, start, end) in enumerate(tables_with_pos):

        # Same across both table variations
        bs_table = bs(t, 'html.parser')
        rows = bs_table.find_all('tr')
        data = []
        table_lines = []
        if not rows:
            continue

        # Get nearest previous header
        prior_md_headers = [h for h in md_headers if h.end() < start]
        nearest_header = prior_md_headers[-1].group(2).strip() if prior_md_headers else "No header"

        # Poorly formatted tables require different pattern
        if "colspan" in t:
            header = rows[0].get_text(strip=True)
            
            # Extract Metric and Source
            for i in range(len(rows)):
                cells = rows[i].find_all('td')
                if any("Metric" in c.get_text(strip=True) for c in cells) and any("Source" in c.get_text(strip=True) for c in cells):
                    if i + 1 < len(rows):
                        next_cells = rows[i + 1].find_all('td')
                        if len(next_cells) >= 2:
                            data.append({
                                "attribute": "Metric",
                                "value": next_cells[0].get_text(strip=True)
                            })
                            data.append({
                                "attribute": "Source",
                                "value": next_cells[1].get_text(strip=True)
                            })

                    break
            
            # Extract National Average and Binning
            for i in range(len(rows)):
                cells = rows[i].find_all("td")
                if any("National Average" in cell.get_text() for cell in cells) and any("Binning" in cell.get_text() for cell in cells):
                    if i + 1 < len(rows):
                        next_cells = rows[i + 1].find_all("td")
                        if len(next_cells) >= 2:
                            data.append({
                                "attribute": "Statistic",
                                "value": next_cells[0].get_text(strip=True)
                            })
                            data.append({
                                "attribute": "Census Tract Binning",
                                "value": next_cells[1].get_text(strip=True)
                            })
                    break

            # Data Geography
            for i in range(len(rows)):
                if "Data Geography" in rows[i].get_text():
                    if i + 1 < len(rows):
                        data.append({
                            "attribute": "Data Geography",
                            "value": rows[i + 1].get_text(strip=True)
                        })
                    break

            # Methodologies
            method_row = None
            value_row = None
            for i in range(len(rows)):
                if "Methodologies Using This Indicator" in rows[i].get_text():
                    method_row = rows[i + 1] if i + 1 < len(rows) else None
                    value_row = rows[i + 2] if i + 2 < len(rows) else None
                    break

            if method_row and value_row:
                methods = method_row.find_all("td")[1:]
                values = value_row.find_all("td")[1:]
                for method, val in zip(methods, values):
                    method_names = method.get_text(strip=True).split()
                    for name in method_names:
                        data.append({
                            "attribute": name,
                            "value": val.get_text(strip=True) or " "
                        })

            # Author Rationale
            rationale_text = []
            for i in range(len(rows)):
                if "Author Rationale" in rows[i].get_text():
                    for j in range(i + 1, len(rows)):
                        text = rows[j].get_text(strip=True)
                        if text:
                            rationale_text.append(text)
                    break

            if rationale_text:
                data.append({
                    "attribute": "Combined Rationale",
                    "value": " ".join(rationale_text)
                })

            # Aggregate and append to list of tables
            tables_info.append({
                "type": "unstructured",
                "filename": filename,
                "idx": start,
                "header": nearest_header,
                "title": header,
                "data": data
            })

            # Replace text with formatted table
            # Header information
            table_lines.append(f"Header: {nearest_header or 'N/A'}")
            table_lines.append(f"Title: {header or 'N/A'}")
            table_lines.append("Data:")

            # Data information
            for row in data:
                row_str = ", ".join(f"{key}: {value}" for key, value in row.items())
                table_lines.append(f"- {row_str}")


        # Well formatted tables
        else:
            # Get headers from first row
            headers = [td.get_text(strip=True) for td in rows[0].find_all('td')]

            # Ensure headers are not empty
            headers = [h if h else f"Column {i}" for i, h in enumerate(headers)]

            # Parse data rows
            for r in rows[1:]:
                cells = [td.get_text(strip=True) for td in r.find_all('td')]
                r_dict = dict(zip(headers, cells))
                data.append(r_dict)

            # Aggregate information and add to list of tables
            tables_info.append({
                "type": "structured",
                "filename": filename,
                "idx": start,
                "header": nearest_header,
                "title": " ".join(headers),
                "data": data
            })

            # Replace text with formatted table
            # Header information
            table_lines.append(f"Header: {nearest_header or 'N/A'}")
            table_lines.append(f"Title: {" ".join(headers) or 'N/A'}")
            table_lines.append("Data:")

            # Data information
            for row in data:
                row_str = ", ".join(f"{key}: {value}" for key, value in row.items())
                table_lines.append(f"- {row_str}")

        # Replace raw table with formatted table
        text = text[:start] + "Table Start:\n" +"\n".join(table_lines) + "\nTable End:\n" + text[end:]
        
    # Dump tables information to JSON file
    tables_info.sort(key=lambda x: x['idx']) # Resort back to ascending order
    # Load, add, and save the tables information
    with open(output_json, "r") as f:
        current_tables = json.load(f)
    current_tables.extend(tables_info)
    with open(output_json, "w") as f:
        json.dump(current_tables, f, indent=4)

    # Return modified text
    return text
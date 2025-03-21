import csv

def extract_data(file_path, selected_headers, output_file):
    with open(file_path, "r") as file:
        lines = file.readlines()

    headers = lines[0].strip().split(",")  
    header_index = {header: index for index, header in enumerate(headers)}

    
    columns = {header: [] for header in selected_headers}
    column_indices = {
        "PDOP": 0,
        "LatitudeDegrees": 1,
        "LongitudeDegrees": 2
    }

    for line in lines[1:]:  
        values = line.strip().split()  

        print("Processing line:", line.strip())
        print("Parsed Values:", values)

        for header in selected_headers:
            if header in column_indices:
                index = column_indices[header]  
                columns[header].append(values[index])

    print("Columns extracted:", columns)

    output_data = [selected_headers]

    for i in range(len(columns[selected_headers[0]])): 
        output_data.append([columns[header][i] for header in selected_headers])

    with open(output_file, "w", newline="") as csvfile:
        writer = csv.writer(csvfile)
        writer.writerows(output_data)

    print(f"Data saved to {output_file}")


file_path = "dop_output.txt" 
selected_headers = ["PDOP", "LatitudeDegrees", "LongitudeDegrees"]  
output_file = "a_new_file.csv" 

extract_data(file_path, selected_headers, output_file)

import os
file_path = "/Users/prakash.sherekar/Documents/data_1.txt"

if os.path.exists(file_path):
    try:
        with open(file_path,"r") as file:
            content = file.read()
            print(content)
    except Exception as e:
        print(f'An errored occured while reading file: {e}')

else:
    print(f'Error: The file path {file_path} was not found')


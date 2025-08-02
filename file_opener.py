from csv import DictReader

def match_file_opener(file_address):
    with open(file_address, mode ='r') as csvfile:
        reader = DictReader(csvfile)
        file_data = list(reader)
    return file_data




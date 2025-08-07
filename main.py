from os import path, listdir
from datetime import datetime as dt

def get_file_data(file_path, file_name):
    try:
        file_size = path.getsize(file_path)
        creation_time = dt.fromtimestamp(path.getctime(file_path))
        last_modified_time = dt.fromtimestamp(path.getmtime(file_path))
        
        data = {
            'name': file_name,
            'size': f'{file_size} bytes',
            'creation_time': creation_time.strftime('%d/%m/%Y %H:%M:%S'),
            'last_modified_time': last_modified_time.strftime('%d/%m/%Y %H:%M:%S')
        }

        return data

    except Exception as e:
        print(f'Ops, houve um erro. {str(e)}')

        return False


files_data = []

for file in listdir('D:/Dudu/dev/Apache24/scripts/python/files/files/'):
    file_path = path.join('D:/Dudu/dev/Apache24/scripts/python/files/files/', file)

    if not path.isfile(file_path):
        continue
    

    file_data = get_file_data(file_path=file_path, file_name=file)
    
    if not file_data:
        exit()


    files_data.append(file_data)


print(files_data)

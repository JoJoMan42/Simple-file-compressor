import FreeSimpleGUI as sg
from zipCreator import make_archive

label1 = sg.Text("Select Files to compress:")
inputBox1 = sg.Input()
button1 = sg.FilesBrowse("Choose" , key='files')

label2 = sg.Text("Select destination folder:")
inputBox2 = sg.Input()
button2 = sg.FolderBrowse("Compress", key="folder")

button3 = sg.Button("Compress")
output = sg.Text(key = 'output' , text_color='green')

layout = [[label1,inputBox1,button1] , 
          [label2 , inputBox2 , button2], 
          [button3 , output]]

window = sg.Window("File Compressor" , layout)

while True:
    event, values = window.read()
    print(1, event)
    print(2, values)

    match event:
        case "Compress":
            filepaths = values['files'].split(';')
            folder = values['folder']
            make_archive(filepaths, folder)
            window['output'].update(value = "Compression Completed  ")

        case sg.WINDOW_CLOSED:
            break

window.close()
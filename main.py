from logic import *

def main()-> None:
    '''Starts the TV remote app.'''
    application = QApplication([])
    window = TVRemote()
    window.show()
    application.exec()

if __name__ == '__main__':
    main()

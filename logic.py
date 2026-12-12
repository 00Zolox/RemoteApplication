from PyQt6.QtWidgets import *
from PyQt6.QtGui import QPixmap
from remoteui import *
from television import *

class TVRemote(QMainWindow, Ui_Remote):
    '''The main window of the TV remote and its buttons.'''
    def __init__(self)->None:
        '''Sets up the window, the TV, and connects the buttons.'''
        super().__init__()
        self.setupUi(self)
        self.__tv = Television()

        self.powerbutton.clicked.connect(lambda: self.press_power_button())
        self.volumeup_button.clicked.connect(lambda: self.press_volume_up_button())
        self.volumedown_button.clicked.connect(lambda: self.press_volume_down_button())
        self.mute_button.clicked.connect(lambda: self.press_mute_button())
        self.channelup_button.clicked.connect(lambda: self.press_channel_up_button())
        self.channeldown_button.clicked.connect(lambda: self.press_channel_down_button())
        self.go_button.clicked.connect(lambda: self.press_go_button())


    def press_power_button(self)->None:
        '''Turn ON or OFF the TV and enable or disable the other buttons.'''
        self.__tv.power()
        is_on = self.__tv.get_status()
        self.volumeup_button.setEnabled(is_on)
        self.volumedown_button.setEnabled(is_on)
        self.channelup_button.setEnabled(is_on)
        self.channeldown_button.setEnabled(is_on)
        self.channel_input_lineedit.setEnabled(is_on)
        self.mute_button.setEnabled(is_on)
        self.go_button.setEnabled(is_on)
        self.update_channel_display()

    def update_channel_display(self)->None:
        '''Makes the screen with the picture, channel label, and volume bar.'''
        if self.__tv.get_status():
            self.channel_display.setPixmap(QPixmap(f'channel images/channel{self.__tv.get_channel()}.png'))
            self.channelnumber_label.setText(f'Channel {self.__tv.get_channel()}')
            self.volumebar.setValue(self.__tv.get_volume())
        else:
            self.channel_display.setPixmap(QPixmap(f'channel images/tv_off.png'))
            self.channelnumber_label.setText('OFF')
            self.volumebar.setValue(0)

    def press_volume_up_button(self)->None:
        '''Turn up the volume.'''
        self.__tv.volume_up()
        self.update_channel_display()

    def press_volume_down_button(self)->None:
        '''Turn down the volume.'''
        self.__tv.volume_down()
        self.update_channel_display()

    def press_mute_button(self)->None:
        '''Toggle the mute button'''
        self.__tv.mute()
        self.update_channel_display()

    def press_channel_up_button(self)->None:
        '''Turn up a channel.'''
        self.__tv.channel_up()
        self.update_channel_display()

    def press_channel_down_button(self)->None:
        '''Turn down a channel.'''
        self.__tv.channel_down()
        self.update_channel_display()

    def press_go_button(self)->None:
        '''Changes the typed out channel if it is in range 1 to 3'''
        try:
            channel = int(self.channel_input_lineedit.text().strip())
        except ValueError:
            self.channel_error_label.setText('Numbers only')
            return
        if channel < Television.MIN_CHANNEL or channel > Television.MAX_CHANNEL:
            self.channel_error_label.setText('Pick 1-3')
            return
        self.channel_error_label.setText('')
        self.__tv.set_channel(channel)
        self.channel_input_lineedit.clear()
        self.update_channel_display()
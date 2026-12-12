class Television:
    '''A TV with power, channels, volume, and mute.'''
    MIN_VOLUME = 0
    MAX_VOLUME = 5
    MIN_CHANNEL = 1
    MAX_CHANNEL = 3

    def __init__(self)->None:
        '''New TV starts off, unmuted, lowest volume and channel numbers.'''
        self.__status = False
        self.__muted = False
        self.__volume = Television.MIN_VOLUME
        self.__channel = Television.MIN_CHANNEL


    def power(self)->None:
        '''Power the TV on and off.'''
        if self.__status == True:
            self.__status = False
        else:
            self.__status = True



    def mute(self) -> None:
        '''Mute or unmute the TV, only when it's on.'''
        if self.__status:
            self.__muted = not self.__muted




    def channel_up(self) -> None:
        '''Channel up the TV.'''
        if self.__status:
            if self.__channel < Television.MAX_CHANNEL:
                self.__channel += 1
            else:
                self.__channel = Television.MIN_CHANNEL

    def channel_down(self) -> None:
        '''Channel down the TV.'''
        if self.__status:
            if self.__channel > Television.MIN_CHANNEL:
                self.__channel -= 1
            else:
                self.__channel = Television.MAX_CHANNEL


    def volume_up(self) -> None:
        '''Volume up the TV.'''
        if self.__status:
            self.__muted = False
            if self.__volume < Television.MAX_VOLUME:
                self.__volume += 1

    def volume_down(self) -> None:
        '''Volume down the TV.'''
        if self.__status:
            self.__muted = False
            if self.__volume > Television.MIN_VOLUME:
                self.__volume -= 1


    def __str__(self)->str:
        '''Returns the string representation of the TV.'''
        if self.__muted:
            return f'Power = {self.__status}, Channel = {self.__channel}, Volume = {Television.MIN_VOLUME}'
        else:
            return f'Power = {self.__status}, Channel = {self.__channel}, Volume = {self.__volume}'


    def get_status(self) -> bool:
        '''Returns true if the TV is on.'''
        return self.__status

    def get_channel(self) -> int:
        '''Returns the channel of the TV.'''
        return self.__channel

    def get_volume(self) -> int:
        '''Returns the volume of the TV, or if minimum if muted.'''
        if self.__muted:
            return Television.MIN_VOLUME
        return self.__volume

    def set_channel(self, channel: int) -> None:
        '''Sets the channel of the TV if the TV is on and the number is in the range.'''
        if self.__status and Television.MIN_CHANNEL <= channel <= Television.MAX_CHANNEL:
            self.__channel = channel

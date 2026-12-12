class Television:
    #Constant class variables
    MIN_VOLUME = 0
    MAX_VOLUME = 2
    MIN_CHANNEL = 0
    MAX_CHANNEL = 3

    def __init__(self) -> None:
        """
        initialize instance of Television
        :status: Bool True = On, False = Off
        :muted: Whether the TV is muted
        :volume: Int for TV's set volume
        :channel: Int for TV's set channel
        """
        self.__status = False
        self.__muted = False
        self.__volume = Television.MIN_VOLUME
        self.__channel = Television.MIN_CHANNEL

    def power(self) -> None:
        """
        Toggles the status of the TV
        """
        if self.__status:
            self.__status = False
        else:
            self.__status = True

    def mute(self) -> None:
        """
        Toggles the muted status of the TV, unless powered off
        """
        if self.__status:
            if self.__muted:
                self.__muted = False
            else:
                self.__muted = True

    def channel_up(self) -> None:
        """
        increases the channel by 1 unless powered off
        """
        if self.__status:
            if self.__channel < Television.MAX_CHANNEL:
                self.__channel += 1
            else:
                self.__channel = Television.MIN_CHANNEL

    def channel_down(self) -> None:
        """
        decreases the channel by 1 unless powered off
        """
        if self.__status:
            if self.__channel > Television.MIN_CHANNEL:
                self.__channel -= 1
            else:
                self.__channel = Television.MAX_CHANNEL

    def volume_up(self) -> None:
        """
        increases the volume by 1 unless powered off
        """
        if self.__status:
            if self.__volume < Television.MAX_VOLUME:
                self.__volume += 1
            if self.__muted:
                self.mute()

    def volume_down(self) -> None:
        """
        decreases the volume by 1 unless powered off
        """
        if self.__status:
            if self.__volume > Television.MIN_VOLUME:
                self.__volume -= 1
            if self.__muted:
                self.mute()

    def get_volume(self) -> int:
        """
        :return: Volume of the TV, unless muted, which returns 0 instead
        """
        if self.__muted:
            return Television.MIN_VOLUME
        return self.__volume

    def get_muted(self) -> bool:
        """
        :return: muted status of the TV
        """
        return self.__muted

    def get_channel(self) -> int:
        """
        :return: current channel of TV
        """
        return self.__channel

    def get_status(self) -> bool:
        """
        :return: Power status of the TV
        """
        return self.__status

    def __str__(self) -> str:
        """
        :return: String describing state of the TV
        """
        return f'Power = {self.__status}, Channel = {self.__channel}, Volume = {self.get_volume()}'